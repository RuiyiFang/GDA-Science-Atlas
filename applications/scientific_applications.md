# Scientific Applications of Graph Domain Adaptation

This document separates **direct GDA evidence**, **adjacent graph-based domain adaptation**, and **research opportunities**.

## Evidence legend

- **Direct:** the study explicitly formulates a scientific task as graph domain adaptation.
- **Adjacent:** graph-based domain adaptation is central, but the work sits outside standard GDA benchmark literature.
- **Opportunity:** a high-value research direction rather than a demonstrated GDA result.

## 1. Neuroscience and neuroimaging

### Brain surface segmentation — Direct

**Scientific graph:** cortical surface mesh; vertices represent cortical locations and edges represent surface adjacency.

**Domains:** different subjects or differently aligned brain surfaces.

**Task:** transfer cortical segmentation from labeled source surfaces to target surfaces.

**Why GDA matters:** anatomical geometry and graph alignment vary across subjects, so a model trained on one surface distribution may not transfer reliably.

**Representative work:** *Graph Domain Adaptation for Alignment-Invariant Brain Surface Segmentation* (2020).

### Individual brain parcellation — Direct

**Scientific graph:** functional brain graph constructed from fMRI at group and individual levels.

**Domains:** cross-dataset, group-level, and individual-level brain graphs.

**Task:** adapt a reference atlas to an individual brain.

**Representative work:** *GDAIP: A Graph-Based Domain Adaptive Framework for Individual Brain Parcellation* (2025).

### Open problems

- Scanner, site, cohort, age, and disease shifts can occur simultaneously.
- Brain graphs are uncertain because preprocessing and parcellation choices change edges.
- Clinically useful methods need uncertainty and subgroup calibration, not only average overlap scores.

## 2. Computational pathology and precision medicine

### Whole-slide-image survival prediction — Direct

**Scientific graph:** a whole-slide image is represented as a graph of tissue patches and spatial or semantic relations.

**Domains:** hospitals, laboratories, scanners, staining protocols, and patient cohorts.

**Task:** transfer survival models across WSI domains.

**Representative work:** *Graph Domain Adaptation with Dual-branch Encoder and Two-level Alignment for Whole Slide Image-based Survival Prediction* (2024).

### Open problems

- Domain labels can be proxies for hospital-specific confounders.
- Label shift and censoring shift should be modeled jointly with graph shift.
- Validation should report calibration and performance across clinical subgroups.

## 3. Computational biology

### Cross-species protein-protein interaction prediction — Direct benchmark evidence

**Scientific graph:** proteins are nodes and interactions are edges.

**Domains:** different species.

**Task:** transfer link-prediction knowledge from a labeled species to another species.

**Representative evidence:** SpecReg evaluates cross-species protein-protein interaction transfer.

### Open problems

- Orthology does not guarantee identical interaction mechanisms.
- Assay coverage and false-negative rates differ across species.
- Conditional structure shift may be more realistic than global graph alignment.

## 4. Transportation and urban science

### Cross-city traffic forecasting — Adjacent

**Scientific graph:** road sensors or regions are nodes; roads, mobility flows, or learned dependencies are edges.

**Domains:** different cities, detector networks, time periods, and sensor deployments.

**Task:** transfer traffic forecasting knowledge to a city with limited historical data.

**Representative work:** *Domain Adversarial Spatial-Temporal Network: A Transferable Framework for Short-term Traffic Forecasting across Cities* (2022).

### GDA research opportunities

- Continual adaptation as road networks and travel behavior evolve.
- Multi-view GDA across road topology, transit, weather, and mobility relations.
- Source-free adaptation when raw mobility data cannot be shared.
- Open-set events for unseen disruptions, closures, and abnormal traffic states.

## 5. Molecular and drug discovery

### Current evidence — Opportunity with strong motivation

Molecules are naturally represented as graphs, but most recent molecular adaptation papers focus on pretrained-model adaptation, few-shot learning, invariance, or temporal/scaffold OOD generalization rather than the standard labeled-source/unlabeled-target GDA setting.

### Candidate domain definitions

- Source assay to target assay
- One laboratory or instrument to another
- Historical compounds to future compounds
- Common scaffolds to novel scaffolds
- Simulation to wet-lab measurements
- One species or cell line to another

### Candidate tasks

- Toxicity and bioactivity classification
- Solubility, binding affinity, and pharmacokinetic regression
- Drug-drug interaction prediction
- Molecular graph anomaly detection

### Key methodological needs

- Graph-level GDA under severe label imbalance
- Regression-aware alignment and calibrated prediction intervals
- Structure-preserving adaptation that respects chemical validity
- Open-set recognition for novel scaffolds and mechanisms
- Causal evaluation separating assay bias from true chemistry

## 6. Materials science

### Current evidence — Opportunity

**Scientific graphs:** crystal graphs, atomic graphs, reaction networks, and microstructure graphs.

**Potential domains:** density-functional-theory simulations, different computational fidelities, experimental measurements, laboratories, material families, pressure or temperature regimes.

**Promising GDA questions:**

- Simulation-to-experiment graph adaptation
- Cross-fidelity transfer
- Open-set adaptation to unseen composition families
- Multi-view adaptation combining structure, processing, and text-derived knowledge
- Uncertainty-aware adaptation for high-cost experiments

## 7. Climate, earth systems, and environmental science

### Current evidence — Opportunity

**Scientific graphs:** weather-station networks, ocean grids, river networks, climate teleconnection graphs, and ecological interaction networks.

**Potential domains:** geographic regions, seasons, climate regimes, sensor networks, and model-to-observation transfer.

**Promising GDA questions:**

- Spatial transfer under changing graph topology
- Continual adaptation under nonstationary climate
- Multi-scale and multi-view alignment
- Extreme-event open-set recognition
- Physics-constrained graph adaptation

## 8. Energy and power systems

### Current evidence — Opportunity

**Scientific graphs:** buses and transmission lines, distribution grids, renewable-energy networks, and building-energy graphs.

**Potential domains:** different grid topologies, operating regimes, renewable penetration levels, faults, and sensor configurations.

**Promising GDA questions:**

- Adaptation across grids without sharing sensitive operational data
- Robustness to missing sensors and topology changes
- Continual adaptation during grid reconfiguration
- Physics-consistent structural alignment

## Cross-domain benchmark recommendations

Every scientific GDA study should state:

1. What physically or procedurally causes the domain shift.
2. Whether the graph topology is observed, inferred, or partially missing.
3. Whether source and target label spaces match.
4. Whether target data arrive once or continuously.
5. Which scientific constraints must be preserved.
6. How uncertainty, calibration, and subgroup performance are evaluated.
