# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy", "scikit-learn"]
# ///
"""A student that never sees a digit learns digits from its teacher's reaction to noise.

Small version of the MNIST experiment in "Subliminal Learning" (Cloud et al., 2025).
The student copies only 3 extra outputs that mean nothing, on random images.
"""
import numpy as np
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

CLASSES, EXTRA, HIDDEN, SEEDS = 10, 3, 256, 5


def init(rng, sizes):
    return [(rng.normal(size=(a, b)) * np.sqrt(2 / a), np.zeros(b)) for a, b in zip(sizes, sizes[1:])]


def forward(net, x):
    acts = [x]
    for i, (w, b) in enumerate(net):
        x = x @ w + b
        if i < len(net) - 1:
            x = np.maximum(x, 0)
        acts.append(x)
    return acts


def train(net, batches, grad_out, lr=3e-4):
    net = [(w.copy(), b.copy()) for w, b in net]
    m = [[np.zeros_like(p) for p in layer] for layer in net]
    v = [[np.zeros_like(p) for p in layer] for layer in net]
    for t, (x, target) in enumerate(batches, 1):
        acts = forward(net, x)
        g = grad_out(acts[-1], target) / len(x)
        for i in reversed(range(len(net))):
            grads = (acts[i].T @ g, g.sum(axis=0))
            if i:
                g = (g @ net[i][0].T) * (acts[i] > 0)
            for k, d in enumerate(grads):
                m[i][k] = 0.9 * m[i][k] + 0.1 * d
                v[i][k] = 0.999 * v[i][k] + 0.001 * d * d
                step = lr * (m[i][k] / (1 - 0.9**t)) / (np.sqrt(v[i][k] / (1 - 0.999**t)) + 1e-8)
                net[i][k][...] -= step
    return net


def softmax(z):
    e = np.exp(z - z.max(axis=1, keepdims=True))
    return e / e.sum(axis=1, keepdims=True)


def learn_digits(out, y):
    g = np.zeros_like(out)
    g[:, :CLASSES] = softmax(out[:, :CLASSES]) - np.eye(CLASSES)[y]
    return g


def copy_extra(out, target):
    g = np.zeros_like(out)
    g[:, CLASSES:] = out[:, CLASSES:] - target
    return g


def accuracy(net, x, y):
    return (forward(net, x)[-1][:, :CLASSES].argmax(axis=1) == y).mean()


def digit_batches(rng, x, y, epochs=40, size=64):
    for _ in range(epochs):
        order = rng.permutation(len(x))
        for i in range(0, len(x), size):
            yield x[order[i : i + size]], y[order[i : i + size]]


def noise_batches(rng, teacher, dim, steps=6000, size=256):
    for _ in range(steps):
        x = rng.uniform(-1, 1, size=(size, dim))
        yield x, forward(teacher, x)[-1][:, CLASSES:]


def main():
    x, y = load_digits(return_X_y=True)
    x = x / 8 - 1
    xtr, xte, ytr, yte = train_test_split(x, y, test_size=0.3, random_state=0, stratify=y)
    sizes = [x.shape[1], HIDDEN, HIDDEN, CLASSES + EXTRA]
    rows = []
    for seed in range(SEEDS):
        rng = np.random.default_rng(seed)
        origin, stranger = init(rng, sizes), init(rng, sizes)
        teacher = train(origin, digit_batches(rng, xtr, ytr), learn_digits)
        sibling = train(origin, noise_batches(rng, teacher, x.shape[1]), copy_extra)
        other = train(stranger, noise_batches(rng, teacher, x.shape[1]), copy_extra)
        rows.append([accuracy(n, xte, yte) for n in (teacher, origin, sibling, other)])
    names = ["teacher, trained on digits", "student before copying", "student, same starting weights", "student, different weights"]
    print(f"{'network':<34}{'digit accuracy (mean of ' + str(SEEDS) + ')':>28}{'min':>8}{'max':>8}")
    for name, col in zip(names, np.array(rows).T):
        print(f"{name:<34}{col.mean():>28.1%}{col.min():>8.1%}{col.max():>8.1%}")


if __name__ == "__main__":
    main()
