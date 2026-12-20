# Chapter 12. Chronological Item-Similarity Recommendation Using Real Retail Purchases

## Abstract

An item-based collaborative filter uses training-only binary customer/product interactions to recommend novel next-invoice items. Neighbor count is selected on an earlier validation window. Among 2,276 eligible held-out returning customers, mean Recall@10 is 4.79% compared with 2.14% for popularity. Low absolute recall, catalogue limitations and selection of returning customers constrain interpretation.

## Research questions

Does cosine similarity of co-purchases improve retrieval of novel items in the next observed basket relative to popularity? How much relevant product mass is available in the fitted catalogue?

## Data and study scope

Use Online Retail II purchases [1]; no synthetic ratings. The data contain 768,873 purchase-item rows. Construct distinct customer/item pairs in chronological fitting periods. Test users must have a fitting history of at least two distinct items and a novel product in their first observed held-out invoice.

## Modeling and identification assumptions

- Historical co-purchase geometry provides useful affinity; all training histories precede the relevant test period.
- Correct customer and item linkage; returns/cancellations and missing IDs follow the documented preparation.
- Ranking is conditional on returning users with a novel item, not all visitors or cold-start performance.
- No causal independence of purchase propensity, price, inventory or promotion is assumed.

## Mathematical formulation and model development

### Collaborative filtering from actual baskets

The unit of training data is a distinct customer-product relationship before a cutoff date. Build binary matrix $B\in\{0,1\}^{U\times I}$, with $B_{ui}=1$ if customer $u$ purchased item $i$ at least once in the fitting period. Remove items purchased by fewer than five distinct training customers. The item's column vector encodes co-purchase patterns rather than ratings or synthetic interactions.

The cosine similarity between item columns is

$$s_{ij}=\frac{B_{:i}^T B_{:j}}{\|B_{:i}\|_2\|B_{:j}\|_2},\qquad s_{ii}=0.$$

Computationally, column-normalize the sparse purchase matrix and multiply its transpose by itself. For each item $i$, preserve only its $K$ highest-similarity entries (stable ordering for ties), setting others to zero. This row-wise truncation need not remain symmetric even though the underlying cosine similarities are symmetric.

### Ranking and model selection

Let $\mathcal H_u$ be all distinct items purchased by $u$ during training. A candidate product $j$ that the customer has not purchased receives score

$$r_{uj}=\sum_{i\in\mathcal H_u\cap\mathcal I}s^{(K)}_{ij},\qquad j\notin\mathcal H_u,$$

where $\mathcal I$ is the fitted catalogue. Recommend the ten highest ranked eligible products. The popularity comparator uses $r_j^{(0)}=\sum_u B_{uj}$; previously purchased products are blocked in both rankings. The algorithm fits the similarity structure and catalogue without gradient-based parameter training.

All observed purchases before April 1, 2011 build candidate models; April–June next baskets select $K\in\{20,50\}$ by mean Recall@10. Rebuild the selected $K=20$ model using purchases before July 1. July–November purchases form the final test; each returning customer contributes only their first observed invoice in that period.

### Ranking metrics and eligible population

A customer is evaluated if their fitting history includes at least two distinct products and the first test invoice includes at least one novel product. Define novel-relevant set $\mathcal R_u$ as entire held-out invoice items not in $\mathcal H_u$ and $L_u$ as ranked recommendations. With binary relevance $h_{uk}=\mathbf1\{L_{uk}\in\mathcal R_u\}$,

$$\operatorname{Recall@10}_u=\frac{\sum_{k=1}^{10}h_{uk}}{|\mathcal R_u|},
\qquad \operatorname{Precision@10}_u=\frac{\sum_{k=1}^{10}h_{uk}}{10},$$

$$\operatorname{NDCG@10}_u=
\frac{\sum_{k=1}^{10}h_{uk}/\log_2(k+1)}
{\sum_{k=1}^{\min(10,|\mathcal R_u|)}1/\log_2(k+1)}.$$

Unavailable ranks contribute zero; novel items outside the fitted catalogue remain in recall and ideal-discount denominators. Report mean metrics over the same 2,276 eligible customers. Recall@10 is 4.79% versus 2.14% for popularity; catalogue covers 83.6% of held-out novel relevant items across evaluated baskets. The low absolute recall and conditioning on returning customers qualify the comparison. Ranking improvement is not evidence of increased sales.

## Theoretical justification and convergence

Column normalization of binary interaction matrix $B$ gives $S=\widetilde B^T\widetilde B$, with entries equal to cosine affinity; by Cauchy–Schwarz they lie in [0,1] for nonnegative columns. Zeroing the diagonal and retaining rowwise top-$K$ neighbors gives a finite similarity construction. Rankings are sums of truncated affinities [2], not a factorization solved by iteration. Computational termination follows from finite matrix multiplication and sorting; no statistical consistency of recommendation relevance follows without a behavioral model.

## Results and diagnostic tests

Validation mean Recall@10: 20 neighbors 4.825%, 50 neighbors 4.370%; choose 20. Training catalogue 3,834 items. Final item similarity Recall@10 4.793% and NDCG@10 0.0640 vs popularity 2.138% and 0.0335. Relevant-item catalogue coverage 83.6%. Excluding already seen products is applied equally to both ranking rules; these checks address leakage and attainable retrieval, not causal impact.

![Observed study results and evaluation evidence. Original aggregate figure from the portfolio analysis.](/assets/logistics-recsys/evaluation.png)

## Sensitivity analysis

Neighbor grid and popularity comparator are actually evaluated. Coverage documents an upper constraint on retrieving novel items with the chosen catalogue. No different minimum-support rule, purchase weighting, cold-start strategy or time-window robustness study was run. Conditional held-out ranking is not evidence that recommendations would have altered purchases.

## Discussion and conclusion

Item similarity improves the historical conditional retrieval benchmark, while its absolute retrieval rate and catalogue constraints warrant further research before deployment.

## References

1. UCI Machine Learning Repository. Online Retail II [Dataset]. [Source](https://doi.org/10.24432/C5CG6D)
2. Sarwar, B., Karypis, G., Konstan, J., & Riedl, J. (2001). Item-based collaborative filtering recommendation algorithms. WWW10. [Source](https://www.ra.ethz.ch/CDstore/www10/papers/519/)

**Numerical evidence:** [Portfolio case study](https://dela-ek.github.io/projects/logistics-recsys.html) with public aggregate results, source-data links and scope. The implementation itself remains in the private source repository.
