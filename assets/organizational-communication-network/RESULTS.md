# Organizational Communication Network Analysis: Departmental Mixing and Community Structure

**Question:** How strongly are internal email connections organized by department, and how closely can a label-blind structural partition recover those departments?

Data: SNAP Email-Eu-core, 1,005 anonymized people, 25,571 directed links and 42 known departments. Each directed link means at least one email was sent, not a count or timestamp. Source: https://snap.stanford.edu/data/email-Eu-core.html. Source references: Yin et al. (KDD 2017); Leskovec, Kleinberg & Faloutsos (TKDD 2007).

## Results
| Measure | Value |
|---|---:|
| Source self-edges removed | 642 |
| Directed interpersonal edges | 24,929 |
| Reciprocal directed edges | 71.1% |
| Largest weak component | 986 nodes |
| Edges inside same department | 34.7% |
| Degree-conditioned expected share | 4.8% |
| Directed department modularity | 0.299 |
| Label-blind spectral partition ARI | 0.415 |
| Label-blind spectral partition NMI | 0.699 |
| Binary-projection sensitivity ARI | 0.417 |

The degree-conditioned expected share preserves department in/out edge proportions. Directed mixing is descriptive. The permutation reference shuffles labels over the fixed graph while preserving department sizes; its null does not preserve department degree profiles. The 999 shuffles are methodological reference draws, not observed data. Empirical upper-tail reference proportion: 0.001; not a causal or population-generalizable significance claim.

The spectral model uses a symmetric weighted projection, normalized adjacency eigenvectors, row normalization, 42 clusters (department count pre-specified) and 12 k-means restarts selected only on embedding loss. Department labels are used exclusively for evaluation of the spectral model. The fit uses the largest weak component, excluding 19 nodes; ARI adjusts for chance, NMI measures agreement. ARI across the predeclared restarts: 0.394 to 0.436. Weighted versus binary projection assesses a modeling choice. This is a structural benchmark on one static institution, not out-of-sample prediction.

## Limitations and ethics
No timestamps, content, message counts, external correspondents or causal inference. A department is not necessarily a social community. Structural ties do not establish personal relationships or performance. Report only aggregated statistics; no deanonymization, staff ranking or monitoring recommendations. Exact input canonical hashes are recorded in manifest.json. The local run used the published public mirror (https://github.com/jinhangjiang/Datasets/tree/0ec56998cbf4359ee85231321ad58348eaf17774/Network%20Data/emailEUcore); source counts and largest component sizes agree with SNAP. The CI workflow is configured to download the official SNAP files and compare canonical hashes. Hosted CI must pass before claiming official-source CI reproduction.
