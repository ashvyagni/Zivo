# LIT_08 — Literature: universal / all-in-one image restoration (2024–2026)

Brief (subagent task). Follows COMMON_RULES.md.
Scope: published work 2024–2026 on universal / all-in-one image restoration — one model handling many
degradation types and/or many imaging domains. Complements LIT_02 (AirNet, PromptIR, DA-CLIP, AdaIR,
DiffUIR, InstructIR, Perceive-IR, MoCE-IR, LoRA-IR, AdaptIR — not repeated as rows here).

Conventions:
- Section 1: one row per paper actually opened (arXiv abstract/PDF/HTML fetched in this run).
- Cells not read from the page are marked "unverified".
- Section 2: best reported PSNR per task for the 3-task and 5-task all-in-one settings, with source paper.
- Section 3: what the papers themselves say is unsolved (each bullet cited).
- No hype words unless a source supports them. Written incrementally.

## Section 1 — Papers

| model | arXiv ID or DOI | year | degradations/domains covered | params | reported result (benchmark + PSNR) | core idea in one line | code link + licence |
|---|---|---|---|---|---|---|---|
| UniRes | arXiv:2506.05599 | 2025 | complex degradations = arbitrary mixtures of known types; single- and complex-degradation datasets | unverified | unverified (no table read on abs page) | Diffusion framework combining several specialised restoration models during sampling steps to transfer knowledge from well-isolated tasks to complex in-the-wild mixtures | arXiv page links nonexclusive-distrib 1.0; code link unverified |
| UniLDiff | arXiv:2507.23685 | 2025 | multi-task + mixed degradation settings (AiOIR) | unverified | unverified (no table read on abs page) | Latent diffusion all-in-one restoration with Degradation-Aware Feature Fusion injecting LQ features into each denoising step + Detail-Aware Expert Module routing in decoder | "Our code will be released" (abs page); licence arXiv nonexclusive-distrib 1.0 |
| DPMambaIR | arXiv:2504.17732 | 2025 | multiple degradations; mixed dataset of seven degradation types | unverified | mixed dataset (7 degradations): 27.69 dB / 0.893 PSNR/SSIM (abstract) | Fine-grained degradation extractor feeding a Degradation-Aware Prompt State Space Model (DP-SSM) as dynamic prompts + High-Frequency Enhancement Block | licence CC-BY 4.0 (arXiv page); code link unverified |
| DSwinIR (formerly "Content-Aware Transformer for All-in-One IR") | arXiv:2504.04869 | 2025 | all-in-one image restoration; 3-task and 5-task benchmarks (+ deweathering, composite) | unverified | +0.53 dB over GridFormer on 3-task benchmark, +0.87 dB on 5-task (abstract); own tables: 3-task avg 32.72/0.917, 5-task avg 30.20/0.913 (read in arXiv:2504.04869v3 Tables II/III) | Deformable Sliding Window Attention: token-centric sliding windows + content-aware deformable sampling replacing rigid window partitions | arXiv nonexclusive-distrib 1.0; code link unverified |
| AnyIR | arXiv:2504.14249 | 2025 (v1); TMLR 2026 | multiple degradations; four all-in-one restoration benchmarks | unverified | SOTA on four all-in-one benchmarks with 84% fewer params and 80% fewer FLOPs than baseline (abstract) | Joint embedding across degradations with gated sublatent reweighting and spatial-frequency parallel fusion, no prompts/LLMs | https://github.com/Amazingren/AnyIR (abs page); licence unverified |
| RestoreVAR | arXiv:2505.18047 | 2025 | all-in-one image restoration (generative) | unverified | unverified (no table read on abs page) | Visual autoregressive (VAR) scale-space generation for AiOR: coarse scales encode degradations, fine scales scene detail; >10x faster inference than LDM-based models | https://sudraj2002.github.io/restorevarpage/ (project page); licence CC-BY 4.0 (arXiv) |
| UnSCAR | arXiv:2603.07406 | 2026 | over sixteen degradations; seen + unseen domains; medical out-of-domain (per search snippet, not re-read) | unverified | unverified (no table read on abs page) | Multi-branch mixture-of-experts decomposing restoration knowledge across task-adaptable experts to avoid cross-degradation interference/catastrophic forgetting; degradation-control sliders, few-shot adaptation | licence CC-BY 4.0 (arXiv page); code link unverified |
| OneRestore | arXiv:2407.04621 | 2024 (ECCV 2024) | composite degradations from four physical corruption paradigms: low light, haze, rain, snow | unverified | unverified (no table read on abs page) | Transformer with cross-attention merging degraded scene descriptors (text or visual-attribute embeddings) with image features + composite degradation restoration loss with negative samples | https://github.com/gy65896/OneRestore (search-result page, not fetched); licence CC-BY 4.0 (arXiv) |
| PhyDAE | arXiv:2510.08653 | 2025 | remote sensing; haze, noise, blur, low-light (4 tasks) on MD-RSID, MD-RRSHID, MDRS-Landsat | unverified | superior across all four tasks on three benchmarks (abstract; no PSNR read) | Physics-guided two-stage cascade: Residual Manifold Projector + Frequency-Aware Degradation Decomposer turn implicit degradation features into explicit signals driving physics-aware experts with temperature-controlled sparse activation | https://github.com/HIT-SIRS/PhyDAE (abs page); licence arXiv nonexclusive-distrib 1.0 |
| TGPNet | arXiv:2604.02742 (DOI 10.1109/TGRS.2025.3649021, IEEE TGRS 2026) | 2026 | remote sensing across RGB, multispectral, SAR, thermal infrared: denoising, cloud removal, shadow removal, deblurring, SAR despeckling (5 tasks) | unverified | state-of-the-art on unified multi-task and unseen composite degradations (abstract; no PSNR read) | Task-Guided Prompting: learnable task-specific embeddings generate degradation-aware cues hierarchically modulating decoder features with shared weights | https://github.com/huangwenwenlili/TGPNet (code+benchmark "will be released"); licence CC-BY 4.0 (arXiv) |
| LLaRS | arXiv:2604.05629 | 2026 | multi-modal remote sensing; eleven restoration/enhancement tasks (dehazing, denoising, cloud removal, SR, pansharpening, spatiotemporal fusion, +5) | unverified | outperforms seven competitive models (abstract; no PSNR read) | Language-conditioned MoE foundation model: Sinkhorn-Knopp optimal transport aligns heterogeneous bands to semantic slots; three MoE layers (conv/channel/attention+LoRA) routed by text prompts; LLaRS1M million-scale dataset | https://github.com/yc-cui/LLaRS (abs page); licence arXiv nonexclusive-distrib 1.0 |
| AMIR | arXiv:2405.19769 | 2024 (MICCAI 2024) | medical: MRI super-resolution, CT denoising, PET synthesis | Restormer baseline 26.12M read in table; AMIR params unverified | all-in-one setting table read in HTML search snippet but not in fetched abs page — unverified here | Task-adaptive routing letting conflicting tasks choose different network paths in spatial and channel dimensions to mitigate shared-parameter gradient interference | https://github.com/Yaziwel/AMIR (abs page); licence arXiv nonexclusive-distrib 1.0 |
| DiffCode | arXiv:2507.19874 | 2025 (MICCAI 2025) | medical: MRI super-resolution, CT denoising, PET synthesis | unverified | superior quantitative/visual across three MedIR tasks (abstract; no PSNR read in fetched page) | Latent diffusion-enhanced vector-quantized codebook prior: task-adaptive codebook bank of task-specific HQ priors + diffusion-based latent refinement for prior retrieval | licence arXiv nonexclusive-distrib 1.0; code link unverified |
| FoundIR | arXiv:2412.01427 | 2024 (v1); ICCV 2025 | real-world universal restoration; million-scale dataset, 20 degradation types (20 types per ICCV video summary, not re-verified in paper text) | unverified | unverified (no table read on abs page) | Ensemble of a diffusion-based generalist model (degradation-agnostic representations, incremental learning) with degradation-aware specialist models, trained on million-scale real paired LQ-GT data | https://www.foundir.net (project page, abs); licence arXiv nonexclusive-distrib 1.0 |
| LoViF 2026 Challenge (benchmark report) | arXiv:2604.19445 | 2026 (CVPR Workshops 2026) | real-world all-in-one: blur, low-light, haze, rain, snow; subset of FoundIR dataset | n/a (benchmark report) | 124 registered participants, 9 valid final submissions (abstract); per-method PSNR not read here | Common benchmark + report analysing submitted methods for real-world all-in-one restoration | https://lowlevelcv.com/ (abs); licence arXiv nonexclusive-distrib 1.0 |
| DFPIR | arXiv:2505.12630 | 2025 (CVPR 2025) | dehazing, deraining, denoising, motion deblurring, low-light | 31.10M (read in DACG-IR Table and EvoIR Table) | 3-task avg 32.88/0.919; 5-task avg 30.64/0.913 (read in arXiv:2605.01236 Tables) | Degradation-aware channel-shuffling and attention-masking feature perturbations aligned to a unified parameter space via a Degradation-Guided Perturbation Block, guided by degradation prompts | https://github.com/TxpHome/DFPIR (abs page); licence CC-BY 4.0 (arXiv) |
| DACG-IR | arXiv:2605.01236 | 2026 | single-task, all-in-one, adverse weather, composite degradation settings | 30.86M (DACG-IR), 13.85M (DACG-IR-S) (read in own tables) | 3-task avg 33.02/0.921 (30.86M); 5-task avg 31.07/0.922 (read in arXiv:2605.01236 Tables) | Lightweight multi-scale degradation-aware module producing layer-wise prompts that guide attention temperature and output gating, plus spatial-channel dual-gated adaptive fusion | https://github.com/HlHomes/DACG-IR-code (abs page); licence arXiv nonexclusive-distrib 1.0 |
| EvoIR | arXiv:2512.05104 | 2025 | all-in-one: denoising, dehazing, deraining, deblurring, low-light | 36.68M (read in own tables) | 3-task avg 33.00/0.922; SOTS 32.08/0.982, Rain100L 39.07/0.985 (read in arXiv:2512.05104 Tables) | Frequency-Modulated Module splitting high/low-frequency branches + Evolutionary Optimization Strategy iteratively adjusting frequency-aware objectives via population-based evolution to mitigate gradient conflicts | licence arXiv nonexclusive-distrib 1.0; code link unverified |
| CWP-Net | arXiv:2603.03839 | 2026 (IEEE TIP 2026) | all-in-one, two all-in-one settings (abstract; datasets unverified) | unverified | unverified (no table read on abs page) | Causal-deconfounding analysis of AiOIR: wavelet attention modules disentangle degradation/semantic features (spurious correlation) and a wavelet prompt block generates an alternative variable to deconfound biased degradation estimation | licence arXiv nonexclusive-distrib 1.0; code link unverified |
| DA-RCOT | arXiv:2411.01656 | 2024 (v1); TPAMI 2025 (per DACG/EvoIR tables) | five degradations; paired and unpaired settings | 50.90M (read in DACG-IR Table) | 3-task avg 32.60/0.917; 5-task avg 30.40/0.911 (read in arXiv:2605.01236 Tables) | Models all-in-one restoration as optimal transport: Fourier-residual-guided transport cost + two-pass transport map where first-pass residual embeddings condition the second pass | https://github.com/xl-tang3/DA-RCOT (search-result page, not fetched); licence unverified |
| BioIR | NeurIPS 2025 (no arXiv ID located; URL https://neurips.cc/virtual/2025/poster/117751 fetched) | 2025 | single-degradation, all-in-one, composite degradation settings | 15.85M (BioIR-L, read in DACG-IR Table) | 3-task avg 32.87/0.921; 5-task avg 30.99/0.922 (BioIR-L, read in arXiv:2605.01236 Tables) | Bio-inspired Peripheral-to-Foveal (P2F) and Foveal-to-Peripheral (F2P) modules emulating human vision pathways for efficient universal restoration | https://github.com/c-yn/BioIR (search-result page, not fetched); licence unverified |

## Section 2 — Best reported PSNR per task, 3-task and 5-task settings

All numbers below were read in tables fetched in this run:
(a) DSwinIR arXiv:2504.04869v3 HTML, three-task table and five-task table (Table I defines the settings:
3-task = denoise + dehaze + derain on BSD400/WED train, test BSD68/CBSD68 σ15/25/50, SOTS, Rain100L;
5-task = adds motion deblurring (GoPro) and low-light (LOLv1));
(b) DACG-IR arXiv:2605.01236v1 HTML tables;
(c) EvoIR arXiv:2512.05104v2 HTML Tables 1-2.
Methods common to these tables carry identical values (e.g., AdaIR 31.06/38.64/34.12/31.45/28.19),
so the three sources look protocol-consistent with each other. UniLDiff (arXiv:2507.23685) uses a
different protocol (its 5-task dehazing for PromptIR is 29.52 vs 26.54 in the other two), so its
numbers are NOT mixed into the best-of selection below.

### 3-task setting (denoise, dehaze, derain)

| task | best PSNR (SSIM) | reported by | read in |
|---|---|---|---|
| Denoise CBSD68 σ=15 | 34.25 | DACG-IR | arXiv:2605.01236 table (runner-up: InstructIR 34.15, DSwinIR table; EvoIR 34.14) |
| Denoise CBSD68 σ=25 | 31.60 | DACG-IR | arXiv:2605.01236 table (runner-up: DSwinIR 31.59, DSwinIR table) |
| Denoise CBSD68 σ=50 | 28.35 | DACG-IR | arXiv:2605.01236 table (runner-up: Perceive-IR 28.31, DSwinIR table; DSwinIR 28.31) |
| Dehaze SOTS | 32.08 (0.982) | EvoIR | arXiv:2512.05104 Table 1 (runner-up: DFPIR 31.87, DACG-IR table; DSwinIR 31.86) |
| Derain Rain100L | 39.28 (0.986) | DACG-IR | arXiv:2605.01236 table (runner-up: EvoIR 39.07; VLU-Net 38.93 in DSwinIR table) |
| Average of 3-task | 33.02 (0.921) | DACG-IR | arXiv:2605.01236 table (runner-up: EvoIR 33.00; DSwinIR 32.72 in its own table) |

### 5-task setting (adds deblur GoPro, low-light LOL)

| task | best PSNR (SSIM) | reported by | read in |
|---|---|---|---|
| Denoise CBSD68 σ=25 | 31.57 (0.890) | DACG-IR | arXiv:2605.01236 five-task table (runner-up: BioIR-L 31.52, DACG-IR table) |
| Dehaze SOTS | 31.77 (0.981) | BioIR-L | arXiv:2605.01236 five-task table (runner-up: EvoIR 31.66; DFPIR 31.64) |
| Derain Rain100L | 39.24 (0.986) | DACG-IR | arXiv:2605.01236 five-task table (runner-up: BioIR-L 38.75; EvoIR 38.68) |
| Deblur GoPro | 30.05 (0.899) | MoCE-IR | arXiv:2605.01236 and arXiv:2512.05104 five-task tables (runner-up: BioIR-L 29.61; DACG-IR 29.58) |
| Low-light LOL | 23.82 (0.843) | DFPIR | arXiv:2605.01236 and arXiv:2512.05104 five-task tables (runner-up: EvoIR 23.59; DACG-IR 23.35) |
| Average of 5-task | 31.07 (0.922) | DACG-IR | arXiv:2605.01236 five-task table (runner-up: BioIR-L 30.99; EvoIR 30.83; DSwinIR 30.20) |

Note: per-task bests come from different papers — no single model holds every best number in either
setting (label: inference from the three tables above).

### Newer / wider benchmarks mentioned by these papers (not the 3/5-task standard)

| benchmark | what it adds | source |
|---|---|---|
| Mixed dataset, 7 degradation types | DPMambaIR reports 27.69 dB / 0.893 average | arXiv:2504.17732 abstract |
| CDD11 composite (L/H/R/S combinations) | UniLDiff compares on 11 degradation types | arXiv:2507.23685 (table captions read in HTML) |
| FoundIR real-world subset (blur, low-light, haze, rain, snow) | LoViF 2026 challenge: 124 registered, 9 valid submissions | arXiv:2604.19445 abstract |
| Unified RSIR benchmark (RGB, multispectral, SAR, thermal) | 5 tasks incl. cloud/shadow removal and SAR despeckling | arXiv:2604.02742 abstract |
| UniRes complex-degradation sets | arbitrary mixtures of multiple known degradations | arXiv:2506.05599 abstract |

## Section 3 — What the papers themselves say is still unsolved

- In-the-wild generalization is explicitly open: UniRes states that despite simulated degradations and
  generative priors, "generalization to in-the-wild data remains an unresolved problem"
  (UniRes, arXiv:2506.05599, abstract).
- Scaling to many degradations breaks down: UnSCAR says existing all-in-one networks "do not scale to
  multiple degradations" — as the number grows "training becomes unstable, models grow excessively large,
  and performance drops across both seen and unseen domains", which it attributes to cross-degradation
  interference leading to "catastrophic task forgetting" (UnSCAR, arXiv:2603.07406, abstract).
- The training-data bottleneck: FoundIR argues existing all-in-one methods "suffer from a generalization
  bottleneck in real-world scenarios, as they are mostly trained on small-scale synthetic datasets with
  limited degradations" (FoundIR, arXiv:2412.01427, abstract).
- Real-world all-in-one "remains far from solved", with "substantial room for improvement, particularly
  in balancing restoration quality with computational efficiency, and in enhancing generalization across
  complex, real-world scenarios" (LoViF 2026 Challenge report, arXiv:2604.19445, results discussion
  read in the fetched HTML).
- Task interference from shared parameters persists: AMIR describes tasks whose "gradient update
  directions... may conflict" under shared parameters (AMIR, arXiv:2405.19769, abstract), and DFPIR
  repeats that divergent gradient directions cause "task interference" for universal models
  (DFPIR, arXiv:2505.12630, abstract).
- Cross-domain transfer does not come for free: TGPNet states natural-image "all-in-one" models "are not
  directly transferable to the remote sensing context due to the pronounced domain gap", and lists
  "insufficient modeling of degradation processes tailored to sensor-specific noise", inadequate spectral
  guidance, and "notable domain discrepancies between natural RGB images and RS data" as remaining
  limitations of unified frameworks (TGPNet, arXiv:2604.02742, introduction/related work read in the
  fetched HTML).
- Medical heterogeneity: DiffCode says all-in-one MedIR "presents significant challenges due to the
  heterogeneity across different tasks", each task having "distinct degradations, leading to diverse
  information losses" that existing methods struggle to handle (DiffCode, arXiv:2507.19874, abstract).
- Two causal defects "still exacerbate the effectiveness and generalization of AiOIR models: 1) the
  spurious correlation between non-degradation semantic features and degradation patterns; 2) the biased
  estimation of degradation patterns" (CWP-Net, arXiv:2603.03839, abstract).

## Gaps and what was not checked

- Coverage: 21 rows (19 arXiv papers, 1 NeurIPS paper without a located arXiv ID, 1 challenge report).
  Cross-domain rows are remote sensing (PhyDAE, TGPNet, LLaRS) and medical (AMIR, DiffCode); no
  microscopy/electron-microscopy all-in-one paper was included — MAGNET (bioRxiv) was found in search
  but its page returned HTTP 403 on fetch, so it was left out per the verification rule.
- MAGNET, abstract only (read 2026-12-07 via api.biorxiv.org; the full text is still blocked by a bot check):
  Ma, Zhou, Zhu, Yi, Zhou, Liu, Fei (Huazhong Univ. of Science and Technology), bioRxiv 10.64898/2025.12.23.696141, posted 2025-12-25.
  - Covers 5 light-microscopy modalities (structured illumination, confocal, light-sheet, wide-field, two-photon) and 8 tasks, 2D and 3D.
  - Conditioning is a "task-aware, prompt-guided feature enhancement module"; the form of the prompt is not stated in the abstract.
  - The abstract mentions no electron microscopy, natural photos, noise model, data-consistency term or uncertainty output. Params, data size and code release are not stated there either.
  - Its absence from the abstract does not prove absence from the paper; the full text is unread.
- "unverified" cells: params and/or headline PSNR are marked unverified wherever the arXiv abstract page
  did not contain them and no table was fetched (UniRes, UniLDiff, RestoreVAR, UnSCAR, OneRestore,
  CWP-Net, FoundIR, DiffCode, AMIR results, etc.).
- Section 2 numbers come from only three full-text sources (DSwinIR, DACG-IR, EvoIR tables). For methods
  common to them the values coincide, but cross-paper protocol differences exist (UniLDiff reports
  clearly different numbers for the same methods) — best-of values are therefore "best as reported by
  one paper", not independently re-run comparisons.
- Not checked: code repositories actually downloaded/licences of GitHub repos (licence cells reflect the
  arXiv page licence only), FLOPs/inference-time claims (except AnyIR/RestoreVAR abstract claims),
  perceptual metrics beyond what tables were read, dataset licences, training details, and peer review
  status beyond venue comments on arXiv pages.
- Not checked: newer 2026 works found only in search snippets were excluded unless their arXiv page was
  fetched (e.g., MARR arXiv:2609.06645, UniH3 arXiv:2609.11156, MicroDiffuse3D arXiv:2605.08566,
  FoundIR-v2 arXiv:2512.09282, AllRestorer arXiv:2411.10708, RAM, UIR-LoRA, ClusIR, Cat-AIR).
- "SOTA"/"first"/"state-of-the-art" wording appears only where the source paper uses it; it was not
  independently re-verified.
- No git commits; only research/literature/LIT_08_universal_restoration_2026.md was written.

## Report (5 lines)

1. File written: research/literature/LIT_08_universal_restoration_2026.md (incrementally, sections 1-3 + gaps + report).
2. Section 1 contains 21 paper rows; all were opened via fetched arXiv abstract/HTML pages except BioIR (NeurIPS page fetched).
3. Section 2 gives per-task best PSNR for the 3-task and 5-task settings, read from DSwinIR, DACG-IR and EvoIR full-text tables.
4. Section 3 lists 8 unsolved-problem bullets, each quoted/paraphrased from a fetched abstract or HTML section with its citation.
5. Rows with at least one "unverified" cell: see final count reported to the orchestrator; remaining rows are fully read-from-page.
