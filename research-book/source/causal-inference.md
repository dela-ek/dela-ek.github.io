# Chapter 1. Causal Inference from Randomized Experiments and Policy Panels

## Abstract

Two complementary analyses estimate effects on conversion and employment. A randomized comparison of 42,613 email assignments gives a 0.681 percentage-point risk difference (95% Welch interval 0.500–0.861). A paired 378-store difference-in-differences estimate is 2.72 full-time equivalents. Allocation and measured baseline balance support the experiment design; the policy contrast remains sensitive to attrition and untestable counterfactual trends. The chapter distinguishes design-based identification from descriptive policy evidence.

## Research questions

Does assignment to the men's email increase two-week conversion? How does the paired-store employment change in New Jersey compare with Pennsylvania after the minimum-wage change?

## Data and study scope

Use the historical Hillstrom randomized email data [1] and the Card–Krueger fast-food panel [2, 3]. Restrict the randomized comparison to men's email and no email (42,613 records). Of 410 original stores, retain 378 complete operating-store pairs for the policy contrast. The analysis units are customers and stores, respectively.

## Modeling and identification assumptions

- Randomized comparison: consistency, no interference, random assignment within the retained arms, complete and comparable outcome measurement, independent units for the Welch standard error.
- Policy panel: stable treatment status, valid FTE measurement, parallel counterfactual changes and absence of differential contemporaneous shocks; exclusion of missing or closed stores must not induce differential outcome selection.
- Welch intervals require sufficiently regular independent observations. Neither population independence nor the counterfactual assumptions can be proved by observed balance.

## Mathematical formulation and model development

### Estimands and identification

The two analyses answer different questions. In the randomized email study, let $T_i\in\{0,1\}$ denote assignment to men's email rather than no email and $Y_i$ indicate conversion within two weeks. The intention-to-treat estimand is the average effect of assignment, $\tau=E[Y(1)-Y(0)]$. Random assignment, consistency and no interference identify it by a difference in observed means:

$$\widehat\tau=\bar Y_1-\bar Y_0,\qquad \bar Y_a=\frac{1}{n_a}\sum_{i:T_i=a}Y_i.$$

No logistic model or hypothetical individual counterfactuals are fitted. The remaining randomized arm is deliberately excluded before analysis.

### Estimation and uncertainty

For either a binary outcome or a continuous store-level change, let $s_a^2$ be the sample variance in arm $a$. The independent-unit Welch standard error and approximate degrees of freedom are

$$v_a=\frac{s_a^2}{n_a},\quad SE=\sqrt{v_1+v_0},\quad
\nu=\frac{(v_1+v_0)^2}{v_1^2/(n_1-1)+v_0^2/(n_0-1)}.$$

The interval is $\widehat\tau\pm t_{0.975,\nu}SE$. The allocation count diagnostic is a chi-square goodness-of-fit comparison against equal expected counts. Baseline balance is evaluated for five preassignment covariates using

$$\operatorname{SMD}(X)=\frac{\bar X_1-\bar X_0}{\sqrt{(s_1^2+s_0^2)/2}}.$$

The estimated email risk difference is 0.681 percentage points (95% Welch interval 0.500–0.861), not a relative uplift ratio. The sample-ratio p-value of 0.996 and maximum absolute SMD of 0.00761 provide allocation and balance diagnostics, not proof of every identifying assumption.

### Paired-store difference-in-differences

For store $i$, define full-time equivalents $F_{it}=FT_{it}+M_{it}+0.5PT_{it}$ at the pre/post interview and $\Delta_i=F_{i,post}-F_{i,pre}$. The estimator compares the mean within-store changes:

$$\widehat\delta=\frac{1}{n_{NJ}}\sum_{i\in NJ}\Delta_i-\frac{1}{n_{PA}}\sum_{i\in PA}\Delta_i.$$

The 378 complete pairs (304 NJ, 74 PA) are the units of analysis; 32 original records are excluded due to incomplete or nonoperating follow-up. Welch uncertainty is calculated on the **changes**, not on the 756 interviews treated as independent. The estimate is 2.72 FTE (store-level interval 0.062–5.382). A parallel untreated counterfactual trend and absence of state-specific shocks are necessary for a policy-effect interpretation. Two waves cannot empirically test pretrends, and two states do not support reliable state-cluster inference. No event-study regression was fitted to these two-wave real data.

## Theoretical justification and convergence

**Identification proof (conditional).** If $T\perp(Y(0),Y(1))$ and consistency holds, $E[Y\mid T=a]=E[Y(a)\mid T=a]=E[Y(a)]$. Subtraction identifies the intention-to-treat estimand. For the policy panel, equal mean untreated changes imply $E[\Delta Y\mid NJ]-E[\Delta Y\mid PA]=E[Y_{post}(1)-Y_{post}(0)\mid NJ]$ for the maintained comparable population. This equality is conditional on the assumptions; it does not prove parallel trends. Welch uncertainty follows from adding independent sample-mean variances [4]. Means converge by the law of large numbers under independent sampling; the sample estimators use finite arithmetic and have no iterative optimizer.

## Results and diagnostic tests

Allocation chi-square p = 0.996. Recorded standardized differences for recency, history, men's purchases, women's purchases and new-customer status were 0.00683, 0.00761, −0.00458, 0.00759 and −0.00089. These are descriptive diagnostics, not tests of all latent confounding or interference. Store pairs are complete for 378/410 observations; 32 are excluded. The two-period panel cannot test pretrends. State-level dependence remains an inferential limitation.

![Observed study results and evaluation evidence. Original aggregate figure from the portfolio analysis.](/assets/causal-inference/evaluation.png)

## Sensitivity analysis

Compare the randomized contrast with the separate observational DiD as different estimands, not a robustness replication. FTE uses the documented 0.5 part-time multiplier. No alternative multiplier, missing-store imputation, or state-shock sensitivity was run; those would be additional analyses, so no robust causal policy conclusion is asserted.

## Discussion and conclusion

The randomized evidence supports a positive assignment effect in the historical experiment under its design. The policy estimate is a conditional observational contrast, not a state-cluster-robust causal claim.

## References

1. Hillstrom, K. (2008). MineThatData E-Mail Analytics Challenge [data]. [Source](http://www.minethatdata.com/Kevin_Hillstrom_MineThatData_E-MailAnalytics_DataMiningChallenge_2008.03.20.csv)
2. Card, D., & Krueger, A. B. (1992 data). New Jersey and Pennsylvania store panel. [Source](https://davidcard.berkeley.edu/data_sets/njmin.zip)
3. Card, D., & Krueger, A. B. (1993). Minimum wages and employment: a case study of the fast food industry in New Jersey and Pennsylvania. NBER Working Paper 4509. [Source](https://doi.org/10.3386/w4509)
4. Welch, B. L. (1947). The generalisation of Student's problems when several different population variances are involved. Biometrika, 34, 28–35. [Source](https://doi.org/10.1093/biomet/34.1-2.28)

**Numerical evidence:** [Portfolio case study](https://dela-ek.github.io/projects/causal-inference.html) with public aggregate results, source-data links and scope. The implementation itself remains in the private source repository.
