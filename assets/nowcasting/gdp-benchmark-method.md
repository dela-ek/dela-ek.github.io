### Target transformation and information set

For quarter $t$, denote revised real GDP by $G_t$, real disposable personal income by $I_t$, unemployment rate by $U_t$, inflation by $\pi_t$ and Treasury bill rate by $r_t$. Annualized log-growth in percentage-point units is

$$y_t=400(\log G_t-\log G_{t-1}),\qquad
g_t^I=400(\log I_t-\log I_{t-1}).$$

The contemporaneous feature vector is $x_t=(g_t^I,U_t-U_{t-1},\pi_t,r_t,y_{t-1})$. First differences and a lag eliminate two rows of the 203-quarter source. The baseline is $\widehat y_t^{(0)}=y_{t-1}$. Current-quarter predictors are assumed available; revised GDP data and omitted release lags make this retrospective rather than operational real-time nowcasting.

### Ridge estimation

Small sample size and correlated macro predictors motivate a regularized linear model using standardized features. At forecast origin $t$, fit scaling and coefficients only on historical rows $s<t$. The fitted objective is

$$\min_{b,\beta}\sum_{s<t}(y_s-b-\beta^Tz_s)^2+\lambda\|\beta\|_2^2.$$

The intercept is unpenalized. For centered response $y_c$ and standardized training design $Z$, the coefficient representation is

$$\widehat\beta_\lambda=(Z^TZ+\lambda I)^{-1}Z^Ty_c,
\qquad \widehat y_t=\widehat b+\widehat\beta_\lambda^T z_t.$$

This is an explanatory representation of the fitted ridge estimator; the library computes the regularized solution numerically. The fit imposes shrinkage, not a structural macroeconomic model.

### Expanding-window development

The earliest 100 transformed quarters provide the first fitting window. For each candidate $\lambda\in\{0.1,1,10,100\}$, predict the next 50 validation quarters sequentially, expanding the historical fitting window by one observed target at each origin. Choose minimum validation MAE, yielding $\lambda=100$. Preserve this hyperparameter through the final 51 test quarters (1997Q1–2009Q3). At each test origin, scaling and coefficients are refitted using only previous chronological rows, including earlier observed test quarters, never the current target.

For test horizon $\mathcal T$,

$$\operatorname{MAE}=\frac1{|\mathcal T|}\sum_{t\in\mathcal T}|y_t-\widehat y_t|,
\quad \operatorname{RMSE}=\sqrt{\frac1{|\mathcal T|}\sum_{t\in\mathcal T}(y_t-\widehat y_t)^2}.$$

Test MAE is 1.738 annualized percentage points versus lag-growth baseline 2.262; test RMSE is 2.140. The saved final fitted estimator on all transformed observations is for reproducible delivery, distinct from the origin-specific test fits. Later revisions may alter what was known at each historical date, so these results do not prove actual vintage-aware performance.

### Further reading

[Ridge objective and coefficient estimation](https://scikit-learn.org/stable/modules/linear_model.html).
