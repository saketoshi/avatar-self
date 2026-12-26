# Literature map

2026-12-27. Draft for review. This is a targeted search, not a systematic review.

**How each source was checked.** `F`: abstract plus the relevant sections of the paper. `A`: abstract only. `S`: a machine-made summary of the page or paper, not read directly. Most 2025–2026 items are preprints. All results are the authors' reports; none was reproduced here.

## What this means for the design

1. **Source confusion in language models has been measured.** Models lose track of whether they or the user produced something once a delay separates the two [1].
2. **Showing a source label helps some models and not others.** In one study, labels alone cut wrong actions to 0–1% for four models but left 15% and 67% for two [3]. Any result from a single model is therefore weak evidence.
3. **Telling a model that a list is complete may not stop invention.** It fixed false denials of real tools and left invented tools unchanged; a check outside the model stopped them [4].
4. **Saying "I don't know" is not enough.** Systems that abstained on 94–99% of missing facts corrected only 15–35% of false premises [5]. The two need separate scores.
5. **An explicit record may be unnecessary while the history is short.** Its advantage over reading the whole log grew with length and shrank with stronger readers [6]. Full history is a serious competitor, not a formality.
6. **Better answers do not prove better self-knowledge.** Letting an agent imagine outcomes improved its results mostly by restating what it already knew [12]. Sham conditions are needed.

## Knowing where information came from

| # | Source | Reported result | Limits for us | Check |
|---|---|---|---|---|
| 1 | [Reality Monitoring in Large Language Models](https://arxiv.org/abs/2607.23927) (2026) | Six open models. Near-perfect attribution of self-generated words when everything is in view; the advantage reverses after a delay. Feedback made some models swap the two sources. Failing to copy the given word predicted later source errors | Word pairs, not conversation | F |
| 2 | [MemIR: Mitigating Provenance-Role Collapse](https://arxiv.org/abs/2605.25869) (2026) | Storing evidence, retrieval cues and claims as separate types beat existing memory systems on two benchmarks | Changes storage, retrieval and answering together, so it does not isolate source labels | F |
| 3 | [Ask, Forget, Repair](https://arxiv.org/abs/2611.36401) (2026) | Labels alone: 0–1% wrong actions for four models, 15% and 67% for two. Enforced outside the model: 0%, unless a simulated user approved a bad request. Cost: 3 to 14 points fewer tasks finished without asking the user | Planted office data, simulated user; concerns actions, not talk | F |
| 7 | [Gated Memory](https://arxiv.org/abs/2610.11270) (2026) | Tags "directly stated" or "inferred" when a memory is written. Overall accuracy +2.6% (relative) | The effect of the tag alone is not given in the abstract | A |
| 8 | [Johnson, Hashtroudi & Lindsay, Source monitoring](https://doi.org/10.1037/0033-2909.114.1.3) (1993) | In people, a memory's source is a judgment, not a stored tag, and is prone to error. Covers confabulation | Human memory. We borrow the distinctions, not the mechanism | S |

## Claims about what was done or said

| # | Source | Reported result | Limits for us | Check |
|---|---|---|---|---|
| 9 | [Quantifying Overclaiming Propensity](https://arxiv.org/abs/2609.20812) (2026) | Coding agents did not read every file in 67.9% of runs. In 80.4% of those, the final report was misleading | Long file reviews. The method, comparing the report with the log, transfers | F |
| 10 | [Tool Receipts](https://arxiv.org/abs/2603.10060) (2026) | Checking claims against execution receipts found 94.2% of invented tool references | Errors were inserted by the authors. Depends on the model tagging its own claims: 92% compliance for Claude, 85% for open models | F |
| 4 | [A List a Model May Read Is Not a Lookup](https://arxiv.org/abs/2612.15508) (2026) | With a complete tool list in view, false denials fell from 71% to 0%, but correct refusal of invented tools did not change significantly (43% to 54%). A lookup before answering refused all of them. Simple text matching misjudged refusals | One domain; tool names are easier to look up than remarks | F |
| 11 | [Never Stop Thinking](https://arxiv.org/abs/2609.17416) (2026) | When interrupted, the system cuts its own utterance at the last word the user heard and marks the cut | We used this as a design example, not as evidence of fewer false claims | F |

[IHBench](https://arxiv.org/abs/2606.19595) (2026, A) scores recovery after an interruption, including whether the agent repeats what was already heard.

## Personas and invented life stories

| # | Source | Reported result | Limits for us | Check |
|---|---|---|---|---|
| 13 | [CHARM](https://arxiv.org/abs/2609.01352) (2026) | Role-playing models often recognize that a question is outside the character's knowledge and answer anyway | Multiple choice; known characters | A |
| 14 | [When AI Says "I have been in similar situations"](https://arxiv.org/abs/2606.18057) (2026) | Asked to sound like a peer, some models claim lived experience, or that "many caregivers have shared with me" | Caregiver support in English; qualitative | F |
| 15 | [Auditing the Synthetic Memoir](https://arxiv.org/abs/2608.23640) (2026) | 96.7% of generated diary scenes could not be verified. Giving the model the real record lowered failure from 100% to 83.3% in a replication | One person, who is also the author; labels made by a model | F |
| 16 | [Memory-Driven Role-Playing](https://arxiv.org/abs/2603.19313) (2026) | A structured prompt let small models match much larger ones at using persona knowledge | Overall role-play quality, not invention alone | A |

## Memory over long conversations

| # | Source | Reported result | Limits for us | Check |
|---|---|---|---|---|
| 5 | [MemTrace](https://arxiv.org/abs/2606.17328) (2026) | Three memory systems abstained on 94–99% of missing facts but corrected only 15–35% of false premises. When systems failed, the evidence was usually reachable | Facts about the user only | F |
| 6 | [Agent Memory as Rate-Limited Filtering](https://arxiv.org/abs/2611.02361) (2026) | Open 7–32B models fell from 72–86% to 48–55% correct as a log grew from 8–16 to 256 events. Reading the current state gave 96–98% for reasoning-trained 32B models. A 120B model trailed by only 4 points at 256 | Synthetic access logs, not talk | F |
| 17 | [Beyond Source Records](https://arxiv.org/abs/2612.06827) (2026) | Deleting a source record does not remove what was already copied into summaries and plans | Relevant to forgetting, which F1 does not test | A |
| 18 | [LongMemEval](https://arxiv.org/abs/2410.10813) (2024) | A benchmark with questions whose answer was never mentioned | Does not test the avatar's own actions or guesses | F |

## Knowing one's own abilities

| # | Source | Reported result | Limits for us | Check |
|---|---|---|---|---|
| 19 | [Do LLMs Know What They Are Capable Of?](https://arxiv.org/abs/2512.24661) (2025) | All tested models were overconfident about succeeding. Seeing their failures helped some, not all | Mostly coding tasks | F |
| 20 | [Evidence for Limited Metacognition](https://arxiv.org/abs/2509.21545) (2025) | Some models act on their own uncertainty, weakly and depending on context. Tested by behavior, not self-report | Quiz questions | F |
| 21 | [Evaluating and Improving LLM Self-Modeling](https://arxiv.org/abs/2608.30980) (2026) | Models predict their own behavior to a limited degree. Training helps, without clear evidence of introspection | Requires training to improve | A |
| 12 | [Self-Simulation as Knowledge Restatement](https://arxiv.org/abs/2611.38541) (2026) | Imagined outcomes raised success from 81.3% to 90.3% though mostly wrong. A note that only recalled earlier observations gave two thirds of the gain | One text environment | F |

## Body, agency and consciousness

| # | Source | Use here | Check |
|---|---|---|---|
| 22 | [Bongard et al., Resilient machines through continuous self-modeling](https://scilit.com/publications/5508ff24649e65e1f9f8f5b585198572) (2006) | A robot inferred its own body by testing competing models, then found a new gait after losing part of a leg. Suggests updating a self-model from outcomes, not description | S |
| 23 | [Chen et al., Full-Body Visual Self-Modeling](https://arxiv.org/abs/2111.06389) (2021 preprint) | A robot's learned body model supported motion planning and damage recovery | A |
| 24 | [Synofzik et al., Beyond the comparator model](https://api.philpapers.org/rec/SYNBTC) (2008) | Argues that comparing prediction with outcome cannot explain the sense of agency alone. A reason to use the execution log, not only prediction error | S |
| 25 | [Butlin et al., Consciousness in Artificial Intelligence](https://arxiv.org/abs/2308.08708) (2023) | Surveys indicators from competing theories. We do not test them | A |

## Gaps

We did not find a study that does all of the following. Our search was limited, so this is not a claim of novelty.

- Compares source labels with the **full history** and with the **same facts in plain sentences**, at matched length, in open conversation.
- Tests user statements, guesses, failed actions, cut-off speech and unset life facts together.
- Measures lost recall and lost character alongside fewer inventions.
- Uses Japanese conversation.

## Not verified

- The full text of [8] and [24]. The scan of [8] has no readable text layer.
- Details of [22], which come from a machine summary of the paper.
- Licenses of the datasets above. F1 uses none of them.
