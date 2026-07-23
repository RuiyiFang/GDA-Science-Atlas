# Research and Maintenance Roadmap

## Monthly update cycle

1. Search official OpenReview, PMLR, AAAI, ACM, IEEE, and arXiv records.
2. Verify venue status from an official page.
3. Add new papers to `papers/core_gda.csv`.
4. Update scientific applications only when a paper contains a real domain, dataset, or deployment study.
5. Run `python scripts/validate_catalog.py`.
6. Open an issue summarizing additions, corrections, and status changes.

## Near-term research priorities

### P0 — Build a reliable 2025–2026 benchmark matrix

Record task level, source/target domains, shift mechanisms, label-space assumptions, code availability, and scientific domain for every accepted paper.

### P1 — Separate synthetic from naturally occurring shifts

Random edge deletion and generic feature perturbation are useful diagnostics but do not represent laboratory, species, cohort, time, geography, or sensor shifts. Add a tag for the causal origin of each domain shift.

### P2 — Scientific application benchmark design

Create benchmark proposals for:

- Cross-assay and cross-laboratory molecular property prediction
- Cross-hospital computational pathology
- Cross-dataset functional brain graphs
- Simulation-to-experiment materials graphs
- Cross-region climate and earth-system graphs

### P3 — Trustworthiness

Track calibration, uncertainty, OOD detection, open-set recognition, and subgroup robustness. Scientific GDA should not be evaluated only by average accuracy.

### P4 — Reproducibility

Add standardized dataset loaders and evaluation scripts only after paper metadata and licensing are verified.
