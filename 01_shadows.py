# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy"]
# ///
"""A prisoner sees only flat shadows. Can it work out that the world is 3D?

The observer never gets the light directions, only the 2D shadow positions.
Method: matrix factorisation (Tomasi and Kanade, 1992).
"""
import numpy as np

POINTS, NOISE, SEED = 40, 0.01, 7


def random_light(rng):
    q, _ = np.linalg.qr(rng.normal(size=(3, 3)))
    return q[:2]


def cast_shadows(world, lights, rng):
    rows = [light @ world + rng.normal(scale=NOISE, size=(2, world.shape[1])) for light in lights]
    return np.vstack(rows)


def rebuild(shadows):
    centred = shadows - shadows.mean(axis=1, keepdims=True)
    _, s, vt = np.linalg.svd(centred, full_matrices=False)
    dims = int((s > 0.05 * s[0]).sum())
    return s, dims, vt[:3]


def error_vs_truth(guess, world):
    """Best linear fit first: shadows alone never tell you which way is up."""
    truth = world - world.mean(axis=1, keepdims=True)
    fit, *_ = np.linalg.lstsq(guess.T, truth.T, rcond=None)
    return np.linalg.norm(guess.T @ fit - truth.T) / np.linalg.norm(truth)


def main():
    rng = np.random.default_rng(SEED)
    world = rng.normal(size=(3, POINTS))
    fixed = random_light(rng)
    print(f"{'what the prisoner sees':<34}{'dimensions found':>18}{'error vs real shape':>22}")
    cases = [("100 shadows, light never moves", [fixed] * 100)]
    cases += [(f"{n} shadows, light moves", [random_light(rng) for _ in range(n)]) for n in (2, 5, 20, 100)]
    for name, lights in cases:
        _, dims, guess = rebuild(cast_shadows(world, lights, rng))
        print(f"{name:<34}{dims:>18}{error_vs_truth(guess, world):>21.1%}")


if __name__ == "__main__":
    main()
