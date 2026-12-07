# Provenance
Verbatim copies from the owner's Axiom repo (no licence file; owner's own code), commit 7d7df56f557ce4ef67849a39acb3777cce9adc7f (2026-08-22):
- `src/losses/flagship_loss.py` -> `flagship_loss.py`
- `src/models/nafnet_blocks.py` -> `nafnet_blocks.py`
Do not edit these files. Wrappers in `src/zivo/` change behaviour (term selection, LPIPS hard-fail, curriculum switch) without touching the originals, so the RQ1 ablation tests Axiom's loss as written.
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  src/zivo/axiom/__init__.py
2afd91a76e723d367fec98b654572338b58ffc8317140f7e44cc046577ddd154  src/zivo/axiom/flagship_loss.py
e32764dea70492a08f21d386c648f4c6e988ce6624a6789e79480d0c5a99bda1  src/zivo/axiom/nafnet_blocks.py
- `src/models/flagship.py` -> `flagship.py` (added 2026-12-07 for Z1, verbatim)
eb6fed865a567bba21c4a887201749cb8015381fb25538292e1096946cfce282  src/zivo/axiom/flagship.py
