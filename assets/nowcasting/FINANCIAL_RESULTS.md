# Financial-market nowcasting: reference results

### Overall and checkpoint-specific performance

All 51 test quarters contribute to both checkpoints, making 102 predictions but only 51 quarter clusters. The principal criterion is absolute error on the variance scale (squared percentage points). The separate volatility error is in percentage points.

| Model | Variance MAE | Variance RMSE | Volatility MAE |
|:--|--:|--:|--:|
| CRRN | 115.55 | 225.09 | 2.893 |
| Linear ablation | 116.43 | 225.96 | 2.898 |
| Prefix extrapolation | 123.29 | 306.35 | 2.702 |
| Prior-quarter extrapolation | 162.91 | 328.76 | 3.586 |
| Trailing three-month anchor | 116.23 | 222.62 | 2.803 |

The recurrent estimator lowers aggregate variance MAE by 29.1% relative to the prior-quarter comparator, 6.3% relative to the prefix extrapolation, 0.75% relative to the linear ablation and 0.58% relative to the trailing anchor. The trailing anchor has lower RMSE; the prefix comparator has lower derived volatility MAE. This is not uniformly dominant performance.

| Model | Month-one variance MAE | Month-two variance MAE |
|:--|--:|--:|
| CRRN | 141.54 | 89.57 |
| Linear ablation | 143.29 | 89.56 |
| Prefix extrapolation | 162.30 | 84.28 |
| Prior-quarter extrapolation | 218.87 | 106.94 |
| Trailing three-month anchor | 152.81 | 79.65 |

The recurrent model's month-two MAE is 36.7% smaller than its month-one MAE. This agrees qualitatively with the growing-information interpretation, but is not a proof of Theorem 1: it is a finite-sample absolute-error comparison. At month two the trailing anchor outperforms CRRN; the recurrent component is most promising at the first checkpoint.

### Paired uncertainty and residual diagnostics

Define per-quarter loss differential $D_q=\tfrac12\sum_{k=1}^2(|Y_q-\widehat Y_{qk}|-|Y_q-\widehat Y_{qk}^{\mathrm{base}}|)$. Resample 4,000 circular contiguous quarter blocks of length four, truncating to 51 quarters; the 2.5% and 97.5% quantiles estimate descriptive uncertainty. Negative values favor the recurrent model.

| Baseline | MAE difference | 95% block interval |
|:--|--:|:--|
| Linear ablation | -0.88 | [-4.16, 2.70] |
| Prefix extrapolation | -7.74 | [-47.80, 20.24] |
| Prior quarter | -47.35 | [-102.51, -4.86] |
| Trailing anchor | -0.68 | [-15.56, 14.93] |

Only the interval versus the weaker prior-quarter benchmark excludes zero. The intervals are exploratory, not multiplicity-adjusted confidence statements, and volatile regimes challenge the stable-process assumption. Paired losses within the same quarter are preserved.

Use separate residual series for the two stages to avoid treating repeated target observations as independent. For stage $k$, compute lag autocorrelation $\widehat r_j$ and the portmanteau statistic

$$Q=n(n+2)\sum_{j=1}^{4}\frac{\widehat r_j^2}{n-j}.$$

Month-one mean residual (actual minus forecast) is 4.99 squared percentage points, lag-one correlation 0.0045, Ljung–Box $Q_4=2.99$ (chi-square reference $p=0.559$); month two has mean residual -2.26, lag-one correlation -0.643, $Q_4=29.86$ ($p=5.22\times10^{-6}$) [7]. In particular month-two residual dependence is substantial evidence against a white-noise interpretation. These p-values are reference diagnostics rather than exact inferential tests with an evolving fitted model.

### Numerical verification and assumptions

All 102 test predictions satisfy the nonnegative remainder constraint; the minimum estimated remaining contribution is 32.50. The greatest computed $\|A\|_2$ is 0.7000 and the largest normalized linear-system residual is $7.88\times10^{-16}$. Separate tests validate norm contractivity under differing states, the normal equations, clipping loss monotonicity and future-feature perturbation invariance, including changes to the unseen months of the same quarter. Input data are required to have unique dates, positive finite closes, and three months per retained quarter. Test predictions had VIX available at all 102 cutoffs. Missing pre-2004 VIX is deliberately flagged; the raw index archive is not a verified exchange tick record and omitted historical trading days cannot be ruled out.

The program produces validation scores, quarter- and stage-level predictions, metrics, sensitivity tables, original evaluation graphics and testable code. Raw source files are retrieved at immutable Git revisions with verified SHA-256 fingerprints, not bundled publicly. No claim is made that market returns are stationary, Gaussian, independent or that the true conditional mean is representable by a fixed eight-unit state.


### Hyperparameters, input ablation and regime dependence

The main configuration uses norm 0.7, seed 1729 and penalty 100. Its validation MAE (80.95) was lower than 81.98, 82.51 and 84.79 at penalties 0.1, 1 and 10. Hold the selected architecture fixed and report the following *post-hoc* sensitivity results; these are not used to choose a replacement model on test data.

| Scenario | Test variance MAE | Volatility MAE |
|:--|--:|--:|
| Main configuration | 115.55 | 2.893 |
| Recurrence norm 0 | 117.34 | 2.941 |
| Recurrence norm 0.3 | 116.57 | 2.922 |
| Recurrence norm 0.9 | 115.21 | 2.881 |
| Seed 23 | 117.74 | 2.966 |
| Seed 991 | 116.27 | 2.946 |
| VIX masked in all periods | 108.81 | 2.736 |
| Penalty 0.1 | 137.13 | 3.625 |
| Penalty 1 | 132.50 | 3.490 |
| Penalty 10 | 124.56 | 3.200 |

Weak regularization worsens historical generalization. Reservoir norm and seed affect results modestly. Full VIX ablation unexpectedly improves variance MAE, suggesting that missingness/regime-dependent VIX integration or short training exposure warrants further study. This is an important negative finding, not justification for choosing the masked model on these same held-out quarters. The candidate should be frozen and evaluated on an independent, more recent dataset if adopted.

The 2007–2009 stress-period variance MAE was 233.04 for CRRN, 231.20 for its linear ablation and 225.01 for the trailing anchor. From 2010–2019Q3 it was 79.40, 81.12 and 82.76, respectively; the prefix comparator then achieved 70.39. This retrospective stratification illustrates regime sensitivity and cannot establish time-invariant superiority.

Block lengths 2, 4 and 8 leave the intervals versus linear ablation and trailing anchor overlapping zero. Versus the prior-quarter model the intervals are approximately [-98.40, -10.55], [-102.51, -4.86] and [-106.96, -1.99], respectively. Longer blocks do not resolve all finite-sample uncertainty. No predictive interval coverage claim is made, and no transaction, return or investment strategy is evaluated.


[Research chapter](https://dela-ek.github.io/research-book/nowcasting.html)
