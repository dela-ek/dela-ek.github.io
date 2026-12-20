# Chapter 7. Exploratory Wholesale Customer Segmentation with Resampling Stability

## Abstract

K-means on six log-transformed standardized spending features selects two groups by validation silhouette. A held-out silhouette of 0.265 exceeds a median-spend benchmark of 0.157, while 30 training bootstrap fits give mean adjusted Rand agreement 0.884. Moderate geometric separation and stability do not imply true customer types or business impact.

## Research questions

Can customer spending patterns support interpretable and stable descriptive groups beyond a total-spend median split? Which cluster count generalizes in held-out geometric separation?

## Data and study scope

The UCI Wholesale Customers dataset [1] records expenditure across six categories for 440 customers. Use 264 train, 88 validation and 88 test customers. Channel and region are excluded to preserve an expenditure-only feature model.

## Modeling and identification assumptions

- Nonnegative finite category expenditure; scaling and log transform fitted only on training.
- Euclidean distance in transformed space is a useful geometry; centroids are interpretable summaries of compact groups.
- Customer rows are the independent split and bootstrap unit. There is no assumption of known true classes or normally distributed cluster populations.

## Mathematical formulation and model development

### Feature geometry and clustering objective

The analytical sample comprises 440 UCI wholesale customers. For customer $i$, let $x_{ij}\ge0$ denote annual spending in category $j$ (fresh, milk, grocery, frozen, detergents/paper or delicatessen). Channel and region are excluded from predictors. The training-fitted transform reduces right skew and prevents large-scale categories from dominating Euclidean distance:

$$z_{ij}=\frac{\log(1+x_{ij})-\mu_j}{s_j},$$

where $\mu_j$ and $s_j$ are training means and standard deviations of transformed expenditure. K-means minimizes within-cluster squared distances over centers $\mu_k^*$ and assignments $c_i$:

$$\min_{c,\mu^*}\sum_{i\in\mathrm{train}}\|z_i-\mu_{c_i}^*\|_2^2,
\qquad c_i=\arg\min_k\|z_i-\mu_k^*\|_2^2.$$

This is an exploratory unsupervised model, not a supervised customer-type classifier. Its optimization alternates nearest-center assignments and recomputing means; the implementation uses k-means initialization with 20 starts.

### Model selection and held-out separation

Random disjoint train/validation/test splits contain 264/88/88 customers (seeds 42 and 43). For $K\in\{2,3,4,5,6\}$, preprocessing and centroids are fitted on training customers; validation assigns each customer to its nearest learned center. For validation customer $i$, let $a_i$ be its mean distance to the other members of its assigned cluster and $b_i$ the smallest mean distance to an alternative assigned cluster. The silhouette is

$$s_i=\frac{b_i-a_i}{\max(a_i,b_i)},\qquad
\bar s=\frac1n\sum_i s_i.$$

Singletons receive zero silhouette. The maximum validation average selects $K=2$. The selected training fit is **not** subsequently refit on validation or test; evaluation applies the same learned preprocessing and centers to the 88 test customers.

### Resampling stability and comparison

A simple benchmark assigns customers to two groups using the training median of total raw expenditure. Compare both assignments' silhouettes in the selected transformed feature space. Thirty bootstrap samples of the training customers independently refit preprocessing and $K=2$ centroids. Each fit predicts labels for the same 88 test customers; compare to the fixed reference labels via adjusted Rand index.

For contingency counts $n_{ab}$, row totals $r_a$ and column totals $c_b$, let $A=\sum_{ab}{n_{ab}\choose2}$, $B=\sum_a{r_a\choose2}$, $C=\sum_b{c_b\choose2}$ and $N={n\choose2}$. Then

$$ARI=\frac{A-BC/N}{(B+C)/2-BC/N}.$$

Test silhouette 0.265 versus the median-spend baseline 0.157 indicates modest separation, while mean bootstrap ARI 0.884 indicates relatively stable assignments on this fixed test set. Stability is not external validation of true market segments, and no sales improvement is claimed. Training-cluster median expenditure profiles are descriptive aids; the validation and test labels do not establish canonical customer classes.

## Theoretical justification and convergence

For fixed centers, nearest-center assignment minimizes the objective over assignments. For fixed assignments, differentiation of $\sum_{i:c_i=k}\|z_i-\mu_k\|^2$ gives the group mean; replacing a center by the mean cannot increase objective. Alternating these steps therefore gives a non-increasing bounded objective, converging to a stationary partition under deterministic tie/empty-cluster conventions in exact arithmetic. It does not ensure a global optimum; 20 starts mitigate initialization dependence. Silhouette [2] is an evaluation criterion distinct from within-cluster sum of squares. The fitted run does not preserve iteration histories or prove global convergence.

## Results and diagnostic tests

Validation silhouettes for K=2, 3, 4, 5, 6 were 0.3125, 0.2517, 0.1633, 0.1439, 0.1307. Test cluster membership counts 36 and 52 indicate both groups are represented. Independent customer-level splits address overlap leakage. These results assess compactness after the chosen transformation, not whether Euclidean geometry matches true market behavior.

![Observed study results and evaluation evidence. Original aggregate figure from the portfolio analysis.](/assets/wholesale-segmentation/segmentation_evaluation.png)

## Sensitivity analysis

Test silhouette 0.2647 vs median total spend 0.1567. The 30 bootstraps yield mean ARI 0.8836 and 10th–90th percentile 0.662–1.000 with a fixed test set. Cluster-count search, alternative median-spend partition and resampling stability are distinct checks. No alternate scaling or independent-market replication has been tested.

## Discussion and conclusion

Two groups are a defensible exploratory segmentation under the chosen geometry; separation is modest and cannot substantiate validated market personas or marketing ROI.

## References

1. Cardoso, M. (2013). Wholesale customers [Dataset]. UCI Machine Learning Repository. [Source](https://doi.org/10.24432/C5030X)
2. Rousseeuw, P. J. (1987). Silhouettes: a graphical aid to the interpretation and validation of cluster analysis. Journal of Computational and Applied Mathematics, 20, 53–65. [Source](https://doi.org/10.1016/0377-0427(87)90125-7)
3. Scikit-learn. Clustering and adjusted Rand evaluation [technical documentation]. [Source](https://scikit-learn.org/stable/modules/clustering.html)

**Numerical evidence:** [Portfolio case study](https://dela-ek.github.io/projects/wholesale-segmentation.html) with public aggregate results, source-data links and scope. The implementation itself remains in the private source repository.
