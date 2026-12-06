# 05 — Features & Matching

> **Big question:** what makes a point interesting, and how do I recognise it
> again in another image?

Corners are local evidence that survives translation, rotation, and often
scale. This phase moves from “every pixel” to “a few meaningful points”.

## Notebook

| # | Notebook | Idea |
|---|---|---|
| 09 | `09_features_matching.ipynb` | Harris corners, ORB/SIFT descriptors, brute-force and ratio-test matching, HOG |

## Checkpoint

- [ ] I can explain why a flat region and a straight edge are poor features.
- [ ] I can read the Harris response and threshold it.
- [ ] I can detect ORB keypoints and describe them.
- [ ] I can match descriptors and reject ambiguous matches with Lowe's ratio test.
- [ ] I can explain what HOG captures and where it is used.

## Sources

- Szeliski §6–7
- Stanford reader — features and matching
- *Learning OpenCV 5* — ORB, SIFT, `BFMatcher`
