# ZIVO

ZIVO is an image restoration model meant to work across imaging domains: ordinary photos, light and fluorescence microscopy, electron microscopy (SEM) and material-surface images. It removes noise and blur and restores lost resolution. It is the last model in a series: Model 1 (U-Net baseline) → Axiom ([github.com/ashvyagni/Axiom](https://github.com/ashvyagni/Axiom)) → ZIVO.

**Status (2026-12-07): in development. No trained ZIVO model and no benchmark result yet.** Numbers appear here only once a run backs them.

Articles and notes: [ashvyagni.github.io/Zivo](https://ashvyagni.github.io/Zivo/)

## Why another restoration model
Most all-in-one restoration models are trained and tested on natural photos. The papers themselves name cross-domain transfer and sensor-specific noise as unsolved (see `research/literature/LIT_08_universal_restoration_2026.md`, section 3). ZIVO targets that gap: one model, many instruments.

## Repository
| Path | What it is |
|---|---|
| `src/zivo/data.py` | Paired `.npy` dataset, grouped and hashed splits |
| `src/zivo/metrics.py` | PSNR, SSIM, FRC |
| `src/zivo/losses.py` | Ablation loss with switchable terms |
| `src/zivo/model.py` | SmallNAFNet baseline |
| `src/zivo/arch/` | ZIVO candidate architectures (Z-LR, Restormer-style blocks) and the model builder |
| `src/zivo/axiom/` | Axiom's FlagshipNet and 12-term loss, vendored verbatim for fair comparison |
| `scripts/` | `train.py`, `evaluate.py` (refuses the test split unless asked), `smoke_test.py`, data tools |
| `configs/` | Run configs |
| `research/` | Literature reviews, degradation models, dataset matrix |
| `docs/` | Source of the GitHub Pages site |

## Quick check
```bash
pip install -r requirements.txt
python -I scripts/smoke_test.py /tmp/zivo_smoke
```
The smoke test trains on synthetic pairs for a few steps and checks the plumbing. It reports no research numbers.

## Rules this project keeps
- Every reported number comes from a run that can be repeated from this repo.
- Test splits are touched once, at the end.
- Datasets keep their own licences. DIV2K is for academic research only, and FMD has no stated image licence. Data files are never committed.
