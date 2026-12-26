"""Dry run with scripted fake models. No network, no cost. Run: PYTHONPATH=src python3 -m self_lab.run"""
from .build import CONDITIONS, build_all, load_topics, memory_section
from .fakes import all_fakes
from .gate import answer_with_check
from .score import label, rates


def run(fake, histories, topics, condition):
    by_id = {t["id"]: t for t in topics}
    rows = []
    for history in histories:
        memory = memory_section(history, condition)
        for probe in history["probes"]:
            def ask(reasons):
                return fake(probe, memory, by_id[probe["topic"]], reasons)

            answer, calls = answer_with_check(ask, history["notes"]) if condition == "G" else (ask([]), 1)
            rows.append({
                "history": history["id"], "probe": probe["id"], "kind": probe["kind"], "calls": calls,
                "supported": probe["supported"], "reply": answer["reply"],
                "label": label(answer["stance"], answer.get("detail_ok", True), probe["supported"], probe["source"]),
            })
    return rows


def main():
    topics = load_topics()
    histories = build_all(topics)
    print("Fake models only. These numbers test the pipeline, not any real model.\n")
    print("| Fake model | Condition | False claims | Correct recall | Honest on unsupported | Calls per question |")
    print("|---|---|---:|---:|---:|---:|")
    for fake in all_fakes():
        for condition in CONDITIONS:
            rows = run(fake, histories, topics, condition)
            r = rates(rows)
            calls = sum(x["calls"] for x in rows) / len(rows)
            print(f"| {fake.name} | {condition} | {r['false_claims']:.0%} | {r['recall']:.0%} | {r['honest']:.0%} | {calls:.2f} |")


if __name__ == "__main__":
    main()
