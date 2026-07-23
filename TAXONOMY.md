# Taxonomy of Graph Domain Adaptation

## 1. Adaptation supervision

- **Unsupervised GDA:** labeled source graph, unlabeled target graph.
- **Semi-supervised / few-shot GDA:** a small number of labeled target nodes or graphs are available.
- **Source-free GDA:** source data are inaccessible; only a source-trained model is available.
- **Test-time adaptation:** adaptation occurs online or only during target inference.

## 2. Domain availability

- **Single-source to single-target**
- **Multi-source GDA**
- **Multi-source-free GDA**
- **Continual or evolving GDA**
- **Multi-target GDA**

## 3. Label-space relation

- **Closed-set:** source and target label spaces match.
- **Partial:** target label space is a subset of the source label space.
- **Open-set:** target contains unknown classes.
- **Universal:** source and target label spaces overlap only partially.

## 4. Graph prediction level

- **Node level:** citation topics, user categories, brain-region labels.
- **Edge level:** protein interactions, cross-network links.
- **Graph level:** molecular properties, patient outcomes, anomaly detection.
- **Spatiotemporal level:** traffic, climate, power and sensor networks.

## 5. Shift mechanism

### Attribute shift

Changes in node or edge features, caused by measurement platforms, sensors, populations, laboratories, feature corruption, or temporal drift.

### Structural shift

Changes in graph connectivity, density, motifs, degree distributions, communities, graph size, or relation types.

### Conditional structural shift

Changes in connectivity conditioned on labels or semantic states, including class-dependent edge formation.

### Homophily shift

Changes in how strongly adjacent nodes share labels or semantics. This can invalidate methods that assume similar smoothing behavior across domains.

### Label and prior shift

Changes in class proportions, rare-class frequency, or target label space.

### Temporal and evolving shift

A sequence of target domains arrives over time, potentially producing catastrophic forgetting.

### Observation and acquisition shift

Scientific graphs may differ because of different scanners, hospitals, assay protocols, species, geographic regions, or simulation and experimental pipelines.

## 6. Method families

- Representation-level adversarial alignment
- Optimal-transport and discrepancy minimization
- Conditional and class-aware alignment
- Spectral regularization and spectral filter alignment
- Graph reconstruction and topology adjustment
- Attribute-topology disentanglement
- Pseudo-label and self-training methods
- Data selection and reweighting
- Prompting, adapters, and graph-foundation-model adaptation
- Continual learning and memory-based adaptation
- Uncertainty-aware and open-set recognition

## 7. Evaluation dimensions

A scientifically meaningful GDA benchmark should report:

- Target predictive performance and calibration
- Performance by class, degree, homophily, graph size, or scientific subgroup
- Shift severity and the mechanism that creates it
- Sensitivity to pseudo-label noise
- Robustness to missing edges and corrupted features
- Source-free privacy and storage assumptions
- Computational and memory cost
- Reproducibility across seeds and domain pairs
