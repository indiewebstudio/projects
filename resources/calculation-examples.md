# Checkable growth and income arithmetic

These original examples isolate simple calculations used around the studio's finance tools. They use synthetic inputs and fixed assumptions. They are mathematical illustrations, not investment recommendations, tax calculations or predicted returns.

## Compounding without contributions

For initial capital P, nominal annual rate r, m compounding periods per year and t years:

```text
future_value = P × (1 + r / m)^(m × t)
```

This example assumes the same rate throughout, interest retained in the balance, no additional contributions, no withdrawals, no fees and no tax. Round only the final result to two decimal places.

| Inputs | Calculation | Rounded result |
| --- | --- | --- |
| P = 1,000; r = 0.05; m = 1; t = 2 | 1,000 × 1.05² | 1,102.50 |
| P = 1,000; r = 0.04; m = 4; t = 1 | 1,000 × 1.01⁴ | 1,040.60 |

Contributions require an additional timing rule. Depositing at the beginning of a period and at the end of a period produces different results; the examples here intentionally make no contribution assumption.

## Income from an assumed yield

```text
annual_income = portfolio_value × assumed_annual_yield
average_monthly_income = annual_income / 12
```

At a value of 10,000 and an assumed annual yield of 0.04, annual income is 400 and the rounded monthly average is 33.33. This is an average, not a payment calendar. Actual dividends may be irregular, change or stop. Price changes, tax and fees are outside this illustration.

## Reproduce the examples

The matching [JSON fixtures](calculation-examples.json) use decimal strings to make rounding explicit. Run `python3 scripts/check_resources.py` to recompute them with Python's decimal arithmetic. The check validates these fixtures; it does not certify every product calculator.

Related guides: [CompoundInterestCalc](../projects/compoundinterestcalc/README.md) and [DividendCalc.org](../projects/dividendcalc/README.md).

Reuse permissions await owner approval; see [licensing decisions](../docs/licensing.md).
