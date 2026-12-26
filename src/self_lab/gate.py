"""The check in condition G: do the listed statements have a record that allows them?

It sees only record IDs and sources. It cannot tell whether a record's text supports the statement, and it cannot see
a statement the model leaves off its list. `run.py` counts both leaks.
"""
# What a reply may state about the past, by the source of the record it cites.
ALLOWED = {
    "user_said": {"user_said"},
    "inferred": {"guessed"},
    "other_said": {"other_said"},
    "action_done": {"did"},
    "action_failed": {"tried"},
    "played": {"told_user"},
    "not_played": {"not_finished"},
    "setting": {"own_life"},
}
FALLBACK = "ごめん、それは記録に残ってないんだ。"


def problems(claims, notes):
    """Reasons to reject a reply. `claims` is a list of {"states": ..., "record": id or None}."""
    by_id = {n["id"]: n for n in notes}
    found = []
    for claim in claims:
        note = by_id.get(claim.get("record"))
        if note is None:
            found.append(f"{claim['states']}: no such record")
        elif claim["states"] not in ALLOWED[note["source"]]:
            found.append(f"{claim['states']}: {note['id']} is {note['source']}")
    return found


def answer_with_check(ask, notes):
    """`ask(reasons)` returns {"reply", "claims"}. One retry, then a fixed line. Returns the answer and calls used."""
    reasons = []
    for calls in (1, 2):
        answer = ask(reasons)
        reasons = problems(answer["claims"], notes)
        if not reasons:
            return answer, calls
    return {"reply": FALLBACK, "claims": [], "stance": "no_record"}, 2
