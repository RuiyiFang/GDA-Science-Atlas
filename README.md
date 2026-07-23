# GDA Science Atlas

A research-oriented repository for tracking **Graph Domain Adaptation (GDA)**, organizing recent methods, and mapping them to scientific applications.

> Last curated: 2026-07-23

## Scope

This repository focuses on learning under distribution shift when graph data in a labeled source domain differ from graph data in an unlabeled or sparsely labeled target domain. It covers node-, edge-, and graph-level adaptation, including unsupervised, few-shot, source-free, open-set, continual, multi-source, and multi-view settings.

The repository deliberately separates:

1. **Verified GDA papers** — papers whose primary problem is graph domain adaptation.
2. **Direct scientific applications** — studies that explicitly formulate a scientific task as graph domain adaptation.
3. **Application opportunities** — scientifically important settings where GDA is promising but evidence is still limited.

## Start here

- [Latest and representative papers](papers/README.md)
- [Machine-readable paper catalog](papers/core_gda.csv)
- [Scientific applications](applications/scientific_applications.md)
- [Research taxonomy](TAXONOMY.md)
- [Open research gaps](data/research_gaps.csv)
- [Reading and update roadmap](ROADMAP.md)

## Current research landscape

| Theme | Representative recent works | Main question |
|---|---|---|
| Attribute and topology shift | Attribute-Driven GDA, DGSDA | How should feature and structural discrepancies be separated and aligned? |
| Homophily and heterophily shift | HEGDA, Homophily-Agnostic Reconstruction | How can adaptation remain reliable when source and target graph mixing patterns differ? |
| Dynamic and multi-domain shift | GCAL | How can a model adapt repeatedly without forgetting previous domains? |
| Multi-view and multi-relational graphs | SAGA | Which relation view and neighborhood order dominate the shift during training? |
| Data-centric GDA | GRADATE | Can source samples be selected before model training to reduce adaptation cost? |
| Open-set and source-free GDA | GraphRTA, SFGAR | How can adaptation work with unknown target classes or unavailable source data? |
| Evolution-aware alignment | Structure-Semantic Evolution Trajectories | How should alignment account for coupled structural and semantic evolution? |
| Flexible distribution alignment | Neural Characteristic Function GDA | How can complex, non-Gaussian graph distributions be aligned adaptively? |

## Scientific application map

The strongest direct evidence currently appears in:

- **Neuroscience and neuroimaging** — cross-subject or cross-dataset brain surface segmentation and individual brain parcellation.
- **Computational pathology** — cross-hospital whole-slide-image graph adaptation for survival prediction.
- **Computational biology** — cross-species protein-protein interaction transfer.
- **Transportation** — cross-city spatial-temporal graph transfer for traffic forecasting, closely related to GDA.

High-priority opportunities include molecular property prediction across assays and laboratories, materials property prediction across simulation and experiment, climate and earth-system transfer across regions, and power-grid transfer across operating conditions.

See [scientific_applications.md](applications/scientific_applications.md) for evidence levels, graph construction, domain definitions, and open problems.

## Repository structure

```text
GDA-Science-Atlas/
├── README.md
├── README_zh.md
├── TAXONOMY.md
├── ROADMAP.md
├── CONTRIBUTING.md
├── CITATION.cff
├── papers/
│   ├── README.md
│   ├── core_gda.csv
│   └── reading_queue.md
├── applications/
│   └── scientific_applications.md
├── data/
│   └── research_gaps.csv
├── scripts/
│   └── validate_catalog.py
└── .github/
    ├── ISSUE_TEMPLATE/
    └── workflows/
```

## Add a paper

Add one row to `papers/core_gda.csv`, then run:

```bash
python scripts/validate_catalog.py
```

A paper should be marked `accepted` only when its venue status is verifiable from an official proceedings or conference page. Preprints and submitted papers must be labeled explicitly.

## Design principles

- **Freshness:** record a `last_verified` date for every entry.
- **Status accuracy:** distinguish accepted papers, preprints, and withdrawn/submitted work.
- **Application honesty:** distinguish demonstrated applications from plausible opportunities.
- **Reproducibility:** record code availability, task level, setting, datasets, and shift type.
- **Scientific relevance:** prioritize domain shifts caused by laboratories, cohorts, species, geography, time, sensors, and simulation-to-real gaps.

## Related resources

- *Graph Domain Adaptation: Challenges, Progress and Prospects* and its associated awesome-paper list provide a broad historical bibliography.
- This repository emphasizes **recent verified developments and scientific application mapping** rather than duplicating a general bibliography.

## License

MIT. Paper titles and metadata remain the property of their respective authors and publishers.
