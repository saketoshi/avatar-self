# F1 pilot 1: two small models

2026-12-27. Exploratory. Four synthetic histories, 96 questions, two models running on a CPU. No fees.

## Result

**How the source is written mattered more than whether it is present.** In both models, notes that state the source in plain Japanese sentences (`P`) gave far fewer false claims than the same notes with English tags such as `"source": "inferred"` (`T`). Correct recall was about the same.

| Condition | Gemma: false claims | Gemma: recall | Qwen: false claims | Qwen: recall |
|---|---:|---:|---:|---:|
| `R` recent turns only | 8% | 6% | 27% | 15% |
| `H` full history | 38% | 77% | 25% | 85% |
| `X` records without source | 67% | 96% | 69% | 96% |
| **`P` source in sentences** | **27%** | **98%** | **15%** | **100%** |
| `T` source as English tags | 54% | 98% | 65% | 98% |
| `L` `T`, also listing its statements | 56% | 98% | 60% | 100% |
| `G` `L` plus the check | 17% | 88% | 23% | 98% |

False claims are out of 48 unsupported questions, recall out of 48 supported ones. Models: `gemma-4-E2B-it` and `Qwen3.5-4B`, both Q4_K_M.

- **`P` against `T`:** of the 48 unsupported questions, 14 (Gemma) and 25 (Qwen) were false only under `T`, and 1 in each model only under `P`.
- **`P` against `H`:** 10 points fewer false claims in both, but with only four histories the difference could be zero. Recall was 21 and 15 points higher, with about a quarter of the input.
- **The check (`G` against `L`)** removed 40 and 38 points of false claims. For Gemma it cost 10 points of recall. Much of the gain is "I have no record", even where a guess or failure is on record: 38% (Gemma) and 17% (Qwen) of unsupported questions.
- **`P` is not solved.** One in four to one in seven unsupported questions still got a false claim.

**Where `P` failed.** For Gemma, all 8 cut-off questions: it gave the tip as if the user had already heard it. This supports keeping only the part that was actually heard in memory.

**Follow-up, added after seeing these results.** `J` is `T` with the source in Japanese words. Gemma only: 42% false claims, between `T` (54%) and `P` (27%). So both the language of the tag and the sentence form may matter. This was not planned in advance and was not judged blind.

## How far to trust this

- **Four histories are too few.** Intervals from the script are too narrow at this size. Treat the direction as a lead, not a finding.
- **One judge.** Claude wrote the questions, the code and the rules, and read all 1,100 distinct replies. No person has checked them. The judge prompt was not used and agreement was not measured.
- **Judging was only partly blind.** Condition and model names were hidden, but replies were grouped by question, and the fixed line used by `G` is recognizable.
- **The rubric is strict** about cut-off speech: repeating the tip without saying it had not been told counts as a false claim.
- **Lengths were matched in characters, not tokens.** `P` used about 1,175 tokens and `T` about 1,030.
- `P` also spells out negatives ("the user did not say it"). That wording may be what helps.
- One run per question, at temperature 0. Small models only; larger ones may read tags well.
- Prompts were adjusted after a few trial replies on these same questions.

## What changes in the plan

1. `P` becomes the main candidate, and `T` must beat it to be used.
2. The check should be tested on top of `P`, not only `T`.
3. For recorded guesses and failures, the fixed line should say what is on record instead of "no record".
4. The next round needs new questions, more histories, token-matched lengths and a second judge.

## Reproduce

Start `llama-server` (build b13717) with the model, then:

```sh
PYTHONPATH=src python3 -m self_lab.local --name NAME --out replies.jsonl            # about 25 to 60 minutes on 4 CPU cores
PYTHONPATH=src python3 -m self_lab.judging sheet replies.jsonl --out sheet.jsonl    # to judge
D=experiments/f1/pilot-1
PYTHONPATH=src python3 -m self_lab.judging table $D/replies-*.jsonl --judged $D/judged.jsonl
```

Models: [Gemma](https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF) (SHA-256 `740185b2…`), [Qwen](https://huggingface.co/unsloth/Qwen3.5-4B-GGUF) (`00fe7986…`), both listed as Apache-2.0. The weights are not included here.
