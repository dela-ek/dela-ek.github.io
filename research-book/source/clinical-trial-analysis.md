# Chapter 5. ACTG 175: Baseline-Adjusted CD4 Analysis and Missing-Outcome Sensitivity

## Abstract

A secondary two-arm analysis of the ACTG 175 educational trial data estimates the adjusted 96-week CD4 difference by complete-case ANCOVA with HC3 uncertainty. Among 1,054 selected participants, 654 observed endpoints yield 66.2 cells/mm³ (95% HC3 interval 43.8–88.6). Residual diagnostics identify variance heterogeneity, and deterministic delta scenarios change the contrast materially. The findings illustrate missing-data sensitivity; they do not establish a fully identified treatment effect.

## Research questions

What is the difference in observed 96-week CD4 between randomized ZDV and ZDV+ddI after adjustment for baseline CD4, age and treatment-history stratum? How does the estimate change under specified missing-outcome departures?

## Data and study scope

The speff2trial distributed ACTG 175 teaching data [1] are a secondary source, distinct from the entire original trial [2]. Select arms 0 and 1 (532 and 522 participants). There are 321 and 333 observed week-96 values respectively. Do not confuse selected records, observed endpoints and original clinical trial enrollment.

## Modeling and identification assumptions

- Consistency of treatment assignment, no interference and correct endpoint measurement.
- The additive conditional mean formulation uses baseline CD4, age, and stratum; full rank and finite covariates are necessary.
- For a complete-case treatment-effect interpretation, conditional outcome availability and mean-model adequacy matter; randomization alone does not remove selection from missing follow-up.
- HC3 does not assume homoskedasticity but still relies on a suitable independent-participant large-sample approximation. Delta scenarios are assumptions, not estimated unobserved outcomes.

## Mathematical formulation and model development

### Endpoint and statistical model

The ACTG 175 subset includes randomized ZDV (arm 0) and ZDV+ddI (arm 1). Let $A_i$ denote treatment assignment, $Y_i$ the observed 96-week CD4 count, $B_i$ baseline CD4, $G_i$ age and $S_i$ original antiretroviral stratum. The fixed baseline-adjusted ANCOVA design is

$$Y_i=\beta_0+\beta_A A_i+\beta_B(B_i-\bar B)+\beta_G(G_i-\bar G)
+\gamma_2\mathbf1\{S_i=2\}+\gamma_3\mathbf1\{S_i=3\}+\varepsilon_i.$$

Baseline CD4 and age are centered over the two-arm cohort, and stratum 1 is the reference category. $\beta_A$ is the adjusted mean difference under this additive model. Centering affects the intercept but not the treatment slope. Treatment assignment, not the received therapy or a post-randomization feature, is used.

### Estimation and HC3 uncertainty

Let $R_i=1$ if the endpoint is observed; write $X_o,y_o$ for the complete-case model matrix and response with $n_o=654$ and $p=6$ coefficients. Ordinary least squares minimizes residual sum of squares, giving

$$\widehat\beta=(X_o^T X_o)^{-1}X_o^Ty_o.$$

The implementation computes coefficients with a least-squares solver and checks full rank. For row vector $x_i^T$, residual $e_i=y_i-x_i^T\widehat\beta$ and leverage $h_i=x_i^T(X_o^TX_o)^{-1}x_i$, HC3 uses

$$\widehat V_{HC3}=(X_o^TX_o)^{-1}
\left[\sum_{i:R_i=1}\frac{e_i^2}{(1-h_i)^2}x_ix_i^T\right]
(X_o^TX_o)^{-1}.$$

The 95% treatment interval is $\widehat\beta_A\pm t_{0.975,n_o-p}\sqrt{\widehat V_{HC3,AA}}$. An intercept-plus-treatment complete-case regression supplies the unadjusted comparator. The adjusted difference is 66.2 cells/mm³ (43.8–88.6); the unadjusted difference is 53.6 cells/mm³. HC3 addresses heteroskedasticity of observed residuals, not missing-outcome bias.

### Missing-outcome sensitivity

There are 1,054 selected-arm participants, 654 observed endpoints and 400 missing endpoints. Define a controlled scenario imputation,

$$Y_i^*(\delta)=\begin{cases}Y_i,&R_i=1,\\x_i^T\widehat\beta+\delta A_i,&R_i=0.\end{cases}$$

This denotes piecewise replacement: observed values remain unchanged; missing control outcomes get modeled means; missing treated outcomes get modeled means plus $\delta$. Refit the original design to all filled outcomes for $\delta\in\{-200,-100,-50,0,50,100,200\}$ cells/mm³:

$$\widehat\beta(\delta)=\arg\min_b\sum_{i=1}^{1054}(Y_i^*(\delta)-x_i^Tb)^2.$$

The treatment coefficient moves from approximately −6.1 to 138.6 across the extreme scenarios. Those values are a sensitivity curve, **not** observations or confidence bounds. This is deterministic conditional-mean imputation with a delta adjustment, not stochastic multiple imputation. Randomization alone does not identify an effect when outcome availability is informative. The analysis is an historical, illustrative secondary reanalysis, not a clinical recommendation.

## Theoretical justification and convergence

Normal equations follow by differentiating squared error: $\nabla L=-2X_o^T(y_o-X_o\beta)=0$. For full-rank design, the Hessian $2X_o^TX_o$ is positive definite, so the unique least-squares solution is the global minimizer. Under $E[\varepsilon\mid X,R=1]=0$, conditional expectation of the OLS coefficient equals the modeled coefficient. The conditional expectation assumption cannot be verified in missing cases. HC3 adjusts squared residuals by $(1-h_i)^{-2}$ [3], preserving asymptotic sandwich uncertainty under appropriate regularity, not exact finite-sample validity under all heteroskedasticity. A least-squares solver is used rather than claiming an MCMC or iterative fit convergence check.

## Results and diagnostic tests

Additional post-hoc checks from committed complete-case outputs: design rank 6/6; residual-variance auxiliary regression (studentized Breusch–Pagan/Koenker-style LM = 28.265, df = 5, p = 0.0000323) [4] indicates variance heterogeneity. Jarque–Bera = 10.943, p = 0.00421 [5] indicates departure from normal residual shape. These motivate robust rather than classical homoskedastic inference. Missingness is 39.7% in control vs 36.2% treated; Pearson chi-square = 1.335, p = 0.248. Baseline CD4 standardized difference observed vs missing = 0.118; age = −0.037. The missingness comparison does not establish MCAR or MAR; the original endpoint cannot be examined for missing participants.

![Observed study results and evaluation evidence. Original aggregate figure from the portfolio analysis.](/assets/clinical-trial-analysis/evaluation.png)

## Sensitivity analysis

Delta results in cells/mm³ at shifts −200, −100, −50, 0, 50, 100, 200 are −6.10, 30.07, 48.16, 66.24, 84.32, 102.41, 138.57. Zero shift simply recovers the complete-case fitted contrast under deterministic model imputation. Unadjusted observed-outcome contrast is 53.6. No imputation-based uncertainty interval, competing-risk treatment or external cohort has been evaluated.

## Discussion and conclusion

The adjusted observed-endpoint association is positive, but nearly 38% missing outcomes and sensitivity to assumptions require a carefully qualified interpretation. This research illustration is not medical advice or a treatment recommendation.

## References

1. CRAN speff2trial. ACTG175 teaching dataset [data]. [Source](https://raw.githubusercontent.com/cran/speff2trial/master/data/ACTG175.txt)
2. Hammer, S. M., et al. (1996). A trial comparing nucleoside monotherapy with combination therapy in HIV-infected adults. NEJM, 335, 1081–1090. [Source](https://doi.org/10.1056/NEJM199610103351501)
3. MacKinnon, J. G., & White, H. (1985). Some heteroskedasticity-consistent covariance matrix estimators with improved finite sample properties. Journal of Econometrics, 29, 305–325. [Source](https://doi.org/10.1016/0304-4076(85)90158-7)
4. Breusch, T. S., & Pagan, A. R. (1979). A simple test for heteroscedasticity and random coefficient variation. Econometrica. [Source](https://doi.org/10.2307/1911963)
5. Jarque, C. M., & Bera, A. K. (1987). A test for normality of observations and regression residuals. International Statistical Review, 55, 163–172. [Source](https://doi.org/10.2307/1403192)

**Numerical evidence:** [Portfolio case study](https://dela-ek.github.io/projects/clinical-trial-analysis.html) with public aggregate results, source-data links and scope. The implementation itself remains in the private source repository.
