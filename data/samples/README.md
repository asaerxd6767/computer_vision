# Sample images

These small images are committed so every lesson is reproducible without a
download step.

| File | What it is | Source / licence |
|---|---|---|
| `astronaut.png` | Colour portrait used for channels and colour spaces | NASA, public domain (via scikit-image) |
| `coins.png` | Grayscale coins used for filtering and histograms | scikit-image sample data |

Regenerate them with:

```bash
uv run python scripts/make_samples.py
```

Larger datasets belong in `data/raw/`, which is gitignored.
