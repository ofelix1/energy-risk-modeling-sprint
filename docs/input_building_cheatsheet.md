# Input Building Cheatsheet

This file is my quick reference for the practical question behind every risk formula: how do I get the inputs?

## How do I get a z-score?

Use the confidence level and the standard normal distribution.

```python
from scipy.stats import norm

z_95 = norm.ppf(0.95)
z_99 = norm.ppf(0.99)
```

- Source type: statistical distribution
- Practical explanation: a z-score is the number of standard deviations linked to a confidence level
- How I would explain it: I convert the chosen confidence level into a standard normal cutoff with `norm.ppf`

## How do I get volatility?

Calculate returns, then take the standard deviation.

```python
returns = df["price"].pct_change().dropna()
volatility = returns.std()
```

- Source type: calculated from raw data
- Assumption note: annualization or de-annualization is a modeling choice

## How do I get correlation?

Use return series for multiple assets.

```python
correlation_matrix = returns_df.corr()
```

- Source type: calculated from data
- How I would explain it: correlation comes from how assets moved together historically

## How do I get covariance?

Use return series for multiple assets.

```python
covariance_matrix = returns_df.cov()
```

- Source type: calculated from data
- How I would explain it: covariance captures joint movement in scale-sensitive units

## How do I get price changes?

Subtract the previous price from the current price.

```python
df["price_change"] = df["price"].diff()
```

- Source type: calculated from raw data

## How do I get returns?

Use percentage change from one period to the next.

```python
df["return"] = df["price"].pct_change()
```

- Source type: calculated from raw data

## How do I get PnL?

Multiply exposure by price movement.

```python
df["pnl"] = df["position"] * df["price_change"]
```

- Source type: calculated from market data plus exposure data

## How do I get losses from PnL?

Pick a sign convention and invert PnL if losses should be positive.

```python
losses = -df["pnl"]
```

- Source type: calculated from PnL
- Assumption note: sign convention is business logic

## How do I get VaR from losses?

Take the percentile tied to the confidence level.

```python
var_95 = np.percentile(losses, 95)
var_99 = np.percentile(losses, 99)
```

- Source type: calculated from the loss distribution plus an analyst-chosen confidence level

## How do I get Expected Shortfall?

Calculate VaR first, then average the losses worse than VaR.

```python
var_95 = np.percentile(losses, 95)
expected_shortfall_95 = losses[losses >= var_95].mean()
```

- Source type: calculated from the loss distribution

## How do I build a stress scenario?

Start with base values, then apply assumed shocks.

```python
stressed_price = base_price * (1 + price_shock)
stress_pnl = position * (stressed_price - base_price)
```

- Source type: base data plus analyst, trader, committee, or regulatory assumptions

## How do I get Monte Carlo inputs?

Collect the latest price, estimated statistics, and simulation settings.

```python
starting_price = price.iloc[-1]
returns = price.pct_change().dropna()
volatility = returns.std()
drift = returns.mean()
correlation = returns_df.corr()
num_sims = 10000
steps = 30
np.random.seed(42)
```

- `starting_price`: raw data
- `volatility`, `drift`, `correlation`: calculated from data
- `num_sims`, `steps`, `seed`: chosen by the analyst
- `distribution assumption`: model choice

## How do I get PaR?

Build a profit distribution, calculate expected profit, then measure downside.

```python
profit_scenarios = revenue_scenarios - cost_scenarios + hedge_pnl
expected_profit = profit_scenarios.mean()
downside_profit = np.percentile(profit_scenarios, 5)
par_95 = expected_profit - downside_profit
```

- Source type: simulated business outcomes plus a chosen confidence level

## How do I get GMaR?

Build gross margin scenarios and measure downside from expected margin.

```python
gross_margin = revenue_scenarios - cost_scenarios + hedge_pnl
expected_margin = gross_margin.mean()
downside_margin = np.percentile(gross_margin, 5)
gmar_95 = expected_margin - downside_margin
```

- Source type: simulated or scenario-based business outcomes

## How do I get option payoff inputs?

Pull some inputs from the contract, some from the market, and some from assumptions.

```python
call_payoff = max(spot_price - strike_price, 0)
put_payoff = max(strike_price - spot_price, 0)
time_to_expiration = (expiry_date - valuation_date).days / 365
discount_factor = np.exp(-risk_free_rate * time_to_expiration)
```

- `spot_price`: market data
- `strike_price`: contract term
- `premium`: quote or model output
- `volatility`: historical or implied vol
- `risk_free_rate`: assumption or market input
- `time_to_expiration`: calculated from dates

## How do I know which inputs are assumptions?

Use this test: if the value is not directly observed in raw data and not mechanically derived from raw data, it is probably an assumption or model choice.

Common assumptions:

- confidence level
- time horizon
- drift
- risk-free rate
- number of simulations
- stress shocks
- distribution family
- price process choice

## Input Interview Template

This is the answer format I want to be comfortable using in interviews:

1. Here is the formula.
2. Here is what each input means.
3. Here is which input comes from raw data.
4. Here is which input is derived from data.
5. Here is which input is an assumption.
6. Here is how I calculate each input in Python.
7. Here is the final result and its interpretation.


## Matplotlib Visual Checks

I use these quick plots to inspect the simulation or pricing step before trusting the final number.

### Line Plot

```python
plt.figure(figsize=(8, 4))
plt.plot(df["date"], df["price"])
plt.title("Price History")
plt.xlabel("Date")
plt.ylabel("Price")
plt.grid(True)
plt.show()
```

### Histogram

```python
plt.figure(figsize=(8, 4))
plt.hist(simulated_losses, bins=30)
plt.title("Loss Distribution")
plt.xlabel("Loss")
plt.ylabel("Frequency")
plt.grid(True)
plt.show()
```

### Scatterplot

```python
plt.figure(figsize=(6, 6))
plt.scatter(correlated_shocks[:, 0], correlated_shocks[:, 1], alpha=0.4)
plt.title("Correlated Shocks")
plt.xlabel("Power Shock")
plt.ylabel("Gas Shock")
plt.grid(True)
plt.show()
```

### Vertical VaR Line

```python
plt.axvline(mc_var_95, linestyle="--", label=f"95% VaR: {mc_var_95:,.0f}")
```

### Fan Chart

```python
p5 = np.percentile(price_paths, 5, axis=1)
p50 = np.percentile(price_paths, 50, axis=1)
p95 = np.percentile(price_paths, 95, axis=1)

plt.figure(figsize=(9, 5))
plt.fill_between(range(len(p5)), p5, p95, alpha=0.2)
plt.plot(p50)
plt.title("Price Path Fan Chart")
plt.xlabel("Step")
plt.ylabel("Price")
plt.grid(True)
plt.show()
```

### Payoff Diagram

```python
spot_grid = np.linspace(20, 100, 100)
call_values = np.maximum(spot_grid - strike_price, 0)

plt.figure(figsize=(8, 4))
plt.plot(spot_grid, call_values)
plt.title("Call Payoff Diagram")
plt.xlabel("Spot Price")
plt.ylabel("Payoff")
plt.grid(True)
plt.show()
```

This visual helps me see whether the distribution or payoff shape matches the calculation I think I wrote. If the chart looks strange, I know to check the variable, the sign, or the array shape before I trust the output.
