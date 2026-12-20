# Wearable gait analysis: freezing detection and short-horizon onset forecasting

Daphnet data: Roggen, Plotnik & Hausdorff (2010), UCI, https://doi.org/10.24432/C56K78 (CC BY 4.0).
Research benchmark; not a clinical alarm or diagnostic tool. Detection and forecasting are distinct.

| Task | Eligible windows | Positive rate | Ank. index AP | Full model AP | Precision | Recall |
|---|---:|---:|---:|---:|---:|---:|
| detect | 17,720 | 0.098 | 0.240 | 0.454 | 0.448 | 0.619 |
| forecast | 15,044 | 0.023 | 0.014 | 0.076 | 0.141 | 0.173 |

## Temporal-change ablation
| Task | Multi-sensor without changes AP | Full model AP | Positive-subject macro AP | Participant-bootstrap AP reference |
|---|---:|---:|---:|---:|
| detect | 0.449 | 0.454 | 0.568 | 0.365–0.558 |
| forecast | 0.076 | 0.076 | 0.135 | 0.037–0.138 |

## Interpretation
The detection analysis addresses recognition of ongoing annotated episodes, not predicting future clinical outcomes. The short-horizon forecast is a separate, difficult benchmark; report prevalence, AP, precision and recall together rather than implying reliable preventive alerts.
The ablation compares the same model, evaluation and regularization with and without temporal-change features. It is a descriptive diagnostic, not a significance test or causal attribution. The frozen benchmark model is not tuned on the outer test subjects.

## Methods and limitations
All preprocessing and operating thresholds were fit within each outer training-participant set.
A four-second past-only feature window is advanced every second. Detection uses the final half-second annotation; forecast uses the next two seconds after an entirely non-freezing history.
The classifier uses spectral freeze/locomotion ratios, differences between consecutive two-second halves (candidate change scores), variability and first-difference variability. The baseline uses ankle vertical freeze index alone.
Overlapping windows are correlated. Pooled AP is descriptive, not an estimate of event-level sensitivity; inspect per-person metrics and participant heterogeneity in metrics.json. Negative participants have undefined AP. The 95% participant-cluster bootstrap reference interval resamples participants with their fixed outer predictions; it does not include uncertainty from refitting models and is not a guaranteed population confidence interval. No independent hospital or home cohort; only ten lab participants. No efficacy or general clinical-use claim.
No raw patient rows or individual forecasts are included in this report. Source file hashes support verification. Local source files were obtained from https://github.com/AmirAli-jb/Hidden-Markov-Anomaly-Detection/tree/61480982aff15d5159c8523eae81728730f34348/data/Daphnet_FOG/dataset_fog_release/dataset (public mirror of the UCI Daphnet release) and validated against the mirror Git blob hashes; the local ZIP is reassembled, not the original official ZIP. CI is configured to fetch UCI directly and compare canonical recording hashes.
