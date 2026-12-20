# Chapter 9. Design-Based Estimation of Education Attainment with ACS Replicate Weights

## Abstract

A weighted ratio estimator and all 80 official successive difference replicate weights estimate 2023 education attainment for Delaware adults aged 25+. Among 7,554 records, the weighted bachelor's-or-higher proportion is 36.4% (95% design-based normal interval 34.7–38.1%), versus unweighted 38.6%. Age-domain estimates and weight diagnostics illustrate the survey design's role.

## Research questions

What share of Delaware adults aged at least 25 achieved a bachelor's degree or higher in 2023? How do estimates and uncertainty differ across age domains and from the unweighted sample?

## Data and study scope

Use the 2023 ACS one-year Delaware person PUMS [1]. Official full person weight PWGTP and all 80 person replicate weights are provided; age-domain filters and SCHL >=21 define the target. This is survey estimation rather than a prediction model.

## Modeling and identification assumptions

- Population, period and domain definitions match the data dictionary; published weights and replicates are valid for stated PUMS estimation.
- Nonzero domain denominators and correctly aligned full/replicate weights; sample records are not independent simple-random-draw substitutes.
- The normal interval is an approximation; it does not account for every possible coverage, disclosure, nonresponse or measurement issue.

## Mathematical formulation and model development

### Target population and weighted estimand

For the 2023 Delaware ACS PUMS age-25-and-older domain $\mathcal D$, $Y_i=\mathbf1\{SCHL_i\ge21\}$ indicates bachelor's degree or higher and $w_i=PWGTP_i$ is the official person weight. The estimated population proportion is a weighted ratio,

$$\widehat P=\frac{\sum_{i\in\mathcal D}w_i Y_i}{\sum_{i\in\mathcal D}w_i}.$$

The estimated domain population is $\widehat N=\sum_{i\in\mathcal D}w_i$. This is a design-based descriptive estimator, not a fitted regression, a prediction task, or a reweighting algorithm learned from the sample. Equal weighting gives the unweighted sample mean, not the population estimate.

### Successive difference replication (SDR)

The 80 provided person replicate weights $w_{ir}=PWGTP_{ir}$ encode the survey design and adjustment process. Recompute the entire ratio for each replicate,

$$\widehat P_r=\frac{\sum_{i\in\mathcal D}w_{ir}Y_i}{\sum_{i\in\mathcal D}w_{ir}},
\qquad r=1,\ldots,80.$$

The ACS successive difference replication variance and standard error are

$$\widehat{\operatorname{Var}}(\widehat P)=\frac4{80}
\sum_{r=1}^{80}(\widehat P_r-\widehat P)^2,\qquad
SE=\sqrt{\widehat{\operatorname{Var}}(\widehat P)}.$$

The reported two-sided 95% Wald interval is $\widehat P\pm1.96SE$ rather than the ACS commonly published 90% margin of error. Recompute both numerator and denominator within each prespecified age domain (25–44, 45–64, 65+) and for the complete adult target.

### Diagnostics and results

The pipeline compares the unweighted share with the official weighted estimate and includes a weight-concentration statistic,

$$n_{Kish}=\frac{(\sum_i w_i)^2}{\sum_i w_i^2}.$$

This quantity measures concentration of weights, not the true effective sample size accounting for all survey design features. Code checks the expected 80 replicate columns, positive person weights and the nonnegative weights of this specific prepared dataset. There is no separate train/test phase: geography, year, population, education definition and estimator are fixed beforehand. The analysis of 7,554 records estimates a population of 730,263; weighted prevalence 36.4% (SE 0.878 percentage points; 95% interval 34.7–38.1%) versus 38.6% unweighted. Replicate estimates are not independent sampled populations.

## Theoretical justification and convergence

With valid probability weights the weighted total is a Horvitz–Thompson-type total; the proportional estimate divides the estimated outcome total by estimated domain total. If both design-weighted totals are consistent and the denominator is positive, the continuous-mapping theorem gives consistency of the ratio. It is not generally exactly unbiased in finite samples. SDR variance uses the agency-provided 4/80 factor and replicate construction [2], not an independence model for replicates. All operations are finite sums; no iterative regression convergence is relevant. Design-validity conditions originate from survey methodology, not a significance test on this sample. Fay and Train [3] supply research context for successive-difference replication. The ACS-specific replicate variance factor and weights are taken from the official ACS methodology [2].

## Results and diagnostic tests

Verified 80 replicate columns in the prepared records, positive full weights and valid weight support; total estimated population 730,263. Overall estimate 0.3643 with SDR SE 0.00878. Weight concentration statistic 3,859 is not a complete design-effective sample size. Age 25–44: 39.5% (36.6–42.4); 45–64: 35.9% (33.3–38.5); 65+: 33.5% (30.7–36.3). Intervals are separate marginal 95% intervals; no joint contrast test was fitted.

![Observed study results and evaluation evidence. Original aggregate figure from the portfolio analysis.](/assets/survey-weighting/evaluation.png)

## Sensitivity analysis

Unweighted 38.6% versus weighted 36.4% demonstrates the importance of weighting but is not an alternative design-valid estimator. Domain restriction and replicate variance are recomputed per age group. No trimming, alternative nonresponse model or comparison to published table was executed.

## Discussion and conclusion

The design-based estimate answers the defined 2023 PUMS question with reproducible uncertainty; it is not a census enumeration or a causal effect of age.

## References

1. U.S. Census Bureau (2023). ACS 1-year Delaware person PUMS [Dataset]. [Source](https://www2.census.gov/programs-surveys/acs/data/pums/2023/1-Year/csv_pde.zip)
2. U.S. Census Bureau (2024). ACS and PRCS Design and Methodology, chapter 12: Variance Estimation. [Source](https://www2.census.gov/programs-surveys/acs/methodology/design_and_methodology/2024/acs_design_methodology_report_2024.pdf#page=216)
3. Fay, R. E., & Train, G. F. (1995). Aspects of survey and model-based postcensal estimation of income and poverty characteristics for states and counties. Proceedings of the American Statistical Association, Survey Research Methods Section. [Source](https://www.census.gov/library/working-papers/1995/demo/fay-01.html)

**Numerical evidence:** [Portfolio case study](https://dela-ek.github.io/projects/survey-weighting.html) with public aggregate results, source-data links and scope. The implementation itself remains in the private source repository.
