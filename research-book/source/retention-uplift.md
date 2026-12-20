# Chapter 3. Heterogeneous Campaign Response and Budget-Constrained Policy Evaluation

## Abstract

A T-learner estimates conditional conversion differences from randomized email assignments. Candidate models are selected by inverse-probability-weighted (IPW) validation performance under a 30% contact budget. The held-out forest policy estimates 0.352 percentage points of incremental conversion versus no contact, compared with 0.190 for fractional random contact. Results describe a historical randomized experiment and do not measure long-term retention or profit.

## Research questions

Can preassignment covariates rank customers for incremental response under a fixed 30% contact budget, and what is the incremental conversion versus contacting nobody?

## Data and study scope

Use 42,613 randomized men's-email/no-email observations from Hillstrom [1], split 60/20/20 stratified by assignment. The outcome is two-week conversion; the predictors are preassignment behaviors and categories.

## Modeling and identification assumptions

- Randomization with propensity 0.5 within the retained arms, consistency, no interference and outcome availability.
- Both assignment probabilities are positive; covariates precede assignment. Validation and test records are disjoint.
- Candidate fits approximate conditional response functions; a ranking need not consistently recover individual effects. Conditional interval assumes sufficiently independent units and a fixed learned policy.

## Mathematical formulation and model development

### Conditional response and the decision rule

For customer $i$, $T_i=1$ is randomized men's email assignment, $Y_i$ is two-week conversion and $x_i$ consists of recency, purchase history, prior men's/women's purchases, new-customer indicator, ZIP category and channel. The model estimates conditional mean responses, not directly observed individual causal effects:

$$\mu_a(x)=E[Y\mid X=x,T=a],\qquad
\widehat\tau(x)=\widehat\mu_1(x)-\widehat\mu_0(x).$$

The T-learner fits one independent binary response model per arm. Numeric features are standardized; categorical features are one-hot encoded within each fitted arm, with unseen categories handled without new fitted parameters.

### Model development

Two candidate learners were evaluated. Logistic regression uses $\sigma(z)=1/(1+e^{-z})$ with $\mu_a(x)=\sigma(\beta_{0a}+\beta_a^Tz_a(x))$, minimizing Bernoulli negative log-likelihood with an L2 penalty (inverse regularization strength $C=0.2$). The other candidate uses a random forest with 120 trees, maximum depth 5, minimum leaf size 100 and 80% candidate features per split. Its response estimate averages leaf class probabilities:

$$\widehat\mu_a(x)=\frac1{120}\sum_{b=1}^{120}\widehat p_{ab}(x).$$

Trees use randomized features and bootstrap sampling with the default Gini impurity rule. Forest was selected by the validation policy objective rather than classification accuracy. The top $\lfloor0.30n\rfloor$ estimated uplift scores receive a contact decision $\pi_i=1$ (ties broken stably); no realized outcome is used in ranking.

### Policy evaluation with known randomization

Within the two retained arms, assignment propensity is $e(x)=0.5$. Incremental response versus contacting nobody is estimated using inverse-probability weighting:

$$Z_i=\pi_i\left(\frac{T_iY_i}{0.5}-\frac{(1-T_i)Y_i}{0.5}\right),\qquad
\widehat V(\pi)=\frac1n\sum_i Z_i.$$

The random-budget benchmark uses constant fractional policy $\pi_i=0.30$; the all-contact benchmark uses $\pi_i=1$. A conditional normal interval is $\widehat V\pm1.96s_Z/\sqrt n$. It treats the learned policy as fixed and is not a simultaneous interval over every contact budget.

### Validation and interpretation

Treatment-stratified splits contain 25,567 training, 8,523 validation and 8,523 final test customers. Validation selects the learner by maximizing IPW incremental conversion at the 30% budget. Refit the selected pair on train plus validation, then rank and evaluate test once. The result is 0.352 percentage-point incremental conversion versus no email, compared with 0.190 percentage points for a fractional random policy. This is a historical policy estimate, not observed incremental revenue, and the simple interval is not a formal paired superiority test versus random targeting.

## Theoretical justification and convergence

For a fixed policy $\pi(X)$, conditional expectation of $TY/e(X)$ is $E[Y(1)\mid X]$ by consistency and randomization; analogously for controls. Hence $E[Z\mid X]=\pi(X)\tau(X)$ and averaging identifies the incremental policy value. This is an identification proof conditional on randomization and consistency. The T-learner fits arm-specific responses [2]; logistic negative log-likelihood plus positive L2 penalty is convex in slopes, while the random forest is a finite ensemble, not a convex global optimizer. No recorded iteration trace or asymptotic forest-consistency claim is made; bounded influence values and independent units support sample-mean convergence for a fixed policy.

## Results and diagnostic tests

Validation IPW increments: logistic 0.0235 and forest 0.0939 percentage points. The unchanged 30% test policy targets 2,556 of 8,523 held-out customers; the point estimate is 0.352 pp with conditional 95% interval 0.113–0.591 pp. Random assignment and the preassignment feature definition support identification, but overlap of conditional responses and individual counterfactual effects cannot be tested directly.

![Observed study results and evaluation evidence. Original aggregate figure from the portfolio analysis.](/assets/retention-uplift/evaluation.png)

## Sensitivity analysis

Stored descriptive test policy curve: 10% target 0.164 pp vs random 0.063 pp; 30% 0.352 vs 0.190; 50% 0.352 vs 0.317; 95% 0.563 vs 0.602. These are post-selection descriptive scenarios, not alternative chosen budgets or simultaneous superiority tests. No cost or profit function is available.

## Discussion and conclusion

The learned ranking shows an encouraging historical fixed-budget response estimate with uncertainty; absence of observed individual effects and a cost model precludes claiming realized business gains.

## References

1. Hillstrom, K. (2008). MineThatData E-Mail Analytics Challenge [data]. [Source](http://www.minethatdata.com/Kevin_Hillstrom_MineThatData_E-MailAnalytics_DataMiningChallenge_2008.03.20.csv)
2. Künzel, S. R., Sekhon, J. S., Bickel, P. J., & Yu, B. (2019). Metalearners for estimating heterogeneous treatment effects using machine learning. PNAS, 116, 4156–4165. [Source](https://doi.org/10.1073/pnas.1804597116)
3. Scikit-learn. Linear models and ensemble methods [technical documentation]. [Source](https://scikit-learn.org/stable/modules/ensemble.html)

**Numerical evidence:** [Portfolio case study](https://dela-ek.github.io/projects/retention-uplift.html) with public aggregate results, source-data links and scope. The implementation itself remains in the private source repository.
