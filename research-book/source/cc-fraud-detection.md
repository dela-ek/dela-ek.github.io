# Chapter 10. Rare-Event Credit-Card Classification with Frozen Decision Thresholds

## Abstract

A chronological 60/20/20 evaluation uses two regularized logistic candidates and validation-only F1 thresholding. The selected balanced model identifies 50 of 75 fraudulent test transactions with four false positives; AP is 0.744 and recall is 66.7%. The short historical dataset, rare-event uncertainty and unverified original PCA fitting prohibit claiming operational loss prevention.

## Research questions

Can a fraud model rank rare events in a later chronological block without rebalancing its test distribution? What precision and recall result from a validation-selected frozen threshold?

## Data and study scope

The ULB/Worldline anonymized European card benchmark is obtained through the TensorFlow public mirror [1]. All 284,807 rows are time ordered. Provider PCA coordinates and Amount are predictors; Time is for ordering only. The dataset spans two historical days.

## Modeling and identification assumptions

- Provider labels are treated as ground truth; supplied coordinates are valid, but original PCA fitting population and cardholder clustering are unknown.
- Chronological split preserves disjoint records, though ties share boundary timestamps.
- Logistic link is a working score model rather than a claim of perfect log-odds specification. Rare events and class balancing can impair probability calibration. Wilson uncertainty assumes independent fraud cases for its usual interpretation.
- Distinguish ranking from calibration: changing effective class priors can distort posterior probability estimates [3]. The cited undersampling study supplies conceptual context, not an algorithm used here; this project uses class weights, not undersampling.

## Mathematical formulation and model development

### Probability model for a rare event

Let $y_i\in\{0,1\}$ be the observed fraud label and $x_i$ contain the 28 supplied anonymized PCA coordinates and transaction amount. Time determines chronology but is not a model predictor. Training means and scales define $z_{ij}=(x_{ij}-\mu_j)/s_j$. Binary logistic regression models the log odds:

$$\eta_i=\beta_0+\beta^Tz_i,\qquad
p_i=\operatorname{Pr}(Y_i=1\mid z_i)=\frac1{1+\exp(-\eta_i)}.$$

The fitted objective is weighted Bernoulli negative log-likelihood with L2 regularization,

$$\min_{\beta_0,\beta}\sum_i w_i[\log(1+\exp(\eta_i))-y_i\eta_i]
+\frac{\|\beta\|_2^2}{2C},\qquad C=1.$$

The intercept is not penalized. The unweighted candidate uses $w_i=1$; the balanced candidate uses $w_i=n/(2n_{y_i})$, giving both classes equal total fitting weight. The LBFGS optimizer is configured for up to 1,000 iterations. Balancing affects the estimation objective without oversampling rows or rebalancing the test set; balanced output scores should not automatically be interpreted as calibrated natural-prevalence probabilities.

### Validation-first selection and threshold

All 284,807 transactions are stably sorted by Time; chronological row blocks of 170,884 / 56,961 / 56,962 define training, validation and test. Candidate class weighting is selected by validation average precision (AP). For descending distinct thresholds indexed by $k$, AP integrates precision over recall increments:

$$AP=\sum_k(R_k-R_{k-1})P_k,\quad
P_k=\frac{TP_k}{TP_k+FP_k},\quad
R_k=\frac{TP_k}{TP_k+FN_k}.$$

For the winning balanced model, the validation operating threshold maximizes $F_1(t)=2P(t)R(t)/[P(t)+R(t)]$ across observed validation scores. The frozen rule classifies $\widehat y_i=\mathbf1\{p_i\ge t^*\}$ with $t^*\approx0.999977$. There is no refit after threshold selection.

### Held-out evaluation and uncertainty

Final test has 75 fraud cases; the model identifies 50 with 4 false-positive alerts, achieving recall 66.7%, precision 92.6% and AP 0.744. The empirical no-skill AP reference is prevalence (about 0.132%). Recall uncertainty is reported using the Wilson interval for $\widehat r=TP/(TP+FN)$ with $n_+=TP+FN$ and $z=1.96$:

$$\frac{\widehat r+z^2/(2n_+)\ \pm\ z\sqrt{\widehat r(1-\widehat r)/n_++z^2/(4n_+^2)}}{1+z^2/n_+}.$$

The recall interval is descriptive (55.4–76.3%); shared boundary timestamps, rare positives, unobservable PCA fitting provenance, unmodeled costs and possible transaction dependence limit interpretation. Ranking and a validation-selected threshold are not a live fraud intervention or cost-optimized operating policy.

## Theoretical justification and convergence

For logistic loss $\ell(\eta;y)=\log(1+e^\eta)-y\eta$, first derivative is $p-y$, second derivative $p(1-p)\ge0$. Nonnegative class weights preserve convexity; positive slope penalty adds curvature. The binary classifier is fitted numerically with L-BFGS [2], max 1,000 iterations, but saved outputs do not include gradient norms or iteration count. AP and threshold evaluation are empirical, not fitted objective values. No global performance guarantee follows from convex optimization.

## Results and diagnostic tests

Validation AP is 0.6507 for unweighted and 0.7725 for balanced; later test AP 0.7438. Among 56,962 test rows, 75 are positive. Confusion counts: TP 50, FP 4, FN 25, TN 56,883. Recall 66.7% with descriptive Wilson 95% 55.4–76.3%. The balanced threshold is exceptionally high; provider PCA provenance and delayed/clustered fraud labels are not testable. No formal linear-logit adequacy or calibration slope test was performed.

![Observed study results and evaluation evidence. Original aggregate figure from the portfolio analysis.](/assets/cc-fraud-detection/evaluation.png)

## Sensitivity analysis

Compare class-weight candidates on validation and the frozen decision point on test. AP reflects a sweep of scores without tuning on test; no threshold is optimized after validation. No alternative cost ratio, time horizon, case grouping or calibrated probability model was run. High discrimination does not imply optimal economic decisions.

## Discussion and conclusion

The held-out ranking and confusion matrix provide useful rare-event evidence under the specified benchmark, not a production fraud policy or financial-loss estimate.

## References

1. ULB/Worldline European credit-card transaction classification benchmark (2013), TensorFlow public tutorial mirror [data]. [Source](https://storage.googleapis.com/download.tensorflow.org/data/creditcard.csv)
2. Scikit-learn. Logistic regression and linear models [technical documentation]. [Source](https://scikit-learn.org/stable/modules/linear_model.html)
3. Dal Pozzolo, A., Caelen, O., Johnson, R. A., & Bontempi, G. (2015). Calibrating probability with undersampling for unbalanced classification. IEEE SSCI, 159–166. [Source](https://doi.org/10.1109/SSCI.2015.33)

**Numerical evidence:** [Portfolio case study](https://dela-ek.github.io/projects/cc-fraud-detection.html) with public aggregate results, source-data links and scope. The implementation itself remains in the private source repository.
