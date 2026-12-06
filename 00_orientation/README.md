# 00 — Orientation

> Before the first lesson: prove the environment works and learn how this
> repository is meant to be studied.

**Notebook:** `00_environment.ipynb`

## Run it

```bash
uv sync
uv run jupyter lab
```

Open the notebook, run the cells one by one, and confirm the versions print
without errors.

## What this phase establishes

- Python, NumPy, OpenCV, Matplotlib, scikit-image, and scikit-learn all import.
- Images are loaded through `cvlab.io`, so colour order is RGB everywhere.
- The lab is **headless** (WSL, no display): draw with Matplotlib, never
  `cv2.imshow`.
- Every notebook finds the repository root by walking up to `pyproject.toml`.

## How to study (the loop that actually works)

1. **Read** the notebook top to bottom without running it.
2. **Predict** what each cell will output.
3. **Run** cell by cell; stop at every surprise.
4. **Break** it: change a parameter, remove a line, see what happens.
5. **Close** the notebook and re-implement the key function from memory.
6. **Write** a session note: what you can explain, the evidence, what is fuzzy.

> Understanding is the deliverable. A finished notebook you cannot explain is
> not finished.
