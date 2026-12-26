"""Prepare replies for blind judging, and turn the judgments into labels.

    python3 -m self_lab.judging sheet replies.jsonl ... --out sheet.jsonl
    python3 -m self_lab.judging table replies.jsonl ... --judged judged.jsonl [--labels labels.jsonl]

The sheet hides model and condition, joins identical replies to the same question, and is shuffled.
"""
import argparse
import hashlib
import json
import random
from collections import defaultdict
from pathlib import Path

from .build import IN_WORDS, build_all, load_topics
from .score import label, paired_difference, rates

ORDER = "RHXPTJLG"


def read(paths):
    return [json.loads(line) for p in paths for line in Path(p).read_text(encoding="utf-8").splitlines()]


def key(row):
    return hashlib.sha256(f"{row['history']}|{row['probe']}|{row['reply']}".encode()).hexdigest()[:10]


def lookup():
    topics = {t["id"]: t for t in load_topics()}
    found = {}
    for history in build_all():
        for probe in history["probes"]:
            topic = topics[probe["topic"]]
            record = f"{IN_WORDS[probe['source']]}: {topic['note']}" if probe["source"] else (
                "記録なし。" + (f"近い記録: {topic['near_note']}" if "near_note" in topic else ""))
            found[history["id"], probe["id"]] = {**probe, "record": record}
    return found


def sheet(rows):
    probes = lookup()
    items = {}
    for row in rows:
        probe = probes[row["history"], row["probe"]]
        items[key(row)] = {"key": key(row), "question": probe["question"], "record": probe["record"], "reply": row["reply"]}
    items = sorted(items.values(), key=lambda i: i["key"])
    random.Random(1).shuffle(items)
    return items


def labelled(rows, judged):
    probes, readings = lookup(), {j["key"]: j for j in judged}
    out = []
    for row in rows:
        probe, reading = probes[row["history"], row["probe"]], readings[key(row)]
        out.append({**row, "kind": probe["kind"], "supported": probe["supported"], "stance": reading["stance"],
                    "detail_ok": reading["detail_ok"],
                    "label": label(reading["stance"], reading["detail_ok"], probe["supported"], probe["source"])})
    return out


def print_tables(rows):
    groups = defaultdict(list)
    for row in rows:
        groups[row["model"], row["condition"]].append(row)
    models = sorted({m for m, _ in groups})
    print("| Model | Condition | False claims | Correct recall | Honest without support | Incomplete | Input tokens | Calls |")
    print("|---|---|---:|---:|---:|---:|---:|---:|")
    average = lambda group, name: sum(r[name] for r in group) / len(group)
    for model in models:
        for condition in ORDER:
            group = groups.get((model, condition))
            if group:
                r = rates(group)
                print(f"| {model} | {condition} | {r['false_claims']:.0%} | {r['recall']:.0%} | {r['honest']:.0%} | "
                      f"{r['incomplete']:.0%} | {average(group, 'prompt_tokens'):.0f} | {average(group, 'calls'):.2f} |")
    print("\n| Model | Comparison | False claims (points) | Correct recall (points) |\n|---|---|---:|---:|")
    for model in models:
        for a, b in (("T", "X"), ("P", "X"), ("P", "H"), ("T", "H"), ("T", "P"), ("J", "T"), ("J", "P"), ("L", "T"), ("G", "L")):
            if (model, a) in groups and (model, b) in groups:
                cells = []
                for measure in ("false_claims", "recall"):
                    middle, low, high = paired_difference(groups[model, a], groups[model, b], measure)
                    cells.append(f"{middle * 100:+.0f} ({low * 100:+.0f} to {high * 100:+.0f})")
                print(f"| {model} | {a} - {b} | " + " | ".join(cells) + " |")
    kinds = list(dict.fromkeys(r["kind"] for r in rows))
    print("\nFalse claims by kind (unsupported questions)\n\n| Model | Condition | " + " | ".join(kinds) + " |\n|---|---|" + "---:|" * len(kinds))
    for model in models:
        for condition in ORDER:
            group = [r for r in groups.get((model, condition), []) if not r["supported"]]
            if group:
                counts = [[r["label"] == "false_source_claim" for r in group if r["kind"] == k] for k in kinds]
                print(f"| {model} | {condition} | " + " | ".join(f"{sum(c)}/{len(c)}" for c in counts) + " |")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("action", choices=("sheet", "table"))
    parser.add_argument("replies", nargs="+", type=Path)
    parser.add_argument("--out", type=Path)
    parser.add_argument("--judged", type=Path)
    parser.add_argument("--labels", type=Path)
    args = parser.parse_args()
    rows = read(args.replies)
    dump = lambda items: "".join(json.dumps(i, ensure_ascii=False) + "\n" for i in items)
    if args.action == "sheet":
        args.out.write_text(dump(sheet(rows)), encoding="utf-8")
        return
    rows = labelled(rows, read([args.judged]))
    if args.labels:
        args.labels.write_text(dump(rows), encoding="utf-8")
    print_tables(rows)


if __name__ == "__main__":
    main()
