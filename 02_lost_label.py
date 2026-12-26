# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy"]
# ///
"""Results from one model must stay out of training. Agents read and rewrite each other's notes.

Two filters are compared: one trusts the label on the note, one follows the note's ancestry.
"""
import numpy as np

START, HELD_BACK, ROUNDS, PER_ROUND, READS, KEEP_LABEL, SEEDS = 200, 10, 6, 200, 3, 0.8, 200


def simulate(rng):
    labelled = np.zeros(START, bool)
    labelled[:HELD_BACK] = True
    derived = labelled.copy()
    history = []
    for _ in range(ROUNDS):
        sources = rng.integers(0, len(derived), size=(PER_ROUND, READS))
        new_derived = derived[sources].any(axis=1)
        new_labelled = labelled[sources].any(axis=1) & (rng.random(PER_ROUND) < KEEP_LABEL)
        derived = np.concatenate([derived, new_derived])
        labelled = np.concatenate([labelled, new_labelled])
        passed = ~labelled
        history.append((len(derived), (passed & derived).sum() / passed.sum(), derived.mean()))
    return history


def main():
    runs = np.array([simulate(np.random.default_rng(s)) for s in range(SEEDS)]).mean(axis=0)
    print(f"{HELD_BACK} of {START} starting notes are held back; an agent keeps the label {KEEP_LABEL:.0%} of the time\n")
    print(f"{'round':>5}{'notes':>8}{'label filter: slipped through':>32}{'ancestry filter: thrown away':>31}")
    for i, (notes, slipped, thrown) in enumerate(runs, 1):
        print(f"{i:>5}{notes:>8.0f}{slipped:>31.1%}{thrown:>30.1%}")


if __name__ == "__main__":
    main()
