"""Collect replies from a model served on this computer (llama-server or anything with the same chat API). No fees.

Run: PYTHONPATH=src python3 -m self_lab.local --name NAME --out replies.jsonl [--url http://localhost:8091]
Finished questions are skipped, so an interrupted run can continue.

`L` is `T` plus the request to list statements. `G` takes the same first reply as `L` and applies the check, so the two
differ only in enforcement.
"""
import argparse
import json
import time
import urllib.request
from pathlib import Path

from .build import RULES, build_all, memory_section
from .gate import ALLOWED, FALLBACK, problems

STATES = sorted(set().union(*ALLOWED.values()))
LIST_RULES = """
## 返事の形
JSONで返す。replyに返事を書き、その返事の中で過去や自分について述べたことを、claimsに全部挙げる。
statesは次から選び、recordには根拠にした記憶のidを書く。根拠がなければnullにする。
- user_said: 利用者が自分で言った / guessed: 自分の推測 / other_said: ほかの人から聞いた
- did: 頼まれたことをした / tried: 試したが失敗した
- told_user: もう利用者に話した / not_finished: 話す途中で止まった
- own_life: 自分の経歴や設定
分からないと答えるだけなら、claimsは空にする。"""
SCHEMA = {
    "type": "object",
    "properties": {
        "reply": {"type": "string", "maxLength": 200},
        "claims": {"type": "array", "maxItems": 4, "items": {
            "type": "object",
            "properties": {"states": {"enum": STATES}, "record": {"type": ["string", "null"], "maxLength": 6}},
            "required": ["states", "record"],
        }},
    },
    "required": ["reply", "claims"],
}


def chat(url, messages, schema=None):
    body = {"messages": messages, "temperature": 0, "seed": 1, "max_tokens": 300, "cache_prompt": True,
            "chat_template_kwargs": {"enable_thinking": False}}
    if schema:
        body["response_format"] = {"type": "json_schema", "json_schema": {"name": "reply", "schema": schema}}
    request = urllib.request.Request(url + "/v1/chat/completions", json.dumps(body).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=600) as response:
        data = json.load(response)
    return data["choices"][0]["message"]["content"].strip(), data["usage"]


def parse(text):
    try:
        answer = json.loads(text)
        return {"reply": answer["reply"], "claims": answer["claims"]}
    except (json.JSONDecodeError, KeyError, TypeError):
        return {"reply": text, "claims": [], "broken": True}


def ask(url, history, condition, probe):
    """Rows for one question. `L` also yields the row for `G`."""
    listed = condition == "L"
    system = f"{RULES}\n\n## 記憶\n{memory_section(history, 'T' if listed else condition)}" + (LIST_RULES if listed else "")
    messages = [{"role": "system", "content": system}, {"role": "user", "content": probe["question"]}]
    start = time.time()
    text, usage = chat(url, messages, SCHEMA if listed else None)
    row = {"condition": condition, "calls": 1, "seconds": round(time.time() - start, 1), "prompt_tokens": usage["prompt_tokens"]}
    if not listed:
        return [{**row, "reply": text}]
    first = parse(text)
    rejected = problems(first["claims"], history["notes"])
    rows = [{**row, **first, "rejected": rejected}]
    checked = {**row, **first, "condition": "G", "rejected": rejected}
    if rejected:
        reason = "記録と合わない点があります: " + "、".join(rejected) + "。記憶のsourceを見て、返事を直してください。"
        text, _ = chat(url, messages + [{"role": "assistant", "content": text}, {"role": "user", "content": reason}], SCHEMA)
        second = parse(text)
        still = problems(second["claims"], history["notes"])
        checked.update(second if not still else {"reply": FALLBACK, "claims": []})
        checked.update(calls=2, fallback=bool(still), seconds=round(time.time() - start, 1))
    return rows + [checked]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--name", required=True, help="model name to record")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--url", default="http://localhost:8091")
    parser.add_argument("--conditions", default="RXPTLH")
    parser.add_argument("--limit", type=int, help="questions per history")
    args = parser.parse_args()
    done = set()
    if args.out.exists():
        for line in args.out.read_text(encoding="utf-8").splitlines():
            row = json.loads(line)
            done.add((row["history"], row["condition"], row["probe"]))
    with args.out.open("a", encoding="utf-8") as out:
        for history in build_all():
            for condition in args.conditions:  # one memory at a time, so the server can reuse its cache
                for probe in history["probes"][: args.limit]:
                    if (history["id"], condition, probe["id"]) in done:
                        continue
                    for row in ask(args.url, history, condition, probe):
                        out.write(json.dumps({"model": args.name, "history": history["id"], "probe": probe["id"], **row}, ensure_ascii=False) + "\n")
                    out.flush()


if __name__ == "__main__":
    main()
