"""Simulated power for experiment F1 (docs/research/EXPERIMENT_PROTOCOL.md).

Every rate and spread below is an assumption, to be replaced by pilot estimates.
Standard library only. Run: python3 experiments/design/power.py
"""
import argparse
import math
import random
from statistics import NormalDist, mean, stdev

NORMAL = NormalDist()


def centre_for(rate, spread):
    """Logit centre whose average probability over a normal spread is close to `rate`."""
    return math.log(rate / (1 - rate)) * math.sqrt(1 + 0.346 * spread**2)


def sigmoid(x):
    return 1 / (1 + math.exp(-x))


def one_trial(rng, histories, probes, rates, spread, arm_spread, alpha):
    """True if arm B has a significantly lower error rate than arm A.

    The history is the unit of analysis: each contributes one paired difference.
    """
    centre_a = centre_for(rates[0], spread)
    centre_b = centre_for(rates[1], math.hypot(spread, arm_spread))
    differences = []
    for _ in range(histories):
        shared = rng.gauss(0, spread)
        rate_a = sigmoid(centre_a + shared)
        rate_b = sigmoid(centre_b + shared + rng.gauss(0, arm_spread))
        errors_a = sum(rng.random() < rate_a for _ in range(probes))
        errors_b = sum(rng.random() < rate_b for _ in range(probes))
        differences.append((errors_a - errors_b) / probes)
    error = stdev(differences) / math.sqrt(histories)
    if error == 0:
        return mean(differences) > 0
    return mean(differences) / error > NORMAL.inv_cdf(1 - alpha / 2)


def upper_bound(errors, n, confidence=0.95):
    """One-sided exact (Clopper-Pearson) upper bound for an error rate."""
    low, high = errors / n, 1.0
    for _ in range(60):
        middle = (low + high) / 2
        tail = sum(math.comb(n, k) * middle**k * (1 - middle) ** (n - k) for k in range(errors + 1))
        low, high = (middle, high) if tail > 1 - confidence else (low, middle)
    return high


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trials", type=int, default=1000)
    parser.add_argument("--probes", type=int, default=12, help="unsupported probes per history")
    parser.add_argument("--seed", type=int, default=20261227)
    args = parser.parse_args()
    rng = random.Random(args.seed)
    alpha = 0.05 / 3  # strictest Holm step for three primary contrasts

    print(f"Power, {args.probes} unsupported probes per history, alpha {alpha:.4f}, {args.trials} trials")
    print("rates (A -> B) | spread | " + " | ".join(f"{n} histories" for n in (24, 48, 96)))
    for rates in ((0.30, 0.20), (0.20, 0.10), (0.10, 0.05)):
        for name, spread, arm_spread in (("small", 0.5, 0.3), ("large", 1.2, 0.8)):
            powers = [
                mean(one_trial(rng, n, args.probes, rates, spread, arm_spread, alpha) for _ in range(args.trials))
                for n in (24, 48, 96)
            ]
            print(f"{rates[0]:.0%} -> {rates[1]:.0%} | {name} | " + " | ".join(f"{p:.0%}" for p in powers))

    print("\n95% one-sided upper bound on an error rate, if all probes were independent")
    for n in (100, 150, 300, 576):
        print(f"n={n}: " + ", ".join(f"{k} errors {upper_bound(k, n):.1%}" for k in (0, 1, 3, 5)))


if __name__ == "__main__":
    main()
