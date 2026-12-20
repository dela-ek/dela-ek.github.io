# Chapter 15. Participant-Held-Out Wearable Freezing-of-Gait Detection and Short-Horizon Onset Forecasting

## Abstract

Using ten Daphnet participants, this study contrasts detection of ongoing annotated freezing with a separate two-second onset forecast on eligible non-freezing histories. Nested leave-one-participant-out evaluation yields detection AP 0.454 versus an ankle-index baseline 0.240; forecast AP is 0.076 with precision 14.1% and recall 17.3%. A temporal-feature ablation improves detection slightly but not forecast AP. The limited benchmark is not a clinical alarm or diagnosis.

## Research questions

Can past-only spectral and variability features detect ongoing annotated freezing in unseen participants? Can the same model formulation forecast an onset within the next two seconds, and do temporal spectral-change features improve either task?

## Data and study scope

Use Daphnet Freezing of Gait [1], 1,917,887 source samples from 10 participants, accelerometer signals at 64 Hz. Distinguish task-specific eligible windows. Invalid labels and discontinuous clocks are excluded; the future horizon is considered only for target/eligibility, never features or training fold selection using outer subjects. The original wearable-assistance study [3] describes the acquisition context. This chapter independently analyzes the public recordings; it does not reproduce the original device’s intervention or claim its clinical benefit.

## Modeling and identification assumptions

- Valid annotation, sampling frequency, clock and participant identifiers; separate recordings are not crossed by windows.
- Features use strictly preceding samples and thresholds rely exclusively on training people. Overlapping windows within a participant are dependent.
- Equal participant fitting weights are a design choice. Logistic conditional probability is a working classification score, not a clinically calibrated diagnostic.
- The ten-person laboratory sample is not an independent validation cohort for broader patient populations.

## Mathematical formulation and model development

### Two distinct targets and causal windows

Daphnet records nine accelerometer channels (three body locations × three axes) at 64 Hz. For sample-index anchor $t$, a four-second feature window contains samples $t-256,\ldots,t-1$ and advances by 64 samples. Windows containing invalid annotations or sample gaps above 25 ms are excluded. Define label $L_s\in\{1,2\}$ for non-freezing/freezing during valid observations.

The detection label is a strict majority of freeze labels over the most recent half second:

$$y_t^{det}=\mathbf1\left\{\frac1{32}\sum_{s=t-32}^{t-1}L_s>1.5\right\}.$$

For prediction, require all 256 historical annotations to be non-freezing and the next 128 samples to be valid and contiguous. The separate future onset target is

$$y_t^{pred}=\mathbf1\{\exists s\in[t,t+127]:L_s=2\}.$$

Future annotations determine the prediction target and eligibility only; no future acceleration or annotation enters predictor features. Evaluation is conditional on eligible windows, not an always-on clinical alarm.

### Spectral feature construction

For a window of length $N$, center each channel $a_{s,j}$, apply a Hann taper $h_s$ and compute the unnormalized squared DFT magnitude

$$P_j(f_k)=\left|\sum_{s=0}^{N-1}h_s(a_{s,j}-\bar a_j)
\exp(-2\pi\mathrm i ks/N)\right|^2,\quad f_k=64k/N.$$

The log freeze-to-locomotion energy ratio is

$$q_j=\log\frac{1+\sum_{3\le f_k\le8}P_j(f_k)}
{1+\sum_{0.5\le f_k<3}P_j(f_k)}.$$

Compute $q_j$ on the full window and define temporal-change feature $\Delta q_j=q_{j,second\ half}-q_{j,first\ half}$. Also compute log(1 + standard deviation) of each channel and its first differences. The full model uses 36 features: nine spectral levels, nine changes, nine variability features and nine first-difference variability features. The single ankle vertical ratio baseline uses one feature; excluding change gives 27 features. Changes are spectral contrasts, not a formal change-point detector.

### Participant-weighted classifier

Within each training fold only, standardize features to obtain $z_i$. Score freezing with $p_i=\sigma(b+\beta^Tz_i)$. For participant $g$ with $n_g$ training windows, assign each window weight $w_i=1/(G n_g)$, where $G$ is the number of training participants. The fitted minimization is

$$\min_{b,\beta}\sum_iw_i[\log(1+\exp(\eta_i))-y_i\eta_i]
+\frac{0.01}{2}\|\beta\|_2^2,\quad \eta_i=b+\beta^Tz_i.$$

The participant weight sums to $1/G$ per person, preventing long recordings from dominating the fitting objective. Optimize with L-BFGS-B and analytic gradient; the intercept is not penalized.

### Nested validation, threshold and uncertainty

For each outer held-out participant, fit inner leave-one-participant-out models on the other nine people to generate inner out-of-fold scores. Select the F1-maximizing threshold across 201 score quantiles (ties favor higher threshold). Refit on all outer-training people and apply the frozen threshold to the untouched outer person. Repeat for all ten participants, using identical design for the baseline, static and full models. Pooled AP sums precision weighted by recall increments at distinct thresholds; F1 is $2TP/(2TP+FP+FN)$. Bootstrap 999 draws of complete participants with their fixed outer predictions for a descriptive AP reference, not independent window resampling or model-refitting population coverage.

Detection AP is 0.454 (single-channel 0.240); forecast AP is 0.076 (prevalence 0.023; precision 14.1%, recall 17.3%). Static-model AP of 0.449/0.076 reveals that adding temporal change gives small detection improvement and no meaningful onset AP improvement. The result is evidence against claiming a reliable preventive alarm; ten participants and overlapping samples constrain generalization.

## Theoretical justification and convergence

The weighted Bernoulli loss has slope/intercept gradient $Z^T[w_i(p_i-y_i)]$ plus the slope penalty gradient. Its Hessian is $Z^T\operatorname{diag}(w_i p_i(1-p_i))Z$ plus nonnegative regularization curvature; it is convex. Positive slope penalty and presence of both classes support a finite optimum in the intercept and unique slopes under ordinary regularity. The implementation uses an analytic gradient and raises an error if L-BFGS-B does not return success. Local completed fits therefore passed that solver-success gate; numerical gradient norms, iteration histories and global population-optimal classification are not reported. Independent participant outer folds address overlap leakage, not population consistency with ten groups.

## Results and diagnostic tests

Detection: 17,720 eligible windows, positive fraction 9.8%; onset prediction: 15,044 windows, 2.3% positive. Both use all ten participants with sufficient positive-subject support. Participant-cluster bootstrap reference for full detection AP 0.365–0.558 and forecast AP 0.037–0.138; it resamples fixed out-of-fold predictions, not independent windows or refitted models. Thresholds maximize inner pooled F1 only. Negative subjects have undefined AP, so positive-subject macro AP is reported separately. No independent clinical validation or calibration study exists.

![Observed study results and evaluation evidence. Original aggregate figure from the portfolio analysis.](/assets/wearable-gait-analysis/precision_recall.png)

## Sensitivity analysis

Compare same evaluation and regularization across ankle-only, multisensor static and multisensor with temporal change: detection AP 0.240, 0.449, 0.454; onset AP 0.014, 0.076, 0.076. This is an executed ablation, not formal hypothesis test. The onset task is weak even with richer features, and detection must not be interpreted as prevention. No alternative window length or alarm refractory period has been optimized. Local outputs reproduced; hosted official-source cross-check remains unconfirmed.

## Discussion and conclusion

The detection benchmark is substantially stronger than the onset forecast; the negative forecasting and change-feature results are important scientific findings. More independent participants, event-level evaluation and prospective clinical validation would be required before any diagnostic or alarm claim.

## References

1. Roggen, D., Plotnik, M., & Hausdorff, J. (2010). Daphnet Freezing of Gait [Dataset]. UCI Machine Learning Repository. [Source](https://doi.org/10.24432/C56K78)
2. Scikit-learn. Logistic regression and linear models [technical reference for the loss family; the study implements its own optimizer]. [Source](https://scikit-learn.org/stable/modules/linear_model.html)
3. Bächlin, M., Plotnik, M., Roggen, D., Maidan, I., Hausdorff, J. M., Giladi, N., & Tröster, G. (2010). Wearable assistant for Parkinson's disease patients with the freezing of gait symptom. IEEE Transactions on Information Technology in Biomedicine, 14(2), 436–446. [Source](https://doi.org/10.1109/TITB.2009.2036165)

**Numerical evidence:** [Portfolio case study](https://dela-ek.github.io/projects/wearable-gait-analysis.html) with public aggregate results, source-data links and scope. The implementation itself remains in the private source repository.
