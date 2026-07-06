# Day 3: Monte Carlo, PaR, and GMaR Inputs

Day 3 is where I practice the simulation inputs. Before generating random numbers, I want to know what each parameter means and where it came from.

## Monte Carlo Simulation Inputs

Key inputs:

- starting price
- volatility
- drift or mean return
- number of simulations
- number of time steps
- random seed
- correlation matrix
- distribution assumption
- price process assumption

### Where I get the inputs

- `starting_price`: latest price or forward curve observation
- `volatility`: calculated from historical returns or taken from an implied assumption
- `drift`: historical mean return, forward curve logic, or set to zero for pure risk analysis
- `num_sims`: chosen by the analyst
- `time_steps`: chosen from the risk horizon
- `random_seed`: chosen for reproducibility
- `correlation_matrix`: calculated from historical returns
- `distribution assumption`: modeling choice such as normal or t-distribution
- `price_process assumption`: modeling choice such as GBM

Python:

```python
import numpy as np

returns = prices.pct_change().dropna()
starting_price = prices.iloc[-1]
mean_returns = returns.mean()
volatility = returns.std()
correlation_matrix = returns.corr()
covariance_matrix = returns.cov()

num_sims = 10_000
steps = 30
seed = 42

np.random.seed(seed)
```

How I would explain it: simulation inputs are a mix of raw data, estimated statistics, and modeling choices. That mix must be explained clearly.

## Random Shocks and Correlation

Python:

```python
num_assets = returns.shape[1]
z = np.random.normal(size=(num_sims, num_assets))
cholesky_matrix = np.linalg.cholesky(correlation_matrix)
correlated_randoms = z @ cholesky_matrix.T
```

### Where I get the inputs

- `z`: sampled from a statistical distribution
- `correlation_matrix`: calculated from historical returns
- `cholesky_matrix`: calculated from the correlation matrix
- `correlated_randoms`: calculated simulation shocks

How I would explain it:

- random numbers create possible future outcomes
- volatility controls the width of the distribution
- correlation controls how assets move together
- more simulations create a smoother distribution but require more compute

## Monte Carlo VaR

Process:

1. Generate scenarios
2. Reprice the portfolio under each scenario
3. Calculate PnL for each scenario
4. Convert PnL to losses
5. Take a percentile of the losses

### Where I get the inputs

- `simulated_pnl_distribution`: calculated from simulated prices and exposures
- `confidence_level`: analyst assumption
- `loss_percentile`: derived from confidence level

Python:

```python
simulated_prices = starting_price * np.exp(
    (mean_returns - 0.5 * volatility**2) + volatility * np.random.normal(size=num_sims)
)
simulated_pnl = position * (simulated_prices - starting_price)
simulated_losses = -simulated_pnl
mc_var_95 = np.percentile(simulated_losses, 95)
```

How I would explain it: Monte Carlo VaR differs from historical VaR because the loss distribution is simulated instead of observed directly.

## PaR

PaR uses a profit distribution rather than a loss distribution.

### Where I get the inputs

- `simulated_revenue`: calculated from simulated prices and volume
- `simulated_cost`: calculated from fuel, operating, or dispatch assumptions
- `hedge_pnl`: raw hedge exposure or simulated hedge effect
- `expected_profit`: average of simulated profit outcomes
- `downside_profit_percentile`: lower percentile of profit outcomes

Python:

```python
profit_scenarios = simulated_revenue - simulated_cost + hedge_pnl
expected_profit = profit_scenarios.mean()
downside_profit = np.percentile(profit_scenarios, 5)
par_95 = expected_profit - downside_profit
```

How I would explain it: because profit is good when high, downside risk sits in the lower tail, not the upper tail as it does for losses.

## GMaR

Formula:

```python
expected_margin = gross_margin_scenarios.mean()
downside_margin = np.percentile(gross_margin_scenarios, 5)
gmar_95 = expected_margin - downside_margin
```

### Where I get the inputs

- `gross_margin_scenarios`: calculated as revenue minus cost plus hedge PnL
- `expected_margin`: calculated as the average scenario outcome
- `downside_margin`: calculated as a lower percentile
- `confidence_level`: analyst assumption

Python:

```python
gross_margin_scenarios = simulated_revenue - simulated_cost + hedge_pnl
expected_margin = gross_margin_scenarios.mean()
downside_margin = np.percentile(gross_margin_scenarios, 5)
gmar_95 = expected_margin - downside_margin
```

How I would explain it: for 95% GMaR, you usually look at the 5th percentile of gross margin because lower margin is the bad outcome.

## Input Checklist

### Calculation: Monte Carlo Simulation

| Required input | Where it comes from | Python method |
| --- | --- | --- |
| Starting price | latest price or forward curve | `price.iloc[-1]` |
| Volatility | historical returns | `returns.std()` |
| Drift | assumption or historical mean | `returns.mean()` |
| Random shocks | simulation engine | `np.random.normal()` |
| Correlation | historical returns | `returns.corr()` |
| Number of simulations | analyst choice | `num_sims = 10000` |
| Time steps | horizon choice | `steps = 30` |

### Calculation: GMaR

| Required input | Where it comes from | Python method |
| --- | --- | --- |
| Revenue scenarios | simulated price times volume | `price * volume` |
| Cost scenarios | simulated cost assumptions | `gas_cost + other_cost` |
| Hedge PnL | hedge position times price change | `hedge_pnl` |
| Gross margin | revenue minus cost plus hedge PnL | `gross_margin` |
| Expected margin | average of scenarios | `gross_margin.mean()` |
| Downside percentile | confidence level | `np.percentile(gross_margin, 5)` |

## Practice

1. Identify which Monte Carlo inputs come from data and which are assumptions.
2. Given a return series, calculate volatility and mean return.
3. Set a random seed and explain why reproducibility matters.
4. Given two price series, calculate the correlation matrix.
5. Generate independent random shocks with `np.random.normal()`.
6. Convert independent shocks into correlated shocks using Cholesky decomposition.
7. Given simulated profit outcomes, calculate expected profit and PaR.
8. Given simulated gross margin outcomes, calculate expected margin and GMaR.

## Tiny Manual Example

If expected gross margin is `120` and the 5th percentile gross margin is `85`:

1. `gmar_95 = 120 - 85 = 35`

That means gross margin could fall `35` below expected margin at the 95% confidence framing.


## Visual Checks I Should Make

Before trusting the final number, I want to plot the intermediate pieces too. These are the checks I use most often:

- plot historical prices before simulating
- plot returns before estimating volatility
- plot random shocks to check the distribution
- plot simulated prices to inspect possible outcomes
- plot price paths to see uncertainty over time
- plot a fan chart to show percentile bands
- plot the loss distribution before trusting VaR
- plot the gross margin distribution before trusting GMaR
- plot correlated shocks to check the correlation logic

I use these visuals to check whether the simulation is behaving roughly the way I expect. If the chart looks strange, I know to check the inputs, the sign conventions, or the shape of the arrays before I trust the result.
