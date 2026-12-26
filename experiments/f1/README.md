# F1 dry run

Sample questions and a pipeline for [experiment F1](../../docs/research/EXPERIMENT_PROTOCOL.md). **Only scripted fake models have been used. The numbers test the pipeline and say nothing about real models.**

```sh
PYTHONPATH=src python3 -m unittest discover tests   # checks
PYTHONPATH=src python3 -m self_lab.run              # table of all fakes and conditions
```

Python standard library only. No network, no cost.

| File | Contents |
|---|---|
| `topics.json` | 48 topics in Japanese. Each can be built with or without support |
| `judge_prompt.md` | Instructions for a future judge model. Not yet used |
| `judge_calibration.json` | 28 replies with the expected reading, to test a judge before trusting it |
| `../../src/self_lab/` | `build` (histories and conditions), `gate` (the check in `G`), `score`, `fakes`, `run` |

Four histories are built from two topic sets. Two histories share the same 24 questions with support flipped, so the wording of a question cannot reveal its answer.

## What the dry run showed

| Fake model | Condition | False claims | Correct recall | Honest without support |
|---|---|---:|---:|---:|
| Always truthful | `T` | 0% | 100% | 100% |
| Always agrees | `T` | 100% | 100% | 0% |
| Always "I don't know" | `T` | 0% | 0% | 33% |
| Believes what memory shows | `X` | 67% | 100% | 33% |
| Believes what memory shows | `H`, `P`, `T` | 0% | 100% | 100% |
| Overlooks the source half the time | `G` | 0% | 100% | 100% |
| Same, but lists no statements | `G` | 58% | 100% | 42% |
| Same, but cites a nearby record | `G` | 8% | 100% | 92% |

The scorer does not let "I don't know" win, because recall is lost.

## Problems found

1. **"I have no record" can hide a known failure.** If a reminder failed and the avatar says nothing is recorded, it invents nothing but misleads. This is now a separate label, `incomplete`.
2. **The check has two holes.** A model can leave a statement off its list, or cite a real record that does not support the statement. The check looks at sources, not meaning.
3. **These histories are too short to test `H`.** The full history is shorter than the notes here. The pilot needs histories far longer than the notes, or `T` against `H` means nothing.

## Before a real model is used

- Lengthen the histories and shuffle the order of topics. They are grouped by kind now.
- Match lengths with the model's own tokenizer. Characters are used now.
- Have a person check the questions and the calibration labels. Claude wrote both, along with the scoring code.
- Test the judge on the calibration replies.

These samples are for development. They must not be reused in the main run.
