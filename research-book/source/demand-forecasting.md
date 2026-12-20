# Chapter 2. Retail Sales Forecasting with Calibrated Prediction Intervals

## Abstract

This study estimates next-day observed food-category sales using a histogram gradient-boosted regression model and separately calibrated absolute-residual intervals. On 285 chronological test days, MAE is 193.3 units compared with 316.0 for seasonal naïve (38.8% lower); nominal 90% intervals cover 90.5%. Post-hoc residual and split-period diagnostics reveal additional performance detail, without implying exchangeability or a guaranteed coverage rate.

## Research questions

Can a calendar-and-lag model improve one-day-ahead forecasts over last-week observed sales? How well do independently calibrated intervals cover later observations?

## Data and study scope

Use the preselected CA_1 FOODS aggregate from the M5 sales data, 1,913 calendar days [1]. Features use observed earlier sales and known calendar indicators; the first 28 days initialize lags. No latent demand, production stockout outcomes or artificial sales labels are modeled. The original M5 competition study [5] describes the hierarchical retail series. Its multi-series competition task is distinct from this single-aggregate next-day experiment.

## Modeling and identification assumptions

- Forecast-date calendar variables and past observed transactions are available at the prediction origin. Order and window boundaries are valid.
- Squared error is a useful training loss and MAE is the preselected evaluation metric. Model complexity chosen on validation is fixed thereafter.
- A distribution-free split-conformal guarantee would require exchangeability of calibration and test scores [3]. Time series dependence prevents asserting that condition here.
- The aggregate observed sales need not equal unconstrained demand; generalization beyond one store/category is untested.

## Mathematical formulation and model development

### Prediction target and feature construction

Let $y_t$ be observed daily unit sales for the preselected California store and food-category aggregate. This is a rolling one-day-ahead regression, with information available before or on the forecast date:

$$x_t=(y_{t-1},y_{t-7},y_{t-14},y_{t-28},\bar y_{t-1:t-7},e_t,d_t,m_t,s_t),$$

where $\bar y_{t-1:t-7}=\frac{1}{7}\sum_{j=1}^{7} y_{t-j}$, and the remaining variables are the event indicator, day of week, month and SNAP calendar indicator. The rolling mean excludes $y_t$; 28 initial observations are removed. The benchmark is the seasonal-naïve prediction $\widehat y_t^{(0)}=y_{t-7}$.

### Model development and fitting

A histogram-based gradient-boosted regression tree model represents the regression function as an additive ensemble:

$$F_M(x)=F_0+\eta\sum_{m=1}^{M}h_m(x),\qquad
L(F)=\frac12\sum_i(y_i-F(x_i))^2.$$

Here $F_0$ is the initial constant prediction, $h_m$ is a regression tree fitted to the negative loss gradient using binned feature values, and shrinkage $\eta=0.07$ controls each update. The implementation uses at most 120 boosting iterations, leaf-value L2 regularization 10, and candidates with 7 or 15 maximum leaves. Squared-error training and absolute-error model selection are deliberately distinguished. Candidate complexity is selected by minimum validation MAE; 7 leaves won. The selected configuration is refitted on train plus validation, and negative test forecasts are clipped at zero.

### Calibration and chronological validation

The 1,885 available feature rows are divided chronologically into 1,200 training, 200 validation, 200 calibration and 285 final test days. For the independent-of-fitting calibration block, absolute residuals are $r_i=|y_i-F(x_i)|$. With $n_c=200$ and nominal coverage $1-\alpha=0.90$, the implementation uses the higher empirical quantile:

$$q=\min\left(1,\frac{\lceil(n_c+1)(1-\alpha)\rceil}{n_c}\right),
\qquad R=Q^{\text{higher}}_q(r_1,\ldots,r_{n_c}).$$

$$\widehat y_t=\max(0,F(x_t)),\qquad
I_t=[\max(0,\widehat y_t-R),\widehat y_t+R].$$

The test evaluation uses $\operatorname{MAE}=n^{-1}\sum_t|y_t-\widehat y_t|$ and empirical coverage $n^{-1}\sum_t\mathbf1\{y_t\in I_t\}$. MAE is 193.3 units vs 316.0 for the baseline (38.8% lower), and coverage is 90.5%. Parameters and radius remain fixed; earlier observed test sales may enter later one-day forecasts. This is not a recursively forecast multiday horizon. Temporal dependence and inventory constraints limit the interpretation of split-conformal-style coverage and observed sales.

## Theoretical justification and convergence

Gradient boosting approximates functional gradient descent [2]. For half-squared loss, the negative derivative at current prediction is $y_i-F_{m-1}(x_i)$; the tree approximates that residual direction. A positive shrinkage step follows this direction; with exact line search it is non-increasing for training loss. The actual implementation uses histogram splits, fixed shrinkage and finite iterations, not exact global optimization. Its finite tree ensemble is well-defined, but no asymptotic convergence or recorded per-iteration loss trace is available. Under exchangeable residual scores, their held-out rank is uniform (or conservatively bounded with ties), motivating order-statistic intervals [3]; time ordering prevents invoking that proof as a guarantee.

## Results and diagnostic tests

Validation MAE for 7 and 15 leaves was 210.724 and 212.628 units. Test residual review (new and post-hoc, not tuned): mean actual-minus-prediction −18.85 units; lag-one sample autocorrelation 0.075; Ljung–Box statistic at seven lags Q = 7.934 (chi-square reference p = 0.338) [4]. The nonrejection is descriptive, not proof of independent residuals; estimated models and repeated temporal observations limit that reference.

![Observed study results and evaluation evidence. Original aggregate figure from the portfolio analysis.](/assets/demand-forecasting/evaluation.png)

## Sensitivity analysis

Calibration radius 415.424 units. Splitting the untouched test outputs into chronological halves gives observed interval coverage 92.3% and 88.8%; this post-hoc split is not used to recalibrate. Comparison of leaf candidates and seasonal baseline assesses model complexity and relative forecasting error. No alternative horizon, store or stockout adjustment was evaluated.

## Discussion and conclusion

The model improves the historical one-day benchmark and exhibits approximately nominal empirical coverage; no formal time-series coverage guarantee or general retail demand claim is justified.

## References

1. M5 competition daily sales file, public mirror; source distribution also recorded in project provenance. [Source](https://huggingface.co/datasets/kashif/M5/resolve/main/sales_train_validation.csv)
2. Friedman, J. H. (2001). Greedy function approximation: a gradient boosting machine. Annals of Statistics, 29, 1189–1232. [Source](https://doi.org/10.1214/aos/1013203451)
3. Angelopoulos, A. N., & Bates, S. (2021). A gentle introduction to conformal prediction and distribution-free uncertainty quantification. [Source](https://arxiv.org/abs/2107.07511)
4. Ljung, G. M., & Box, G. E. P. (1978). On a measure of lack of fit in time series models. Biometrika, 65, 297–303. [Source](https://doi.org/10.1093/biomet/65.2.297)
5. Makridakis, S., Spiliotis, E., & Assimakopoulos, V. (2022). M5 accuracy competition: Results, findings, and conclusions. International Journal of Forecasting, 38(4), 1346–1364. [Source](https://doi.org/10.1016/j.ijforecast.2021.11.013)

**Numerical evidence:** [Portfolio case study](https://dela-ek.github.io/projects/demand-forecasting.html) with public aggregate results, source-data links and scope. The implementation itself remains in the private source repository.
