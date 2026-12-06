# Projects

Capstones live here, one folder each. A capstone reuses `cvlab` but is allowed
to grow its own helpers; anything genuinely reusable graduates back into
`src/cvlab/`.

| # | Project | Pipeline | Status |
|---|---|---|---|
| 01 | `01_document_scanner` | grayscale → blur → edges → contours → 4-corner polygon → perspective warp → adaptive threshold | planned |

## Rules

- One folder per project: `projects/NN_name/`.
- Every project has a `README.md` with before/after figures, a `main.py` that
  runs headless, and tests for the geometry or maths it introduces.
- Keep sample inputs small (`data/samples/`) or document how to fetch them
  (`data/raw/`).
- Flutter front-ends live in a **separate repository** and link back here.
