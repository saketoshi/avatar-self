# Avatar Self

Research on functional self-modeling for conversational avatars: can an avatar keep an accurate, correctable account of what it was told, what it only guessed, what it did, and what it can do?

This is about behavior that can be checked against a log. It makes no claim about consciousness or real feelings.

**Status: research plan and a dry run with scripted fake models. No real model has been tested yet.**

The first question is practical: does keeping the source of each piece of knowledge reduce made-up claims ("you told me…", "I sent it"), beyond giving the model the full history?

| Document | Contents |
|---|---|
| [Literature map](docs/research/LITERATURE_MAP.md) | What is known, how each source was checked, and what is missing |
| [Hypotheses](docs/research/HYPOTHESES.md) | What we expect, and what would prove it wrong |
| [Experiment protocol](docs/research/EXPERIMENT_PROTOCOL.md) | Experiment F1: conditions, test items, scoring, decision rules |
| [F1 dry run](experiments/f1/README.md) | Sample questions in Japanese, pipeline, and problems found |
| [power.py](experiments/design/power.py) | Sample-size simulation. Python standard library only |

Related repositories: [avatar-genome](https://github.com/saketoshi/avatar-genome) (memory and motivation), [avatar-runtime](https://github.com/saketoshi/avatar-runtime) (execution log and permissions), [avatar-forge](https://github.com/saketoshi/avatar-forge) (body, voice and conversation).

## License

[MIT](LICENSE)
