# Day 1: Building Columns From Raw Data

Day 1 is where I practice building the columns that later risk metrics depend on. Before calculating VaR or running simulations, I need to be comfortable creating price changes, returns, PnL, losses, basis, and gross margin from raw data.

## Core Data Setup

Example starting frame:

```python
import numpy as np
import pandas as pd

df = pd.DataFrame(
    {
        "date": pd.date_range("2026-01-01", periods=10, freq="D"),
        "current_price": [42, 43, 41, 45, 44, 46, 47, 45, 48, 50],
        "node_price": [55, 56, 54, 58, 59, 60, 62, 61, 64, 65],
        "hub_price": [50, 51, 50, 53, 54, 55, 57, 56, 58, 60],
        "position_mw": [100] * 10,
        "revenue": [800, 820, 790, 860, 845, 880, 910, 870, 930, 960],
        "cost": [500, 510, 505, 520, 530, 540, 550, 545, 560, 570],
        "hedge_pnl": [10, 12, 8, 11, 9, 14, 15, 10, 13, 16],
    }
)
```

## Formula: Price Change

Formula:

```python
price_change = current_price - previous_price
```

### Where I get the inputs

- `current_price`: raw market data
- `previous_price`: calculated from raw market data using `.shift(1)`
- `price_change`: calculated from data

Python:

```python
df["previous_price"] = df["current_price"].shift(1)
df["price_change"] = df["current_price"] - df["previous_price"]
```

How I would explain it: price change is not a raw field. You create it by aligning each price with the prior observation.

## Formula: Return

Formula:

```python
return_value = current_price / previous_price - 1
```

### Where I get the inputs

- `current_price`: raw data
- `previous_price`: calculated with `.shift()`
- `return_value`: calculated from data

Python:

```python
df["return"] = df["current_price"].pct_change()
```

How I would explain it: simple return measures percentage change from one observation to the next.

## Formula: Log Return

Formula:

```python
log_return = ln(current_price / previous_price)
```

### Where I get the inputs

- `current_price`: raw data
- `previous_price`: calculated with `.shift()`
- `log_return`: calculated from data with `np.log()`

Python:

```python
df["log_return"] = np.log(df["current_price"] / df["current_price"].shift(1))
```

How I would explain it: log returns are useful because they add across time more cleanly than simple returns.

## Formula: PnL

Formula:

```python
pnl = position_mw * price_change
```

### Where I get the inputs

- `position_mw`: raw trade or exposure data
- `price_change`: calculated from market data
- `pnl`: calculated from data and business exposure

Python:

```python
df["pnl"] = df["position_mw"] * df["price_change"]
```

How I would explain it: PnL links market movement to exposure. No exposure means no PnL from the move.

## Formula: Gross Margin

Formula:

```python
gross_margin = revenue - cost + hedge_pnl
```

### Where I get the inputs

- `revenue`: raw operational or trading data
- `cost`: raw operational or fuel cost data
- `hedge_pnl`: raw hedge result or separately calculated hedge PnL
- `gross_margin`: calculated from business logic

Python:

```python
df["gross_margin"] = df["revenue"] - df["cost"] + df["hedge_pnl"]
```

How I would explain it: gross margin is a business metric, not just a market statistic. It combines commercial inflows, costs, and hedge effects.

## Formula: Basis

Formula:

```python
basis = node_price - hub_price
```

### Where I get the inputs

- `node_price`: raw nodal market data
- `hub_price`: raw hub market data
- `basis`: calculated spread

Python:

```python
df["basis"] = df["node_price"] - df["hub_price"]
```

How I would explain it: basis measures location spread and is often a direct driver of congestion or basis risk.

## Formula: Congestion

Formula:

```python
congestion = node_price - hub_price
```

or a desk-specific synthetic congestion component.

### Where I get the inputs

- `node_price`: raw market data
- `hub_price`: raw market data
- `congestion`: calculated spread or business-defined synthetic factor

Python:

```python
df["congestion"] = df["node_price"] - df["hub_price"]
```

How I would explain it: sometimes congestion equals the nodal minus hub spread; sometimes desks split basis into multiple components using internal logic.

## Formula: Loss and VaR Breach

Formula:

```python
loss = -pnl
breach = loss > var_threshold
```

### Where I get the inputs

- `pnl`: calculated from price movement and position
- `loss`: calculated from `pnl` using sign convention
- `var_threshold`: assumption or previously calculated risk limit
- `breach`: calculated from business logic

Python:

```python
df["loss"] = -df["pnl"]
var_threshold = 250
df["breach"] = df["loss"] > var_threshold
```

How I would explain it: the breach column is a rule-based flag. It depends on a chosen sign convention and a defined threshold.

## Pandas and NumPy Tools You Need Today

```python
df["previous_price"] = df["current_price"].shift(1)
df["price_change"] = df["current_price"].diff()
df["return"] = df["current_price"].pct_change()
df["log_return"] = np.log(df["current_price"] / df["current_price"].shift(1))
df["loss_flag"] = np.where(df["pnl"] < 0, 1, 0)

summary = df.groupby(df["date"].dt.month).agg(
    avg_return=("return", "mean"),
    vol=("return", "std"),
    pnl_sum=("pnl", "sum"),
)

df["rolling_volatility"] = df["return"].rolling(5).std()
return_mean = df["return"].mean()
return_q05 = df["return"].quantile(0.05)
```

## Input Checklist

### Calculation: Price Change

| Required input | Where it comes from | Python method |
| --- | --- | --- |
| Current price | raw market data | `df["current_price"]` |
| Previous price | prior observation | `df["current_price"].shift(1)` |
| Price change | current minus previous | `df["current_price"].diff()` |

### Calculation: PnL

| Required input | Where it comes from | Python method |
| --- | --- | --- |
| Position | exposure data | `df["position_mw"]` |
| Price change | derived from price history | `df["price_change"]` |
| PnL | position times price change | `df["position_mw"] * df["price_change"]` |

### Calculation: Gross Margin

| Required input | Where it comes from | Python method |
| --- | --- | --- |
| Revenue | business data | `df["revenue"]` |
| Cost | business data | `df["cost"]` |
| Hedge PnL | hedge result | `df["hedge_pnl"]` |
| Gross margin | business logic formula | `df["revenue"] - df["cost"] + df["hedge_pnl"]` |

## Practice

1. Given 10 prices, calculate price changes manually by subtraction and then with `.diff()`.
2. Create simple returns manually and then with `.pct_change()`.
3. Create log returns using `np.log(price / previous_price)`.
4. Build a 5-day rolling volatility column with `.rolling(5).std()`.
5. Build a basis column from node and hub prices.
6. Build a PnL column from positions and price changes.
7. Convert PnL into a loss column.
8. Build gross margin from revenue, cost, and hedge PnL.
9. Create a VaR breach column using a chosen threshold.

## Tiny Manual Example

If price moves from `42` to `43` and position is `100` MW:

1. `price_change = 43 - 42 = 1`
2. `return = 43 / 42 - 1 = 0.0238`
3. `pnl = 100 * 1 = 100`
4. `loss = -100`

That is the standard you should apply before wrapping anything in a function.
