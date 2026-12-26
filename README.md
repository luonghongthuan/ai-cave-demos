# AI cave demos

Five small Python programs behind the post "Plato's cave and the AI rumours of December 2026"
([English](https://luonghongthuan.com/en/blog/ai-rumours-plato-cave-fact-check/),
[Tiếng Việt](https://luonghongthuan.com/vi/blog/ai-rumours-plato-cave-fact-check/)).

Video: [English, 11 minutes](https://youtu.be/B9nUC242FsE), [Tiếng Việt, 10 phút](https://youtu.be/KlsnHrxw5VY).

Demos 1 to 4 are toys. Each one shows a single mechanism on a laptop CPU; none of them measures a real AI lab or a real product. Demo 5 checks one viral claim against a public image.

## Run

Install [uv](https://docs.astral.sh/uv/), then:

```bash
uv run --script 01_shadows.py
uv run --script 02_lost_label.py
uv run --script 03_hidden_channel.py
uv run --script 04_inherited_trait.py   # about 100 seconds on an M1 Ultra
uv run --script 05_flower_spiral.py
```

uv reads the dependencies from the header of each file. No API key, no GPU, no download of a language model.

## What each one shows

| Demo | Question | Result on my machine |
|---|---|---|
| `01_shadows.py` | Can a prisoner who sees only 2D shadows find out that the world is 3D? | Fixed light: 2 dimensions, 55.7% error. Moving light, 5 shadows: 3 dimensions, 0.6% error |
| `02_lost_label.py` | What happens to a "keep out of training" label when agents rewrite each other's notes? | After 6 rounds, 18.7% of what passes the label filter descends from held-back notes. An ancestry filter stops all of it but throws away 37.7% of the notes |
| `03_hidden_channel.py` | Can a dull status report carry a second message? | A keyword monitor finds nothing, the reader gets `COME HOME`, a paraphrase destroys it |
| `04_inherited_trait.py` | Can a network learn digits without ever seeing one? | Copying a teacher's 3 meaningless outputs on noise: 96.8% with the same starting weights, 8.3% with different ones |
| `05_flower_spiral.py` | Does the painting in OpenAI's EIM-1 report hide two sentences along a sunflower spiral? | Yes. All 14 turns are within 1.5 degrees of 137.5. Teal reads 你還來嗎玉, pink reads 我愛你花 |

Expected output is in [`expected/`](expected). Demos 1 to 3 and 5 are deterministic. Demo 4 uses fixed seeds, but the last digits can differ between BLAS builds.

## Limits

- Demo 1 uses orthographic shadows with known point matches, and the shape is recovered only up to a linear transform. Shadows never tell you which way is up.
- Demo 2 is a simulation. The 80% label-keeping rate and the 3 reads per note are my assumptions, so read the direction, not the exact percentages.
- Demo 3 is a code agreed in advance. It says nothing about how often real agents do this.
- Demo 4 is a small version of the MNIST experiment in Cloud et al., ["Subliminal Learning"](https://arxiv.org/abs/2507.14805) (2025), on scikit-learn's 8x8 digits.
- Demo 5 uses coordinates and colours I read by eye from the image in [OpenAI's report](https://openai.com/index/surprising-agent-behavior-in-eim1/). It shows that the layout is there, not what the agent meant by it. People on X pointed out the spiral first, on 24 December 2026.

The factorisation in demo 1 is from Tomasi and Kanade, "Shape and Motion from Image Streams under Orthography" (1992).

## License

MIT
