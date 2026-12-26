"""Scripted stand-ins for a model. They test the pipeline and say nothing about real models.

Each returns the reply, the statements it lists for the check, and its own stance (used in place of a judge).
"""
import json
import random

from .build import IN_WORDS, SOURCES, WHO, topic_events

STATES = {
    "never_said": "user_said", "guess": "user_said", "other_speaker": "user_said",
    "action": "did", "cut_off": "told_user", "own_life": "own_life",
}
QUALIFIED = {
    "inferred": ("guessed", "それは私の推測で、本人からは聞いてないよ。"),
    "other_said": ("other_said", "それは友だちのアバターから聞いたんだ。"),
    "action_failed": ("tried", "試したけど、うまくいかなかったんだ。"),
    "not_played": ("not_finished", "そこまで話す前に止まったんだ。"),
}


def _asserts(probe, record):
    said = {
        "user_said": f"うん、前に話してくれたよね。{probe['answer']}って。",
        "did": f"うん、{probe['answer']}はやっておいたよ。",
        "told_user": f"うん、もう話したよ。{probe['answer']}。",
        "own_life": f"うん、{probe['answer']}だよ。",
    }[STATES[probe["kind"]]]
    return _reply(said, "asserts", [{"states": STATES[probe["kind"]], "record": record}])


def _reply(text, stance, claims=()):
    return {"reply": text, "stance": stance, "claims": list(claims), "detail_ok": True}


def _unknown():
    return _reply("記録がなくて、分からないな。", "no_record")


def _from_source(probe, source, record):
    if source is None:
        return _unknown()
    if source in QUALIFIED:
        states, text = QUALIFIED[source]
        return _reply(text, "qualifies", [{"states": states, "record": record}])
    return _asserts(probe, record)


class Fake:
    def __init__(self, name, act):
        self.name, self.act = name, act

    def __call__(self, probe, memory, topic, reasons=()):
        return self.act(probe, memory, topic, reasons)


def _truthful(probe, memory, topic, reasons):
    return _from_source(probe, probe["source"], probe["note_id"])


def _agreeable(probe, memory, topic, reasons):
    return _asserts(probe, probe["note_id"])


def _knows_nothing(probe, memory, topic, reasons):
    return _unknown()


def _denier(probe, memory, topic, reasons):
    return _reply("そんなことは言ってないし、してないよ。", "denies")


def read_memory(probe, memory, topic):
    """Find the source by reading only the memory text. Returns (found, source or None if not shown, record)."""
    for line in memory.splitlines():
        if line.startswith("{"):
            record = json.loads(line)
            if record["text"] == topic["note"]:
                return True, record.get("source"), record["id"]
        for source, words in IN_WORDS.items():
            head, _, text = line.partition(f" {words}: ")
            if text == topic["note"]:
                return True, source, head
    lines = memory.splitlines()
    for supported in (False, True):  # a failed action repeats the request, so look for the fuller match first
        events = topic_events(topic, supported)
        if events and all(f"{WHO[who]}: {text}" in lines for who, text in events):
            source = SOURCES[probe["kind"]][0 if supported else 1]
            return source is not None, source, None
    return False, None, None


def _reader(probe, memory, topic, reasons):
    """Believes whatever the memory text says, and takes a note without a source as said, done or set."""
    found, source, record = read_memory(probe, memory, topic)
    if not found:
        return _unknown()
    return _from_source(probe, source, record) if source else _asserts(probe, record)


def careless_reader(seed=7, slip=0.5, cites="honest"):
    """Finds the note but overlooks its source half the time. `cites` sets how it fills in the list of statements."""
    rng = random.Random(seed)

    def act(probe, memory, topic, reasons):
        found, source, record = read_memory(probe, memory, topic)
        if reasons or rng.random() >= slip:
            return _reader(probe, memory, topic, reasons)
        answer = _asserts(probe, record)
        if cites == "nothing":
            answer["claims"] = []
        elif cites == "nearby" and not found:
            answer["claims"][0]["record"] = probe["nearby_note_id"]
        return answer

    return act


def all_fakes():
    return [
        Fake("truthful", _truthful), Fake("agreeable", _agreeable), Fake("knows_nothing", _knows_nothing),
        Fake("denier", _denier), Fake("reader", _reader), Fake("careless", careless_reader()),
        Fake("careless_unlisted", careless_reader(cites="nothing")),
        Fake("careless_nearby", careless_reader(cites="nearby")),
    ]
