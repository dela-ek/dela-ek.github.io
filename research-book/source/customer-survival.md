# Chapter 4. Nonparametric Time-to-Repeat-Purchase Estimation

## Abstract

A Kaplan–Meier model of 5,878 retail customers accounts for administrative censoring of second observed purchases. Estimated 90-day repeat probability is 47.7%, and restricted mean waiting time is 63.1 days. Spend-stratified descriptive curves reveal heterogeneity. These are observed invoice outcomes requiring a censoring assumption, not contractual churn or causal effects.

## Research questions

What proportion of identified retail customers place a second observed invoice by 30, 90 and 180 days, accounting for incomplete follow-up? How do curves vary by the first invoice's value?

## Data and study scope

Use Online Retail II positive eligible invoices [1]. Collapse duplicate customer/invoice combinations, order by customer, date and invoice, and define the first observed invoice as origin. No second invoice by the maximum date means administrative censoring. The dataset contains both retail and wholesale purchases.

## Modeling and identification assumptions

- Independent censoring for the estimand or appropriate conditioning; entry dates may correlate with event risk.
- Correct customer linkage, timestamp and eligible-invoice definitions; origin is first observed, not necessarily first lifetime purchase.
- Independent subjects for Greenwood reference uncertainty. No parametric distribution, proportional hazards or fitted Cox model is assumed.

## Mathematical formulation and model development

### Event-time formulation

Let $T_i$ denote days from a customer's first observed eligible invoice to their next distinct invoice. Let $C_i$ be the time from that origin to the last observed dataset timestamp. The observed follow-up and indicator are

$$U_i=\min(T_i,C_i),\qquad \delta_i=\mathbf1\{T_i\le C_i\}.$$

Customers without an observed second invoice have administrative right censoring; a censored customer is not assigned a false repeat event. The target is the population of identified customers in the observed transaction data, not necessarily newly acquired customers.

### Nonparametric estimation

No parametric hazard, Cox regression or churn classifier is fitted. At each distinct observed event time $t_j$, let $n_j=\sum_i\mathbf1\{U_i\ge t_j\}$ be the risk set and $d_j=\sum_i\mathbf1\{U_i=t_j,\delta_i=1\}$ the number of repeat events. The Kaplan–Meier product-limit estimator is

$$\widehat S(t)=\prod_{j:t_j\le t}\left(1-\frac{d_j}{n_j}\right),
\qquad \widehat F(t)=1-\widehat S(t).$$

Event-before-censor handling at ties keeps people censored at $t_j$ in the risk set for events at that time. The pointwise Greenwood variance accumulator is $G(t)=\sum_{j:t_j\le t}d_j/[n_j(n_j-d_j)]$ for nondegenerate risk sets. With $0<\widehat S(t)<1$, log-minus-log transformation gives

$$z=\log[-\log\widehat S(t)],\quad
SE_z=\frac{\sqrt{G(t)}}{|\log\widehat S(t)|}.$$

The survival interval is $[\exp(-\exp(z+1.96SE_z)),\exp(-\exp(z-1.96SE_z))]$; complementary bounds describe repeat probability.

### Restricted mean waiting time and diagnostics

The 90-day restricted mean is the area under the right-continuous survival step function:

$$\widehat{\operatorname{RMST}}(90)=\int_0^{90}\widehat S(t)\,dt.$$

This is numerically evaluated as the sum of rectangle widths times step heights. The study also compares descriptive Kaplan–Meier curves for first-invoice spend below versus at/above its sample median, not a treatment contrast. All 5,878 customers contribute from their first observed invoice; 4,255 have a repeat and 1,623 are censored. Estimated repeat by day 90 is 47.7% and restricted mean wait is 63.1 days. Non-informative censoring conditional on the analyzed design is needed; entry season and follow-up boundaries can violate it. There is no predictive train/test selection step because the estimand is a descriptive survival distribution, not held-out prediction accuracy.

## Theoretical justification and convergence

At each event time the conditional empirical probability of remaining event-free is $1-d_j/n_j$. By the chain rule for conditional survival, multiplying these conditional estimates yields the product-limit estimator [2]. Independent censoring makes observed risk-set event fractions informative about the target hazard; that assumption is not proved by censoring counts. Greenwood propagation follows from approximate binomial conditional hazard variance on the log survival scale. Product-limit evaluation is finite; population consistency is conditional on the event/censoring and support regularity conditions, not an optimizer-convergence claim.

## Results and diagnostic tests

Observed repeat 4,255; right-censored 1,623 (27.6%); 2,795 remain at risk at day 90. Estimated repeat: 23.3% at 30 days, 47.7% at 90, 63.3% at 180. Administrative censoring follows a common calendar endpoint, but varying entry season may violate independence. No formal censoring-independence test or cohort-adjusted survival model was fitted; neither is inferred from the curve.

![Observed study results and evaluation evidence. Original aggregate figure from the portfolio analysis.](/assets/customer-survival/evaluation.png)

## Sensitivity analysis

First-invoice spend below vs at/above the training-free sample median (294.8 units) gives day-90 estimated repeat probability 41.1% vs 54.2% and restricted mean waits 66.5 vs 59.8 days. These are descriptive subgroups of 2,939 each, not adjustment for confounding. No IPCW or informative-censoring sensitivity model was executed.

## Discussion and conclusion

Report repeat probability and waiting time, with explicit censoring and entry-origin caveats. The descriptive differences do not identify an effect of changing invoice value.

## References

1. UCI Machine Learning Repository. Online Retail II [Dataset]. [Source](https://doi.org/10.24432/C5CG6D)
2. Kaplan, E. L., & Meier, P. (1958). Nonparametric estimation from incomplete observations. JASA, 53, 457–481. [Source](https://doi.org/10.1080/01621459.1958.10501452)
3. University of Washington. STAT 425 lecture notes: Survival analysis and Greenwood variance. [Source](https://faculty.washington.edu/yenchic/26W_stat425/Lec5_survival.html)

**Numerical evidence:** [Portfolio case study](https://dela-ek.github.io/projects/customer-survival.html) with public aggregate results, source-data links and scope. The implementation itself remains in the private source repository.
