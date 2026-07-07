# Energy Risk Modeling Sprint

I built this repo as a short Python study sprint for energy pricing and risk modeling topics.

The goal is to practice the basics behind:

- pandas data prep
- PnL calculations
- VaR and Expected Shortfall
- stress testing
- Monte Carlo simulation
- PaR and GMaR
- basic derivative payoffs
- simple pricing-library structure
- matplotlib visuals for risk distributions, simulations, stress scenarios, and payoff diagrams

The repo uses synthetic data only. It is meant for learning and interview prep, not production risk reporting.

The main thing I wanted to practice was not just the formulas, but where the inputs come from. For example, before calculating VaR, I need to know how to build the PnL series, convert it to losses, choose a confidence level, and calculate the percentile in Python.

## Why I Built This

I wanted a focused way to review the calculations behind market risk and pricing work in energy markets. A lot of examples jump straight into formulas, but I wanted to slow down and practice the steps that come before the formula: building returns, calculating PnL, converting PnL to losses, getting volatility, pulling z-scores, creating stress scenarios, and turning simulated outcomes into risk metrics.

This repo is intentionally narrow. It is not trying to cover all of quantitative finance. I kept it focused on the calculations and Python mechanics I wanted to practice for energy market risk and pricing roles.

## What Is Included

- four day guides in `docs/`
- lesson notebooks with guided exercises
- harder practice notebooks
- a final mock exam notebook
- a dedicated Monte Carlo visual workshop notebook
- a short note on how I use the notebooks
- a method breakdown quick reference in `docs/method_breakdowns.md`

## Study Order

1. Start with [docs/README.md](docs/README.md).
2. Open [notebooks/00_sprint_index.ipynb](notebooks/00_sprint_index.ipynb).
3. Work through Day 1 and Day 2 in order: lesson notebook first, then the matching practice notebook.
4. On Day 3, work through [notebooks/03_day3_lesson.ipynb](notebooks/03_day3_lesson.ipynb), then [notebooks/03a_monte_carlo_visual_workshop.ipynb](notebooks/03a_monte_carlo_visual_workshop.ipynb), then [notebooks/03_day3_practice.ipynb](notebooks/03_day3_practice.ipynb).
5. Finish Day 4 the same way: lesson notebook first, then the matching practice notebook.
6. Finish with [notebooks/07_final_mock_exam.ipynb](notebooks/07_final_mock_exam.ipynb).

## Repo Structure

- `README.md`
  Main repo overview
- `docs/`
  Day guides, cheat sheet, and study notes
- `notebooks/`
  Lesson notebooks, practice notebooks, and the final mock exam

## How to Run It

1. Open the notebooks in Jupyter or VS Code.
2. Run the cells in order.
3. Fill in the blanks before looking at any solution notes.
4. Use the assert checks to verify your work.
5. Try to explain each number in plain English before moving on.

## Notes on Synthetic Data

Everything here uses synthetic data and simplified examples. That keeps the focus on the mechanics: inputs, calculations, and explanation.

## What I Practiced

- tracing each formula back to raw or derived inputs
- writing small pandas transformations cleanly
- calculating loss-based risk metrics
- handling sign conventions
- building simple stress scenarios
- using basic simulation logic for Monte Carlo, PaR, and GMaR
- writing small payoff functions and thinking about how they fit into a pricing library
- building simple matplotlib charts to inspect simulations and risk results
- learning the pandas, numpy, scipy, and matplotlib methods behind the calculations, not just copying the formulas

## Disclaimer

This repo uses synthetic data and simplified examples. It is meant for study, interview prep, and personal learning. It is not intended for production risk reporting, trading decisions, or official valuation work.

