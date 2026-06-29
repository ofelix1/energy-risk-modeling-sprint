# Day 4: Derivative Pricing Inputs

Day 4 is where I practice sourcing payoff and pricing inputs for forwards, swaps, and options.

## Forward Payoff

Formula:

```python
forward_payoff = (market_price_at_settlement - contract_price) * volume * direction
```

### Where I get the inputs

- `contract_price`: raw contract term
- `market_price_at_settlement`: market data at settlement
- `volume`: raw deal term
- `direction`: business logic, such as `1` for long and `-1` for short

Python:

```python
forward_payoff = (market_price_at_settlement - contract_price) * volume * direction
```

How I would explain it: forward payoff comes from contract economics, not a statistical model.

## Swap Payoff

Formula:

```python
swap_payoff = (floating_price - fixed_price) * volume
```

### Where I get the inputs

- `fixed_price`: raw contract term
- `floating_price`: market or index settlement value
- `volume`: raw contract term
- `delivery_period`: contract schedule and business logic

Python:

```python
swap_payoff = (floating_price - fixed_price) * volume
```

How I would explain it: swaps compare a fixed contract term against a realized floating market value across a delivery period.

## Option Payoff

Formula:

```python
call_payoff = max(spot_price - strike_price, 0)
put_payoff = max(strike_price - spot_price, 0)
```

### Where I get the inputs

- `spot_price`: raw market data
- `strike_price`: raw contract term
- `premium`: quoted market option price or model output
- `volume`: deal term
- `option_type`: business logic
- `volatility`: historical estimate or implied volatility assumption
- `time_to_expiration`: calculated from calendar dates
- `risk_free_rate`: assumption or market rate input
- `simulated_terminal_price`: calculated if using Monte Carlo

Python:

```python
call_payoff = max(spot_price - strike_price, 0)
put_payoff = max(strike_price - spot_price, 0)
discount_factor = np.exp(-risk_free_rate * time_to_expiration)
```

How I would explain it: some option inputs come from the contract, some from the market, and some from the pricing model.

## Time to Expiration and Discounting

Formula:

```python
time_to_expiration = days_to_expiry / 365
discount_factor = np.exp(-risk_free_rate * time_to_expiration)
```

### Where I get the inputs

- `days_to_expiry`: calculated from calendar dates
- `risk_free_rate`: assumption or market input
- `discount_factor`: calculated from the time-value-of-money formula

Python:

```python
days_to_expiry = (expiry_date - valuation_date).days
time_to_expiration = days_to_expiry / 365
discount_factor = np.exp(-risk_free_rate * time_to_expiration)
```

How I would explain it: time is not entered by hand as a vague label. It is calculated from actual dates.

## Monte Carlo Option Price

Process:

1. Simulate terminal prices
2. Calculate payoff for each scenario
3. Average the payoff
4. Discount back to today

### Where I get the inputs

- `current_price`: latest market price
- `strike`: contract term
- `volatility`: historical or implied volatility
- `time`: calendar-derived time to maturity
- `risk_free_rate`: assumption or market input
- `num_simulations`: analyst choice
- `random_shocks`: sampled from a statistical distribution

Python:

```python
num_simulations = 10000
z = np.random.normal(size=num_simulations)
terminal_prices = current_price * np.exp(
    (risk_free_rate - 0.5 * volatility**2) * time_to_expiration
    + volatility * np.sqrt(time_to_expiration) * z
)
payoffs = np.maximum(terminal_prices - strike, 0)
option_price = np.exp(-risk_free_rate * time_to_expiration) * payoffs.mean()
```

How I would explain it: Monte Carlo option pricing separates the workflow into inputs, simulation, payoff, and discounting. Each step should be inspectable.

## Input Checklist

### Calculation: Option Payoff

| Required input | Where it comes from | Python method |
| --- | --- | --- |
| Spot price | market data | `spot_price` |
| Strike price | contract terms | `strike_price` |
| Premium | quoted price or model | `premium` |
| Volume | deal terms | `volume` |
| Option type | business logic | `"call"` or `"put"` |

### Calculation: Monte Carlo Option Price

| Required input | Where it comes from | Python method |
| --- | --- | --- |
| Current price | latest market price | `current_price` |
| Strike | contract term | `strike` |
| Volatility | historical or implied vol | `volatility` |
| Time | calendar dates | `time_to_expiration` |
| Risk-free rate | market input or assumption | `risk_free_rate` |
| Number of simulations | analyst choice | `num_simulations` |
| Random shocks | simulation engine | `np.random.normal()` |

## Practice

1. Given forward inputs, calculate forward payoff.
2. Given swap inputs, calculate swap payoff.
3. Given option inputs, calculate call and put payoff manually.
4. Given valuation and expiry dates, calculate time to expiration.
5. Given risk-free rate and time, calculate a discount factor.
6. Given option inputs, calculate a Monte Carlo option price.
7. Label which option inputs come from market data, contract terms, assumptions, and model choices.

## Tiny Manual Example

If `spot_price = 55` and `strike_price = 50` for a call:

1. `call_payoff = max(55 - 50, 0) = 5`

If `risk_free_rate = 0.04` and `time_to_expiration = 0.5`:

1. `discount_factor = exp(-0.04 * 0.5)`

Do the payoff by hand before using a pricing loop.
