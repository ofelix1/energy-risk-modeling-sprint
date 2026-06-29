# Day 2: VaR, Expected Shortfall, and Stress Testing Inputs

Day 2 is where I practice building the inputs behind historical VaR, parametric VaR, portfolio VaR, Expected Shortfall, and stress testing.

## Historical VaR

Formula using losses:

```python
var_95 = np.percentile(losses, 95)
```

### Where I get the inputs

- `losses`: calculated from PnL using `losses = -pnl`
- `pnl`: calculated from positions and price changes
- `confidence_level`: analyst assumption, usually `0.95` or `0.99`
- `percentile cutoff`: derived from confidence level

Python:

```python
df["price_change"] = df["price"].diff()
df["pnl"] = df["position"] * df["price_change"]
losses = -df["pnl"].dropna()

confidence_level = 0.95
var_95 = np.percentile(losses, 95)

confidence_level = 0.99
var_99 = np.percentile(losses, 99)
```

How I would explain it: 95% historical VaR on a loss series means the 95th percentile of losses. If you use PnL instead, you usually look at the 5th percentile because the sign flips.

## Parametric VaR

Formula:

```python
parametric_var = z_score * volatility * portfolio_value * np.sqrt(time_horizon)
```

### Where I get the inputs

- `portfolio_value`: raw exposure, mark-to-market, or notional assumption
- `volatility`: calculated from returns with `.std()`
- `confidence_level`: analyst assumption
- `z_score`: comes from the standard normal distribution
- `time_horizon`: business policy or analyst choice

Python:

```python
from scipy.stats import norm
import numpy as np

returns = df["price"].pct_change().dropna()
volatility = returns.std()

confidence_level = 0.95
z_score = norm.ppf(confidence_level)

portfolio_value = 1_000_000
time_horizon = 1

parametric_var = z_score * volatility * portfolio_value * np.sqrt(time_horizon)
```

Notes I need to remember:

- A z-score is the number of standard deviations linked to a confidence level.
- `norm.ppf(0.95)` returns the point where 95% of the standard normal distribution is below that value.
- 95% one-tailed VaR uses about `1.645`.
- 99% one-tailed VaR uses about `2.326`.
- Do not hardcode z-scores before the learner understands where they come from.

Python for z-scores:

```python
from scipy.stats import norm

confidence_level = 0.95
z_score_95 = norm.ppf(confidence_level)

confidence_level = 0.99
z_score_99 = norm.ppf(confidence_level)
```

How I would explain it: parametric VaR converts observed return volatility into a currency risk estimate using a distribution-based cutoff.

## Portfolio VaR

Formula:

```python
portfolio_variance = weights.T @ covariance_matrix @ weights
portfolio_volatility = np.sqrt(portfolio_variance)
parametric_var = z_score * portfolio_volatility * portfolio_value
```

### Where I get the inputs

- `weights`: raw portfolio exposure normalized into weights
- `covariance_matrix`: calculated from historical returns with `.cov()`
- `correlation_matrix`: calculated from historical returns with `.corr()`
- `portfolio_value`: raw mark-to-market or exposure assumption
- `confidence_level`: analyst assumption
- `z_score`: statistical distribution input

Python:

```python
asset_returns = returns_df.dropna()
correlation_matrix = asset_returns.corr()
covariance_matrix = asset_returns.cov()

weights = np.array([0.5, 0.3, 0.2])
portfolio_value = 5_000_000
z_score = norm.ppf(0.95)

portfolio_variance = weights.T @ covariance_matrix.to_numpy() @ weights
portfolio_volatility = np.sqrt(portfolio_variance)
parametric_var = z_score * portfolio_volatility * portfolio_value
```

How I would explain it: weights come from positions, covariance comes from return history, and the z-score converts volatility into a confidence-level loss estimate.

## Expected Shortfall

Formula:

```python
var_95 = np.percentile(losses, 95)
expected_shortfall_95 = losses[losses >= var_95].mean()
```

### Where I get the inputs

- `losses`: calculated from `pnl`
- `var_95`: calculated from the loss distribution
- `tail_losses`: filtered losses worse than the VaR threshold

Python:

```python
var_95 = np.percentile(losses, 95)
tail_losses = losses[losses >= var_95]
expected_shortfall_95 = tail_losses.mean()
```

How I would explain it: Expected Shortfall asks what the average bad outcome looks like once you are already beyond the VaR cutoff.

## Stress Testing

Formula examples:

```python
stressed_gas_price = gas_price * (1 + gas_shock)
stressed_power_price = power_price * (1 + power_shock)
stressed_basis = basis + basis_shock
stress_pnl = position * (stressed_price - base_price)
```

### Where I get the inputs

- `base portfolio`: raw position data
- `shock assumptions`: historical event, risk committee assumption, trader scenario, regulatory scenario, or hypothetical move
- `factor exposures`: raw or derived sensitivities
- `stressed prices`: calculated by applying shocks
- `stressed PnL`: calculated from stressed prices and position

Example shocks:

```python
gas_price_shock = 0.30
power_price_shock = -0.20
basis_shock = 5.00
congestion_shock = 10.00
load_shock = 0.10
```

Python:

```python
stressed_gas_price = gas_price * (1 + gas_price_shock)
stressed_power_price = power_price * (1 + power_price_shock)
stressed_basis = basis + basis_shock
stress_pnl = position * (stressed_power_price - base_price)
```

How I would explain it: stress testing is deliberately assumption-heavy. The user must explain whether the shock comes from history, policy, or a hypothetical scenario.

## Input Checklist

### Calculation: 95% Historical VaR

| Required input | Where it comes from | Python method |
| --- | --- | --- |
| PnL series | position times price change | `df["pnl"]` |
| Loss series | negative PnL | `losses = -df["pnl"]` |
| Confidence level | analyst assumption | `confidence = 0.95` |
| Percentile | confidence level | `np.percentile(losses, 95)` |
| VaR result | percentile of loss distribution | `var_95` |

### Calculation: Parametric VaR

| Required input | Where it comes from | Python method |
| --- | --- | --- |
| Returns | price history | `df["price"].pct_change()` |
| Volatility | standard deviation of returns | `returns.std()` |
| Confidence level | analyst assumption | `0.95` or `0.99` |
| Z-score | standard normal distribution | `norm.ppf(confidence)` |
| Portfolio value | exposure or MtM | `portfolio_value` |
| Time horizon | risk policy | `np.sqrt(days)` |

### Calculation: Portfolio VaR

| Required input | Where it comes from | Python method |
| --- | --- | --- |
| Weights | portfolio exposure | `weights` |
| Covariance matrix | historical returns | `returns_df.cov()` |
| Correlation matrix | historical returns | `returns_df.corr()` |
| Z-score | confidence level | `norm.ppf(confidence)` |
| Portfolio value | MtM or exposure assumption | `portfolio_value` |

## Practice

1. Given 10 PnL values, sort them manually and calculate 95% VaR by hand.
2. Given PnL and a sign convention, build the loss series in Python.
3. Given a 95% confidence level, calculate the z-score with `scipy.stats.norm.ppf`.
4. Given two price series, calculate returns, covariance, and correlation.
5. Given three portfolio weights and a covariance matrix, calculate portfolio volatility.
6. Given a VaR threshold, filter losses worse than VaR and compute Expected Shortfall.
7. Given a stress shock, calculate stressed price and stress PnL.

## Tiny Manual Example

If PnL values are `[-20, 10, -5, -30, 15]`:

1. Losses are `[20, -10, 5, 30, -15]` under `loss = -pnl`
2. Sort losses: `[-15, -10, 5, 20, 30]`
3. The upper tail contains the worst losses
4. Historical VaR is the chosen percentile of that loss distribution

Do the sign convention on paper before trusting the code.
