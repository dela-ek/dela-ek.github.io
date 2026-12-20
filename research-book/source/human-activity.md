# Chapter 11. Multinomial Smartphone Activity Recognition with Participant-Held-Out Validation

## Abstract

A compact multinomial logistic model uses 66 prespecified sensor features to distinguish six scripted activities. Group-separated validation selects regularization and the official nine-person test produces 91.3% window accuracy and macro F1 0.914. Participant performance varies substantially, demonstrating why overlapping windows should not be randomly split as independent observations.

## Research questions

Can a compact regularized classifier recognize scripted activities for people not used in model development? How does performance vary across held-out participants?

## Data and study scope

The UCI Human Activity Recognition Using Smartphones data [1] contain 10,299 windows from 30 volunteers performing six activities. The official 21/9 subject partition is preserved; 66 mean and standard deviation features from the provided signal transformations are selected independently of labels. The original dataset paper [3] describes the acquisition protocol and an SVM benchmark. This reanalysis instead fits multinomial logistic regression to its selected feature subset; the reported accuracy is not a replication of that original benchmark.

## Modeling and identification assumptions

- Activity annotations, feature extraction and subject identifiers are taken as valid.
- Subjects in the target test cohort are unseen and disjoint; windows within subjects may be dependent.
- Softmax linear scores are a working classification specification; equal-cost macro F1 is used for selection, not evidence of class-equivalent clinical utility.

## Mathematical formulation and model development

### Multiclass formulation and feature design

The UCI smartphone activity dataset provides six mutually exclusive labels: walk, upstairs, downstairs, sit, stand and lie down. The model uses 66 prespecified motion-feature columns (published time- and frequency-domain mean and standard deviation features), not raw unobserved patient measurements. Let $z_i$ be the standardized feature vector. For class $k\in\{1,\ldots,6\}$, the multinomial logistic model uses a softmax link,

$$\eta_{ik}=b_k+w_k^Tz_i,\qquad
p_{ik}=\frac{\exp(\eta_{ik})}{\sum_{j=1}^{6}\exp(\eta_{ij})}.$$

Prediction is $\widehat y_i=\arg\max_k p_{ik}$. With class indicator $y_{ik}=\mathbf1\{y_i=k\}$, the L2-regularized objective is

$$\min_{W,b}-\sum_i\sum_{k=1}^{6}y_{ik}\log p_{ik}
+\frac1{2C}\|W\|_F^2.$$

Preprocessing is standard normalization fitted to the current training participants, and intercepts are not penalized. The compact linear decision model was chosen instead of claiming an untrained neural architecture.

### Participant-separated learning

The official train/test split separates people. Inside the official 21 training participants, group-shuffle validation (seed 42) produces 15 fitting and 6 validation participants. Candidates $C\in\{0.1,1,10\}$ are trained on the fitting people, with iteration cap 2,000. Select the value maximizing validation macro F1, then refit the whole pipeline on all 21 training participants. The winning $C=0.1$ limits coefficient magnitude. No window from any of the nine official test people is used for selection or fitting.

### Evaluation

Let $M_{jk}$ be the number of windows with actual class $j$ and predicted class $k$. From the confusion matrix,

$$\operatorname{Accuracy}=\frac{\sum_k M_{kk}}{\sum_{jk}M_{jk}},
\qquad F_{1,k}=\frac{2TP_k}{2TP_k+FP_k+FN_k},$$

$$F_{1,macro}=\frac16\sum_{k=1}^{6}F_{1,k}.$$

The 2,947 official test windows yield 91.3% accuracy and macro F1 0.914. The worst held-out participant achieves only 65.3% accuracy; that heterogeneity matters more than a pooled result alone. Window overlap causes dependence within a participant. The group split prevents overlap leakage across train and test subjects, but nine people do not establish broad population generalization or clinical performance. This is recognition of six scripted activities, distinct from the wearable freezing-of-gait project.

## Theoretical justification and convergence

Softmax negative log likelihood is convex in linear score parameters since log-sum-exp is convex; the Hessian contains categorical covariance blocks $\operatorname{diag}(p)-pp^T$ that are positive semidefinite. Positive slope penalty adds curvature; a common intercept shift leaves probabilities unchanged, so the probability solution is identifiable through an intercept convention, not all raw intercepts uniquely. Numerical optimization uses a capped solver [2]; no recorded gradient/iteration trace establishes solver tolerances. Generalization relies on participant separation rather than an independent-window convergence theorem.

## Results and diagnostic tests

Fit/validation participants 15/6; nine distinct official holdouts. Validation macro F1 for C=0.1,1,10 equals 0.9353, 0.9178, 0.9024. Final test accuracy 91.28%; macro F1 0.9141. Subject accuracy ranges from 65.3% to 99.7%, which documents heterogeneity rather than assuming identical individuals. No external participant cohort, calibrated probabilities or raw-window independence test was performed.

![Observed study results and evaluation evidence. Original aggregate figure from the portfolio analysis.](/assets/human-activity/evaluation.png)

## Sensitivity analysis

Regularization grid and participant-level performance are actual diagnostics. The published feature subset is fixed; no alternative feature subset, sensor-placement or classifier-family ablation was run. A window-level random split was not used as a misleading comparator.

## Discussion and conclusion

The result supports historical scripted-activity classification on unseen people under this protocol, but should not be extrapolated to unrestricted activity or a patient-monitoring system.

## References

1. Reyes-Ortiz, J., Anguita, D., Ghio, A., Oneto, L., & Parra, X. (2013). Human Activity Recognition Using Smartphones [Dataset]. UCI. [Source](https://doi.org/10.24432/C54S4K)
2. Scikit-learn. Multinomial logistic regression [technical documentation]. [Source](https://scikit-learn.org/stable/modules/linear_model.html)
3. Anguita, D., Ghio, A., Oneto, L., Parra, X., & Reyes-Ortiz, J. L. (2013). A public domain dataset for human activity recognition using smartphones. ESANN 2013, 437–442. [Source](https://www.esann.org/sites/default/files/proceedings/legacy/es2013-84.pdf)

**Numerical evidence:** [Portfolio case study](https://dela-ek.github.io/projects/human-activity.html) with public aggregate results, source-data links and scope. The implementation itself remains in the private source repository.
