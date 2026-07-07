# Energy Risk Modeling Sprint

I use this file as the written guide for the notebook sprint.

If you want to practice in Jupyter, start with [`00_sprint_index.ipynb`](../notebooks/00_sprint_index.ipynb).

The notebooks are meant to be worked through, not just read. Most sections include a short example, a small coding exercise, a check, and a short explanation prompt.

## How I Use the Sprint

### Where I Get the Inputs

Before using a formula, I try to answer these questions first:

| Input type | What it means |
| --- | --- |
| Raw data | A value directly observed in market, trade, or operational data |
| Calculated from data | A derived value such as returns, volatility, or PnL |
| Assumption | A user-selected modeling choice such as confidence level or drift |
| Statistical distribution | A value pulled from a distribution, such as a z-score |
| Business logic | A rule defined by the product, desk, or risk policy |
| Chosen by the analyst | A parameter selected for analysis, simulation, or reporting |

For each formula, I want to be able to point to:

1. The formula
2. What each input means
3. Where each input comes from
4. How to calculate each input in Python
5. How to explain the logic in an interview

### Input Checklist

Each day includes an `Input Checklist` section with:

| Required input | Where it comes from | Python method |
| --- | --- | --- |

### Working Through the Steps

Before I hide anything inside a helper like `calculate_var()`, I want to be able to show:

1. The raw data
2. The intermediate columns
3. The inputs
4. The formula
5. A manual calculation on a tiny example
6. Then the reusable function

## Sprint Structure

1. [Day 1: Building Columns From Raw Data](./day1_input_building.md)
2. [Day 2: VaR, ES, and Stress Testing Inputs](./day2_var_and_stress_inputs.md)
3. [Day 3: Monte Carlo, PaR, and GMaR Inputs](./day3_monte_carlo_par_gmar.md)
4. [Day 4: Derivative Pricing Inputs](./day4_derivative_pricing_inputs.md)
5. [Input Building Cheatsheet](./input_building_cheatsheet.md)

## Notebook Track

The notebook track is split into guided lessons and harder practice notebooks.

1. [00_sprint_index.ipynb](../notebooks/00_sprint_index.ipynb)
2. [01_day1_lesson.ipynb](../notebooks/01_day1_lesson.ipynb)
3. [01_day1_practice.ipynb](../notebooks/01_day1_practice.ipynb)
4. [02_day2_lesson.ipynb](../notebooks/02_day2_lesson.ipynb)
5. [02_day2_practice.ipynb](../notebooks/02_day2_practice.ipynb)
6. [03_day3_lesson.ipynb](../notebooks/03_day3_lesson.ipynb)
7. [03a_monte_carlo_visual_workshop.ipynb](../notebooks/03a_monte_carlo_visual_workshop.ipynb)
8. [03_day3_practice.ipynb](../notebooks/03_day3_practice.ipynb)
9. [04_day4_lesson.ipynb](../notebooks/04_day4_lesson.ipynb)
10. [04_day4_practice.ipynb](../notebooks/04_day4_practice.ipynb)
11. [07_final_mock_exam.ipynb](../notebooks/07_final_mock_exam.ipynb)

## Interactive Workshops

These are smaller guided checkpoint notebooks:

1. [05_interactive_day1_workshop.ipynb](../notebooks/05_interactive_day1_workshop.ipynb)
2. [06_interactive_day2_workshop.ipynb](../notebooks/06_interactive_day2_workshop.ipynb)

## Study Notes

The notebook style notes are in [`guided_learning_design_rules.md`](./guided_learning_design_rules.md).

The quick method reference is in [Method Breakdowns](./method_breakdowns.md).

