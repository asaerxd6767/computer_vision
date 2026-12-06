# Projects

> Capstones are where a phase stops being theory. They are **not** the main
> path: the notebooks come first, and a project reuses what they taught.

| # | Project | Build after | What it proves |
|---|---|---|---|
| 01 | `01_document_scanner` | 03_geometry + 04_segmentation | edges → contours → 4 corners → perspective warp → threshold |

## How a capstone fits

- One folder: `projects/NN_name/`.
- A short `README.md`: the pipeline, a before/after figure, how to run it, and
  what failed on the way.
- Code can be a notebook or a small script. If a helper is reused elsewhere, it
  graduates to `cvlab/`.
- The full brief, success criteria, and Flutter plan live in the Obsidian
  vault under `Projects/Computer Vision/Capstones/`.
- Flutter front-ends live in a **separate repository** and link back here. The
  Python repo stays pure.

## Rule

Do not start a capstone to avoid a notebook you are avoiding. The project is
evidence that the phase landed, not a replacement for it.
