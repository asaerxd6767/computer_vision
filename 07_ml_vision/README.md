# 07 — Classical ML for Vision

> **Big question:** how do I turn an image into a feature vector a classifier
> can use — and evaluate it honestly?

Before deep learning, vision meant hand-designed features plus a classifier.
That pipeline is still the right baseline, and it teaches evaluation discipline.

## Notebook

| # | Notebook | Idea |
|---|---|---|
| 11 | `11_classical_ml.ipynb` | HOG features, PCA/eigenfaces, kNN/SVM, train/test split, confusion matrix |

## Checkpoint

- [ ] I can build a feature matrix from images.
- [ ] I can explain why the split must happen before any fitting.
- [ ] I can train kNN and SVM on the same features and compare them.
- [ ] I can read a confusion matrix and name the failure mode.
- [ ] I can explain eigenfaces as PCA on aligned faces.

## Sources

- Machine Learning course (Lec 01–07)
- Szeliski §5–6
- Stanford reader — recognition

> The ML course is the theory; this notebook is the vision-specific version.
