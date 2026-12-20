# Chapter 8. Chronological Model Monitoring: Feature Drift and Predictive Reliability

## Abstract

A frozen logistic sensor classifier is monitored across five successive acquisition batches with observed labels, Brier-score alerts, two-sample distribution checks, Holm correction and PSI. All future batches show marginal feature distribution differences; three breach a fixed Brier threshold. Drift diagnostics are not causal evidence of concept drift or calibrated operational alarms.

## Research questions

How does a frozen classifier perform under successive real sensor batches? Do distribution differences and outcome-based performance warnings coincide?

## Data and study scope

Use UCI Gas Sensor Array Drift [1]; retain original batches and preselect gas labels 1 and 2, with 128 features. Batches 1–3 train; 4 selects regularization; 5 defines a fixed reference; 6–10 provide chronological monitoring with observed outcomes. The original dataset study [4] examined gas-sensor drift compensation using classifier ensembles. This project monitors a frozen classifier rather than implementing the original compensation method.

## Modeling and identification assumptions

- Correct batch chronology and outcome coding. All future data are withheld from fitting and alert calibration.
- Two-sample KS p-values use independent-sample reference distributions; repeated or correlated laboratory readings can violate them. Holm controls familywise error within a family under valid marginal tests [2]; no across-time adjustment is made.
- Brier score evaluates probability error; class discrimination and calibration are not interchangeable; an engineering warning boundary is not a probabilistic false-alarm guarantee.

## Mathematical formulation and model development

### Supervised classifier and frozen reference

Select two gas labels before modeling; label 2 is positive. The 128 sensor features are standardized using fitting data, and a binary logistic model predicts

$$p_\theta(x)=\sigma(\beta_0+\beta^Tz),\quad
\sigma(u)=\frac1{1+\exp(-u)}.$$

In the unweighted scikit-learn parameterization, the regularized minimizer of the Bernoulli loss may be written

$$\min_{\beta_0,\beta}\sum_i[\log(1+\exp(\eta_i))-y_i\eta_i]
+\frac{1}{2C}\|\beta\|_2^2,\quad \eta_i=\beta_0+\beta^Tz_i.$$

Batches 1–3 fit candidates $C\in\{0.01,0.1,1\}$; batch 4 selects minimum Brier score. The selected $C=0.01$ pipeline is refitted using batches 1–4 and frozen. Batch 5 is a separate fixed reference.

### Feature distribution monitoring

For each of the 128 raw features and each future batch $b=6,\ldots,10$, use empirical distribution functions $\widehat F_{5,j},\widehat F_{b,j}$. The two-sample Kolmogorov–Smirnov statistic is

$$D_{bj}=\sup_x|\widehat F_{5,j}(x)-\widehat F_{b,j}(x)|.$$

Feature p-values within a batch are sorted $p_{(1)}\le\cdots\le p_{(m)}$. Holm-adjusted values in sorted order are

$$\widetilde p_{(j)}=\min\left(1,\max_{k\le j}(m-k+1)p_{(k)}\right),\quad m=128.$$

A second diagnostic bins observations by distinct reference deciles with infinite end bins. If $a_k,b_k$ are the reference and current proportions after adding 0.5 to each bin count and renormalizing, the population stability index is

$$PSI=\sum_k(b_k-a_k)\log(b_k/a_k).$$

### Performance alerts and interpretation

With observed class labels in every future batch, the Brier score and operational warning are

$$B_b=\frac1{n_b}\sum_i(p_i-y_i)^2,\qquad
W_b=\mathbf1\{B_b>B_5+0.05\}.$$

Reference Brier is approximately 0.00253. Also report ROC AUC, log loss, positive prevalence, counts of Holm-significant features and maximum PSI. All five subsequent batches indicate feature distribution differences; three exceed the Brier warning rule. The mean future Brier is weighted by batch sample size (0.0541).

No fitting or threshold selection uses future data. The 0.05 additive boundary is a documented engineering scenario, not a threshold calibrated to a guaranteed false-alert rate. Holm adjustment is within each batch, not across repeated monitoring times; a change in the marginal feature distribution does not establish concept drift or a causal source of failure.

## Theoretical justification and convergence

Logistic negative log-likelihood has Hessian $Z^T\operatorname{diag}(p_i(1-p_i))Z$, positive semidefinite; the L2 penalty adds positive curvature in slope coordinates. This gives a convex regularized fitting problem with finite intercept optimum when both classes are represented. The actual solver is capped at 2,000 iterations and convergence traces were not saved. Holm's sequential testing control follows the Bonferroni bound on the smallest true-null p-value at the first true rejection, conditional on valid p-values [2]. The marginal tests do not establish which causal process changed.

## Results and diagnostic tests

Validation Brier scores for C=0.01/0.1/1 are 0.00574/0.03124/0.04605. Reference Brier 0.00253. For batches 6–10, Brier 0.0291, 0.0298, 0.1168, 0.0883, 0.0970; each has 128/128 features Holm-significant under the stated reference tests. ROC AUC is 1.0 for batches 6–9 and 0.914 in batch 10. The contrast illustrates that discrimination can stay high while Brier deteriorates. Raw repeated measurements may weaken p-value calibration.

![Observed study results and evaluation evidence. Original aggregate figure from the portfolio analysis.](/assets/model-monitoring/evaluation.png)

## Sensitivity analysis

Recorded scenario threshold B_ref+0.05 flags three batches. For comparison, post-hoc application of thresholds B_ref+0.02 and B_ref+0.10 to the same stored scores would flag five and one batches, respectively. These are descriptive threshold sensitivities, not selected optimal settings. No calibrated repeated-monitoring false-positive guarantee or retraining benefit was measured.

## Discussion and conclusion

The frozen-batch benchmark demonstrates useful complementary drift and performance diagnostics. It is not evidence of a deployed monitoring system or proven change in the conditional label mechanism.

## References

1. Vergara, A., et al. Gas Sensor Array Drift Dataset. UCI Machine Learning Repository. [Source](https://archive.ics.uci.edu/static/public/224/gas+sensor+array+drift+dataset.zip)
2. Holm, S. (1979). A simple sequentially rejective multiple test procedure. Scandinavian Journal of Statistics, 6, 65–70. [Source](https://www.ime.usp.br/~abe/lista/pdf4R8xPVzCnX.pdf)
3. Scikit-learn. Linear models [technical documentation]. [Source](https://scikit-learn.org/stable/modules/linear_model.html)
4. Vergara, A., Vembu, S., Ayhan, T., Ryan, M. A., Homer, M. L., & Huerta, R. (2012). Chemical gas sensor drift compensation using classifier ensembles. Sensors and Actuators B: Chemical, 166–167, 320–329. [Source](https://doi.org/10.1016/j.snb.2012.01.074)

**Numerical evidence:** [Portfolio case study](https://dela-ek.github.io/projects/model-monitoring.html) with public aggregate results, source-data links and scope. The implementation itself remains in the private source repository.
