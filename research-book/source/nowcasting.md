# Chapter 13. Financial-Market Nowcasting with a Contractive Recurrent Remainder Model

## Abstract

This study develops the Contractive Recurrent Remainder Nowcast (CRRN), an eight-state nonlinear reservoir with a convex readout and an exact observed-variance contribution. The target is quarterly annualized realized variance of the S&P 500, estimated after month one and month two from historical market closes and available VIX observations. Four mathematical theorems establish ideal conditional-projection optimality, state contraction and fading memory, unique penalized estimation, and coherent nonnegative remainder estimation; a conditional proposition describes statistical convergence. Across 51 held-out quarters (102 checkpoints), variance MAE is 115.55, compared with 162.91 for prior-quarter extrapolation, 116.43 for a linear ablation and 116.23 for the trailing anchor. Block-bootstrap intervals do not establish superiority over the stronger comparators; residual dependence and the VIX ablation expose important limitations. The evidence supports a mathematically well-defined research prototype, not deployment readiness or a novel-network priority claim.

## Research questions

1. How can a current-quarter but incompletely observed market-risk aggregate be defined as a conditional expectation under a growing information set?
2. Can a contractive recurrent state and nonnegative remainder estimate yield a stable, uniquely estimable, time-ordered procedure?
3. Does CRRN improve held-out variance accuracy over simple extrapolation and its linear ablation? How sensitive are the findings to the recurrence, penalty, VIX availability and historical regime?

## Data and study scope

Use archived daily S&P 500 closing levels [1], recorded from 1957 through December 23, 2019; 15,853 valid daily returns after the first differencing operation. Use CBOE's daily VIX history via the pinned mirror [2], masking pre-2004 values to avoid the modern VIX's retrospectively constructed history. Retain 247 complete calendar quarters, 1958Q1–2019Q3; prior 1957 data initialize feature windows. The incomplete 2019Q4 is excluded. Dates, positive close levels, finite market-feature values and three-month quarters are validated; data are archival vendor/mirror observations, not independently audited exchange data or vintage-tracked releases. The target is a close-to-close variance proxy (not index returns, a price nowcast or an investable strategy). The prior GDP benchmark remains a distinct project analysis on revised macro series. Andersen et al. [8] develop realized-volatility theory based on high-frequency intraday observations; our daily close-to-close sum is a different discretization and is not labeled an intraday quadratic-variation estimate.

## Modeling and identification assumptions

- Square-integrable quarter target for the conditional-mean theorem; nonnegative remaining sum of squared returns by construction.
- Nested information sets, available closing observations through the designated cutoff and no look-ahead; historical data are not a full vintage archive.
- The explicitly scaled recurrent matrix norm is below one, with fixed random hidden parameters and bounded nonlinear activation. For convergence of the penalized readout, $\lambda>0$; no nonconvex training is claimed.
- Historical conditional relationships must have enough stability for learned readout coefficients to be useful; strict stationarity and ergodicity are needed only for the conditional statistical proposition. They cannot be verified from a single market series.
- Dependence within quarters and across consecutive quarters motivates the block bootstrap. Its empirical intervals rely on an approximate stable dependent loss process, not an assumption of independent 102 observations.
- Current-day VIX records are assumed observed after their close; pre-2004 back-calculated history is masked, and missingness is treated as information, not assumed missing at random.

## Mathematical formulation and model development

### Information filtration and the target estimand

Let $P_d$ be the archived S&P 500 closing level on trading day $d$. Daily percentage log return is $r_d=100\log(P_d/P_{d-1})$. For calendar quarter $q$, define the realized annualized variance proxy

$$Y_q=4\sum_{d\in q}r_d^2.$$

Units are annualized squared percentage points. Its square root is a descriptive annualized volatility proxy, not the conditional expectation of volatility. The factor 4 annualizes a quarterly sum without assuming advance knowledge of the number of trading days. Close-to-close returns include overnight price changes, and do not include intraday realized quadratic variation or dividends. The quarter begins at the first observed trading return following the preceding close.

Let $c_{qk}$ be the last observed trading close of month $k\in\{1,2\}$ in quarter $q$. Define the filtration $\mathcal F_{qk}=\sigma\{P_d,V_d,M_d:d\le c_{qk}\}$ with prior completed quarter outcomes and calendar information; $V_d$ denotes VIX closing level and $M_d$ its observability indicator. The observed contribution $S_{qk}$ and remaining contribution $R_{qk}$ are

$$S_{qk}=4\sum_{d\in q,\ d\le c_{qk}}r_d^2,\qquad R_{qk}=Y_q-S_{qk}\ge0.$$

The target is the full current-quarter aggregate while it is incomplete, not a prediction of an already observed index close. This is an after-close retrospective current-period nowcast with a forecast component for unobserved future days. The theoretically optimal squared-loss forecast is

$$m_{qk}=E[Y_q\mid\mathcal F_{qk}]=S_{qk}+E[R_{qk}\mid\mathcal F_{qk}].$$

The formulation follows the expanding-information principle of nowcasting [3] and the use of temporal variance components in volatility forecasting [5]. It differs from the earlier GDP ridge benchmark, which is a separate target and not an empirical baseline in this experiment.

### Multi-horizon information and measurement masks

For calendar month $t$, let $v_t=12\sum_{d\in t}r_d^2$. Let $a_t^{(w)}$ and $a_t^{(d)}$ be $252$ times the average of the most recent five and 21 observed squared returns, respectively. The feature vector contains

$$\begin{aligned}x_t=(&\log(1+a_t^{(w)}),\log(1+a_t^{(d)}),\log(1+v_t),\\ &\log(1+\bar v_{t,3}),\log(1+\bar v_{t,12}),\ell_t^-,u_t,\\ &\log(1+Y_{q(t)-1}),\log(1+V_t^2)).\end{aligned}$$

where $\bar v_{t,L}=L^{-1}\sum_{j=0}^{L-1}v_{t-j}$; $\ell_t^-=\sum_{d\in t}r_d^2\mathbf1\{r_d<0\}/\sum_{d\in t}r_d^2$ is the downside share, $u_t=\sum_{d\in t}r_d$ the monthly cumulative log return, and $V_t$ is the VIX at the same cutoff if available. These are nine features; five-day/21-day values are moving trading-day summaries, not separate published macro releases. The modern VIX is masked prior to 2004, rather than treating retrospective back-calculation as historically observed. No separate GDP release or external release-vintage data are used.

At each quarter origin $q$, all feature means and standard deviations are computed only from months in strictly earlier completed quarters. For coordinate $j$, let $M_{tj}$ equal one if that coordinate is observed. Observed coordinates are standardized and clipped at six standard deviations; missing coordinates are set to zero *after* standardization.

$$z_{tj}=M_{tj}\operatorname{clip}((x_{tj}-\mu_{qj})/s_{qj},-6,6).$$

When a coordinate is entirely unavailable in training, the implementation uses mean zero and scale one; a zero or negligible scale also uses one. The VIX indicator is appended to $z_t$ as the tenth coordinate. This explicitly distinguishes mean-filled unavailable observations from observed standardized values. The state is recomputed at each origin with the earlier-quarter scalers. All features other than the VIX are required to be finite; missing market close observations are not interpolated. No future feature, target or target-dependent tuning is used within a held-out quarter.

### Contractive recurrent remainder model

The proposed project-specific estimator is the **Contractive Recurrent Remainder Nowcast (CRRN)**. The design combines a known observed contribution, a nonnegative estimated remaining contribution, a bounded nonlinear recurrent state and a regularized fitted readout; echo-state network theory provides its foundation [4]. It is a new implementation for this portfolio, not a claim to have invented reservoir computing or established priority over published variants.

Let $h_t\in\mathbb R^8$ be a state with initial $h_0=0$. Generate $\widetilde A$ and $B$ using a fixed seed 1729. Normalize the recurrent matrix by the induced Euclidean norm to ensure a contractive map, using fixed $\rho=0.7$:

$$A=\rho\widetilde A/\|\widetilde A\|_2,\qquad h_t=\tanh(Ah_{t-1}+Bz_t+c).$$

Entries of $\widetilde A$ are independent standard normal draws; $B$ is a normal matrix divided by $\sqrt{10}$; the bias entries use normal standard deviation 0.15. These state parameters remain fixed. The trainable readout uses both the ten standardized input features and eight recurrent states, concatenated as $f_t=(z_t^T,h_t^T)^T$. This means the system learns nonlinear history features without backpropagating through a nonconvex recurrent optimizer. The term "new method" here denotes the structured CRRN formulation and its market application, not a new class of neural networks.

Define the trailing anchor $a_{qk}=(3-k)\bar v_{t,3}/3$ using only the three most recent completed months through month $t=c_{qk}$. The stage-specific training label is the residual from the anchor, $u_{qk}=R_{qk}-a_{qk}$. Let $F_{qk}$ be the matrix with rows $f_t$ from checkpoint $k$ in preceding completed quarters; its column means and scales form a second training-only standardization that produces $X_{qk}$. For each stage, estimate an intercept and regularized linear readout:

$$\min_{b,w}\sum_{i<q}(u_{ik}-b-w^Tx_{ik}^*)^2+\lambda\|w\|_2^2,\qquad \lambda>0.$$

Here $x^*$ denotes the standardized readout features, not the raw market vector. With $X$ centered and $u_c=u-\bar u\mathbf1$, the solution and final prediction are

$$\widehat w=(X^TX+\lambda I)^{-1}X^Tu_c,\quad \widehat b=\bar u,$$

$$\widehat Y_{qk}=S_{qk}+\max\{0,a_{qk}+\widehat b_k+\widehat w_k^Tx_{qk}^*\}.$$

Only the estimated remainder is clipped; the observed contribution is exact by definition. Ridge regularization [6] reduces ill conditioning in the correlated feature design. The readout is separately fitted at month-one and month-two checkpoints; the output is not constrained to be monotone across these checkpoints because legitimate information can increase or reduce the total expected variance.

### Chronological evaluation and baseline formulas

Use quarters 1958Q1–1999Q4 as initial training (168 quarters), 2000Q1–2006Q4 as the validation period (28), and 2007Q1–2019Q3 as untouched-until-evaluation test (51). Stop at 2019Q3 because the source snapshot ends December 23, 2019 and the final quarter is incomplete. All prior completed quarters enter the expanding fit; within a quarter, month-one and month-two predictions may use observations through their respective cutoff, but the realized full quarter target is not included before the quarter ends. Even if feature arrays contain later rows, feature scaling is based on earlier quarters and the recurrence is causal, as verified by perturbing future rows. The penalty grid is $\{0.1,1,10,100\}$. Select one shared penalty by the mean absolute validation error across the two checkpoints; choose 100. The architecture, seed, mask rule and split are fixed before model evaluation. The data predate this retrospective study; it is not a preregistered prospective experiment.

For comparators, the same observation cutoffs and test quarters are used:

$$\widehat Y^{\mathrm{prefix}}_{qk}=3S_{qk}/k,$$
$$\widehat Y^{\mathrm{prior}}_{qk}=S_{qk}+\frac{3-k}{3}Y_{q-1},$$
$$\widehat Y^{\mathrm{trail}}_{qk}=S_{qk}+a_{qk}.$$

A fourth comparator uses identical features, masks, anchor and positive remainder but removes $h_t$; its regularization is selected independently on validation (100). This is a controlled ablation; the trailing model has no fitted coefficient. The multiscale linear comparator is inspired by HAR-style variance components [5], not an exact replication of the intraday HAR-RV algorithm.

Accuracy is measured on the variance scale by mean absolute and root-mean-square error, with additional derived volatility error, $e_{qk}=Y_q-\widehat Y_{qk}$:

$$\operatorname{MAE}_{Y}=\frac1N\sum |e_{qk}|,\quad
\operatorname{RMSE}_{Y}=\sqrt{N^{-1}\sum e_{qk}^2},$$
$$\operatorname{MAE}_{\sigma}=\frac1N\sum |\sqrt{Y_q}-\sqrt{\widehat Y_{qk}}|.$$

Although squared loss motivates the conditional mean, validation uses MAE as a robust comparison metric; the conditional median, not mean, is the population MAE minimizer. The two checkpoints of one quarter are dependent, so uncertainty analysis must use paired quarter blocks rather than pretending to have 102 independent quarters.

## Theoretical justification and convergence

### Theorem 1: conditional projection and the value of information

**Statement.** Suppose $Y_q\in L^2$ and $\mathcal F_{q1}\subseteq\mathcal F_{q2}$. For any $\mathcal F_{qk}$-measurable $g\in L^2$, the conditional mean $m_{qk}$ is the unique minimizer (up to almost-sure equivalence) of squared-error risk, and

$$E[(Y_q-g)^2]=E[(Y_q-m_{qk})^2]+E[(m_{qk}-g)^2].$$

Furthermore, the expected squared-error improvement from month one to month two equals $E[(m_{q2}-m_{q1})^2]\ge0$.

**Proof.** Expand the squared error. The cross term equals $2E[(m_{qk}-g)E[Y_q-m_{qk}\mid\mathcal F_{qk}]]=0$, by iterated expectation and measurability. The remaining sum is nonnegative and is minimized when $g=m_{qk}$. For the nested information sets, $E[m_{q2}\mid\mathcal F_{q1}]=m_{q1}$ by the tower property. Apply the same orthogonal decomposition with $g=m_{q1}$ and the finer information set. This proves the identity and expected risk monotonicity. Individual realized errors may increase after updates. The finite sample, learned approximations and each empirical loss function need not share this monotonicity. QED.

**Remark on information news.** For a newly observed square-integrable data vector $W$, its innovation is $W-E[W\mid\mathcal F_{q1}]$, not the entire release. The innovation is orthogonal to every square-integrable function measurable with respect to the old information, by iterated expectations. Raw new observations are generally correlated with old observations. For the ideal conditional mean, $m_{q2}-m_{q1}$ likewise has conditional mean zero under the filtration. In a *linear* projection onto the previous span and the linear span of innovations with invertible covariance, the revision is the covariance of target residual and innovation times the inverse innovation covariance times the innovation. The nonlinear CRRN is not claimed to equal that linear revision or to satisfy martingale calibration exactly; those are idealized reference properties [3].

### Theorem 2: stable recurrent dynamics and bounded memory

**Statement.** For fixed, common parameters and inputs, assume $\|A\|_2\le\rho<1$. For any two initial states and any identical input sequence,

$$\|h_t-\widetilde h_t\|_2\le\rho^t\|h_0-\widetilde h_0\|_2.$$

For different input sequences with the same weights,

$$\|h_t-\widetilde h_t\|_2\le\rho^t\|h_0-\widetilde h_0\|_2
+\|B\|_2\sum_{j=0}^{t-1}\rho^j\|z_{t-j}-\widetilde z_{t-j}\|_2.$$

**Proof.** Componentwise tanh has derivative at most one, so it is one-Lipschitz in Euclidean norm. By the triangle inequality, the difference at time $t$ is at most $\rho\|h_{t-1}-\widetilde h_{t-1}\|_2+\|B\|_2\|z_t-\widetilde z_t\|_2$. Iterating the inequality gives the claimed convolution bound, and identical inputs remove the second term. Tanh states lie inside $[-1,1]^8$. To see existence of a unique causal state for a bounded infinite input past, start the system from zero at progressively earlier times. At a fixed endpoint the difference between any two such trajectories is bounded by $2\sqrt8\rho^L$, where $L$ is the common-history length. These endpoint states form a Cauchy sequence in complete Euclidean space. Its limit is independent of initialization, and satisfies the recurrence by continuity. For input discrepancies bounded by $D$, the distant-history contribution beyond $L$ is at most $\|B\|_2D\rho^L/(1-\rho)$. QED.

**Corollary.** The state map has fading memory and is stable at the selected norm 0.7. Boundedness and contraction establish a dynamical property, not the learned mapping's statistical correctness. General reservoir universality results [4] require a sufficiently rich family and appropriate fading-memory hypotheses; a fixed eight-unit realization is not guaranteed to approximate any market conditional expectation arbitrarily well. The proof applies to a fixed scaler and fixed origin; successive re-estimation may change the scaler and output weights.

### Theorem 3: unique regularized estimator and optimization convergence

**Statement.** For any finite standardized readout matrix $X\in\mathbb R^{n\times p}$ and $\lambda>0$, let $J(w)=\|u_c-Xw\|_2^2+\lambda\|w\|_2^2$. There exists a unique global minimizer, even if the design is rank deficient.

**Proof.** The Hessian $H=2(X^TX+\lambda I)$ is symmetric positive definite, since for every nonzero $v$,

$$v^THv=2\|Xv\|_2^2+2\lambda\|v\|_2^2>0.$$

The objective is strongly convex and coercive. The first-order condition is $(X^TX+\lambda I)w=X^Tu_c$. The matrix is invertible, yielding the stated estimator (the intercept is the response mean by centering). For gradient descent on this quadratic, $w^{(j+1)}-w^*=(I-\eta H)(w^{(j)}-w^*)$. If $0<\eta<2/\lambda_{\max}(H)$, the induced norm of $I-\eta H$ is strictly less than one; the iterates converge geometrically from any finite initialization. The implementation instead solves the linear system directly, so it does not rely on an iterative optimizer or claim convergence of nonconvex end-to-end neural training. QED.

The inverse-norm bound $\|(X^TX+\lambda I)^{-1}\|_2\le1/\lambda$ also implies (holding $X$ fixed) the response perturbation inequality

$$\|\widehat w(u_c+\delta)-\widehat w(u_c)\|_2\le\|X^T\delta\|_2/\lambda.$$

This is a finite-sample stability result for response perturbations, not a guarantee under arbitrary distribution shift or changes in tuning and scaling.

### Theorem 4: nonnegative remainder coherence

**Statement.** If the observed $S$ is known and the actual remainder $R\ge0$, the projection of any real-valued estimate $\widetilde R$ onto $[0,\infty)$ cannot increase either squared or absolute error, and the resulting nowcast satisfies $\widehat Y\ge S$.

**Proof.** When $\widetilde R\ge0$ the projection changes nothing. When $\widetilde R<0$, $|R-0|=R\le R-\widetilde R=|R-\widetilde R|$, and squaring preserves the inequality. Add the same $S$ to target and estimate. This proves coherence and pointwise error non-increase relative to the *same* unclipped estimate. It does not imply the clipped CRRN beats any different benchmark. QED.

### Proposition 5: conditional statistical convergence and limitations

Suppose for a fixed checkpoint and fixed deterministic feature map that the pairs $(X_i^*,u_i)$ are stationary ergodic, with finite second moments, and $n^{-1}X_n^TX_n\to Q$ and $n^{-1}X_n^Tu_c\to b$ almost surely (e.g. from the ergodic theorem with centered finite-moment inputs). Suppose $Q$ is positive definite, $\lambda_n/n\to c\ge0$. Dividing the normal equations by $n$ and using the continuity of matrix inversion,

$$\widehat w_n=(n^{-1}X_n^TX_n+\lambda_n I/n)^{-1}(n^{-1}X_n^Tu_c)\to(Q+cI)^{-1}b.$$

When $c=0$, this is the best linear projection coefficient in the specified feature family, under the corresponding population moments; it equals the conditional-mean remainder correction only when that mean lies in the family. When $c>0$, the limit is the penalized population projection. The result is conditional: finite fourth moments of returns are sufficient under the present squared-return target for the second-moment requirement, but are not inferred from the data. Changes in regimes, VIX availability, feature-scaling estimates and the random feature map can invalidate fixed-feature stationarity; this proposition is not an unconditional consistency theorem for the full expanding-window implementation. An approximation-estimation decomposition follows by adding and subtracting the population projection: squared prediction risk relative to the ideal conditional mean includes approximation error plus estimation error, with the usual orthogonality only for the appropriate projection. Neither component is automatically zero.

### Theory-to-evidence audit

The model's state norm constraint, uniqueness of the readout and nonnegative projection are consequences of its construction; numerical tests verify that the implementation respects those properties. The filtration requires timely observations and no leakage; chronology and perturbation tests support the implemented cutoff rule but cannot reconstruct all historical data vintages. Square integrability, representativeness and stationary or slowly changing predictive relationships are statistical assumptions—not deductions from observed fit. The blocked bootstrap is descriptive under temporal dependence; its approximate validity requires a stable dependent loss process and suitable block length. Financial regime changes limit that approximation. No finite sample can establish universal superiority or prove future model accuracy.


## Results and diagnostic tests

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


![Observed study results and evaluation evidence. Original aggregate figure from the portfolio analysis.](/assets/nowcasting/financial_nowcast_evaluation.png)

## Sensitivity analysis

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


## Discussion and conclusion

CRRN establishes four desirable mathematical properties under stated conditions: squared-loss conditional-projection logic, fading-memory stability of the fixed recurrent state, unique regularized readout with explicit solution, and a coherent nonnegative remaining contribution. The numerical checks support implementation fidelity; the historical experiment shows an advantage over prior-quarter extrapolation but not a statistically established advantage over the linear or trailing-anchor alternatives. A simpler baseline wins for some metrics and regimes. The empirical residual-dependence and VIX-ablation findings argue against an unqualified reliability claim. Further research should freeze any revised design before evaluation on an independent contemporary archive, independently validate data timestamps and coverage, benchmark established volatility estimators (e.g., GARCH and exact HAR-RV with appropriate higher-frequency inputs), construct separately calibrated predictive intervals, and assess stability under structural breaks. This is an independently implemented method variant in an established research family; peer review, external replication and evidence of priority would be required for a claim of scientific novelty. No real-time trade or financial advice is offered.

## References

1. S&P 500 daily close, historical Yahoo Finance archive, fja05680/dow-sp500-100-years, immutable revision 52a1ddd [data]. [Source](https://github.com/fja05680/dow-sp500-100-years/blob/52a1ddd481fc947e511f709896d4f2b3fb49fb0e/SP500.csv)
2. Cboe Global Markets. VIX historical daily index values [data]; immutable data mirror revision 8354ed8. [Source](https://github.com/datasets/finance-vix/blob/8354ed8aa0a881cbaf20fa443541733c8302c7e8/data/vix-daily.csv)
3. Giannone, D., Reichlin, L., & Small, D. (2008). Nowcasting: The real-time informational content of macroeconomic data. Journal of Monetary Economics, 55(4), 665–676. [Source](https://doi.org/10.1016/j.jmoneco.2008.05.010)
4. Grigoryeva, L., & Ortega, J.-P. (2018). Echo state networks are universal. Neural Networks, 108, 495–508. [Source](https://doi.org/10.1016/j.neunet.2018.08.025)
5. Corsi, F. (2009). A simple approximate long-memory model of realized volatility. Journal of Financial Econometrics, 7(2), 174–196. [Source](https://doi.org/10.1093/jjfinec/nbp001)
6. Hoerl, A. E., & Kennard, R. W. (1970). Ridge regression: Biased estimation for nonorthogonal problems. Technometrics, 12(1), 55–67. [Source](https://doi.org/10.1080/00401706.1970.10488634)
7. Ljung, G. M., & Box, G. E. P. (1978). On a measure of lack of fit in time series models. Biometrika, 65(2), 297–303. [Source](https://doi.org/10.1093/biomet/65.2.297)
8. Andersen, T. G., Bollerslev, T., Diebold, F. X., & Labys, P. (2003). Modeling and forecasting realized volatility. Econometrica, 71(2), 579–625. [Source](https://doi.org/10.1111/1468-0262.00418)

**Numerical evidence:** [Portfolio case study](https://dela-ek.github.io/projects/nowcasting.html) with public aggregate results, source-data links and scope. The implementation itself remains in the private source repository.
