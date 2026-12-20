# Chapter 6. Mathematical Definition and SQL Estimation of Ordered Visitor Funnels

## Abstract

An event-sequence estimator identifies first observed view, qualifying cart and subsequent purchase using fixed seven-day origin windows. Among 134,526 mature visitors, 864 complete the ordered funnel (0.642%); a separate complete eight-day cohort has 0.514% exactly-day-seven returns. The method emphasizes denominator maturity, event ordering and descriptive measurement rather than a speculative prediction model.

## Research questions

Where do distinct observed visitors leave the seven-day view-to-cart-to-purchase process? What proportion return exactly on day seven among visitors observable for eight complete days?

## Data and study scope

Use the real Retailrocket event log [1], a deterministic selected visitor subset preserving observed histories. The observations include 272,943 events and 140,758 distinct selected visitors. Timestamps are milliseconds; UTC date defines daily reporting cohorts. Event stage and origin are not inferred from invented fields.

## Modeling and identification assumptions

- Observed event logs and visitor identifiers accurately represent captured interactions; unobserved devices or missing events may violate that condition.
- Time order and inclusion windows are prespecified; first observed view is not necessarily first ever view.
- Rates are conditional on mature tracked cohorts. There is no fitted stochastic or causal model, and no assumption that the selected visitor subset is a probability sample.

## Mathematical formulation and model development

### Event-sequence definition

The unit of analysis is an observed visitor, not a click or item. Let $E_u$ be the multiset of timestamped events for visitor $u$, $D=86{,}400{,}000$ milliseconds per day and $H=\max_{u,e\in E_u}t_e$ the observation endpoint. Define the first observed product view,

$$v_u=\min\{t_e:e\in E_u,\ \operatorname{type}(e)=\text{view}\}.$$

Mature seven-day cohort $\mathcal U_7$ comprises visitors with a view and $v_u+7D\le H$. A visitor's first qualifying cart and purchase are defined in the same origin window:

$$c_u=\min\{t_e:v_u\le t_e\le v_u+7D,\ \operatorname{type}(e)=\text{cart}\},$$

$$p_u=\min\{t_e:c_u\le t_e\le v_u+7D,\ \operatorname{type}(e)=\text{transaction}\}.$$

If the cart or purchase set is empty, that stage is missing. The purchase stage requires the cart; events at equal timestamps qualify. The stages may span different items.

### SQL computation and rate estimators

Three common table expressions construct origins, qualifying carts and ordered purchases. Grouping by visitor and using left joins maintains one row for every mature origin; visitors without later events remain in the denominator. The implementation indexes visitor, event and timestamp and uses actual millisecond timestamps rather than raw row ordering. There is no model training or prediction step.

With $N_7=|\mathcal U_7|$, the cumulative rates are

$$\widehat r_{cart}=\frac{\sum_{u\in\mathcal U_7}\mathbf1\{c_u\text{ exists}\}}{N_7},
\quad
\widehat r_{purchase}=\frac{\sum_{u\in\mathcal U_7}\mathbf1\{p_u\text{ exists}\}}{N_7}.$$

Daily cohorts group qualifying origins by UTC calendar date and repeat the same calculation. These are cumulative origin-based rates, not conversion conditional on reaching the previous stage.

### Exactly day-seven return

For a separate cohort $\mathcal U_8=\{u:v_u+8D\le H\}$, define $R_u=1$ if **any** event occurs at or after $v_u+7D$ but strictly before $v_u+8D$.

$$\widehat r_{D7}=\frac1{|\mathcal U_8|}\sum_{u\in\mathcal U_8}R_u.$$

This complete-window design avoids including visitors whose outcome cannot yet be observed. There are 134,526 mature view origins, 2,878 ordered carts and 864 purchases, yielding 2.139% and 0.642% cumulative conversion. D7 return is 0.514% among 133,344 eligible visitors. These ratios describe the selected actual log, not causal effects, first-ever acquisition, or an independently sampled population. There is no synthetic checkout stage, target leakage, fitted propensity, or extrapolation.

## Theoretical justification and convergence

**Nesting proof.** A qualifying purchase is defined only when a qualifying cart exists; a qualifying cart requires a view. Thus the visitor sets satisfy $\mathcal P\subseteq\mathcal C\subseteq\mathcal U_7$ and $0\le r_{purchase}\le r_{cart}\le1$. Left joins on a single origin per visitor preserve the denominator and the SQL MIN operation selects the earliest valid stage [2]. The result is a finite deterministic aggregation, not iterative model fitting. A population convergence theorem would require a sampling framework not supplied here.

## Results and diagnostic tests

Check that recorded types are view, addtocart or transaction. Mature cohort counts nest: 134,526 viewed, 2,878 carted, 864 purchased; 0.642% is below 2.139%. D7 denominator is 133,344 because one additional full observation day is required. These checks validate logical cohort constraints; they cannot test complete capture of activity outside the log.

![Observed study results and evaluation evidence. Original aggregate figure from the portfolio analysis.](/assets/product-funnel-analytics/evaluation.png)

## Sensitivity analysis

Use contemporaneous daily cohort rate plots to show variation without selecting a new outcome window. The exact day-seven return and cumulative seven-day funnel are different estimands, not interchangeable retention definitions. Alternative window lengths, item-specific funnels and missing-event mechanisms were not rerun.

## Discussion and conclusion

The ordered measurement pipeline produces reproducible counts suitable for historical diagnosis, not causal attribution or evidence of true customer retention. Controlled online experiments provide a separate design for evaluating interventions [3]; that experimental design was not used for these descriptive counts.

## References

1. Retailrocket. E-commerce event log, public mirror [data]. [Source](https://huggingface.co/datasets/DanielKiani/RetailRocket-Recommender-Data/resolve/main/data/RetailRocket-Recommender-Data/data/events.csv)
2. SQLite. The WITH clause: ordinary common table expressions [technical documentation]. [Source](https://sqlite.org/lang_with.html)
3. Kohavi, R., Longbotham, R., Sommerfield, D., & Henne, R. M. (2009). Controlled experiments on the web: survey and practical guide. Data Mining and Knowledge Discovery, 18, 140–181. [Source](https://doi.org/10.1007/s10618-008-0114-1)

**Numerical evidence:** [Portfolio case study](https://dela-ek.github.io/projects/product-funnel-analytics.html) with public aggregate results, source-data links and scope. The implementation itself remains in the private source repository.
