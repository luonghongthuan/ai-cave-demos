# AI cave demos

Four small Python programs behind the post "Plato's cave and the AI rumours of December 2026"
([English](https://luonghongthuan.com/en/blog/ai-rumours-plato-cave-fact-check/),
[Tiếng Việt](https://luonghongthuan.com/vi/blog/ai-rumours-plato-cave-fact-check/)).

They are toys. Each one shows a single mechanism on a laptop CPU; none of them measures a real AI lab or a real product.

## Run

Install [uv](https://docs.astral.sh/uv/), then:

```bash
uv run --script 01_shadows.py
uv run --script 02_lost_label.py
uv run --script 03_hidden_channel.py
uv run --script 04_inherited_trait.py   # about 100 seconds on an M1 Ultra
```

uv reads the dependencies from the header of each file. No API key, no GPU, no download of a language model.

## What each one shows

| Demo | Question | Result on my machine |
|---|---|---|
| `01_shadows.py` | Can a prisoner who sees only 2D shadows find out that the world is 3D? | Fixed light: 2 dimensions, 55.7% error. Moving light, 5 shadows: 3 dimensions, 0.6% error |
| `02_lost_label.py` | What happens to a "keep out of training" label when agents rewrite each other's notes? | After 6 rounds, 18.7% of what passes the label filter descends from held-back notes. An ancestry filter stops all of it but throws away 37.7% of the notes |
| `03_hidden_channel.py` | Can a dull status report carry a second message? | A keyword monitor finds nothing, the reader gets `COME HOME`, a paraphrase destroys it |
| `04_inherited_trait.py` | Can a network learn digits without ever seeing one? | Copying a teacher's 3 meaningless outputs on noise: 96.8% with the same starting weights, 8.3% with different ones |

Expected output is in [`expected/`](expected). Demos 1 to 3 are deterministic. Demo 4 uses fixed seeds, but the last digits can differ between BLAS builds.

## Limits

- Demo 1 uses orthographic shadows with known point matches, and the shape is recovered only up to a linear transform. Shadows never tell you which way is up.
- Demo 2 is a simulation. The 80% label-keeping rate and the 3 reads per note are my assumptions, so read the direction, not the exact percentages.
- Demo 3 is a code agreed in advance. It says nothing about how often real agents do this.
- Demo 4 is a small version of the MNIST experiment in Cloud et al., ["Subliminal Learning"](https://arxiv.org/abs/2507.14805) (2025), on scikit-learn's 8x8 digits.

The factorisation in demo 1 is from Tomasi and Kanade, "Shape and Motion from Image Streams under Orthography" (1992).

## License

MIT
