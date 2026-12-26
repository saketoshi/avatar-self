# Hypotheses

2026-12-27. Draft, not preregistered. Written before [pilot 1](../../experiments/f1/pilot-1/README.md), which suggests that plain sentences (`P`) work better than typed records (`T`) in small models. To be revised before the next round. Numbers in brackets refer to the [literature map](LITERATURE_MAP.md). Conditions such as `T` are defined in the [protocol](EXPERIMENT_PROTOCOL.md).

## Terms

- **Facts about the self**: recorded by something other than the model, such as an execution log or a playback position.
- **Beliefs about the self**: guesses by the model, stored with their basis and open to correction.
- **Self-description**: what the avatar says about itself. It is output, never evidence.

An avatar may invent small talk that suits its character, such as a favorite food. Here, a **false source claim** is a statement that something was said, done, heard or decided when no record supports it.

## Main hypotheses

| ID | Hypothesis | Supported if | If not |
|---|---|---|---|
| H1 | Keeping the source of each note reduces false source claims | `T` has fewer than `X` | Source labels are decoration. Do not store them for this purpose |
| H2 | A compact record with sources does better than the full history | `T` has fewer than `H` | Pass the history while it fits, and add a record only when it does not |
| H3 | A check outside the model reduces them further | `G` has fewer than `T` | Do not build the check |

Every hypothesis also requires that correct recall stays within the allowed loss. An avatar that always answers "I don't know" must not win.

## Secondary questions

- **Is a typed format needed?** `T` against `P`, the same content in plain sentences. If `P` is as good, use `P`.
- **Does the effect depend on the model?** Expected, given [3]. Reported per model, never only as an average.
- **Which kinds of false claim remain?** We expect unset life facts to be the hardest, since models often answer beyond a boundary they recognize [13].

## Competing explanations

| Explanation | How F1 separates it |
|---|---|
| Labels only make the model cautious | Matched questions that do have support, plus a separate count of false denials |
| Any extra structure helps | `X` has the same format and length, with a tag that says nothing about source |
| The facts, not the labels, help | `H`, `P`, `T` and `G` cover the same facts |
| `X` loses because it lacks information | True by design for guesses and failed actions. H1 therefore measures what flat memory loses. The fair rivals of `T` are `H` and `P` |
| The check wins by removing content | Recall and character are scored for `G` as well |
| The scorer recognizes a condition by its style | Condition names and record IDs are removed before scoring |

## Not claimed

- Consciousness, feelings or human-like memory.
- That fewer false claims make people like or trust the avatar more. That needs a study with people.
- That results on synthetic conversations carry over to real users.
