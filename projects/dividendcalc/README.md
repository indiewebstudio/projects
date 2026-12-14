# DividendCalc.org

DividendCalc.org focuses on dividend income and related financial arithmetic. It combines manually entered calculators with stock/ETF tools that read a site data snapshot, plus a browser-local portfolio tracker and explanatory investing content.

[Official website](https://dividendcalc.org/) · [Product directory](../../README.md)

Reviewed 2026-12-14 from local source. **Live deployment and end-to-end operation have not been verified.**

## Start with income, then add complexity

Use the basic dividend calculator when you already have an assumed portfolio value and yield. For an illustration, 10,000 at 4% corresponds to 400 per year, or an arithmetic average of about 33.33 per month before taxes and fees. Actual payment dates may be uneven.

Use DRIP when you want to examine reinvestment assumptions rather than just current income. Read the growth assumptions before comparing scenarios.

## Manual calculators and market tools use different inputs

Manual calculators use the numbers you enter. The stock/ETF tools load a site snapshot that includes prices and historical dividends. A label describing daily refresh is not proof that the current deployment has completed that refresh; inspect the snapshot date when using those tools.

In the tracker, enter shares and optionally average cost. The source derives value, trailing income and concentration from the snapshot and stores your holdings in this browser.

## Moving a portfolio between browsers

The tracker supports CSV with ticker and shares plus optional avg_cost. Review skipped or unsupported tickers after import and export a copy before clearing site storage.

**Does this tracker connect to my broker?** The reviewed workflow uses manually entered or CSV-imported holdings.

**Is yield on cost the same as current yield?** No. They use different denominators: original cost versus current market value. Both rely on the dividend measure used by the particular tool.

## Capabilities in the reviewed source

- Dividend income, yield, growth, payout and reinvestment calculations.
- Additional return, inflation, fees, savings, property and business arithmetic tools.
- Stock/ETF screening, comparison, calendar and goal planning using a site snapshot.
- Portfolio holdings stored in browser local storage with CSV import/export.

## Tool directory

These URLs are defined by the reviewed source; they have not been HTTP checked. Entries describe implemented pages, not a guarantee of deployed availability.

### Calculators

| Tool | Purpose |
| --- | --- |
| [Break Even Calculator](https://dividendcalc.org/calculators/break-even-calculator/) | Calculate the exact point where your total revenue equals your total costs. Determine the minimum sales volume needed to reach profitability. |
| [CAGR Calculator](https://dividendcalc.org/calculators/cagr-calculator/) | Calculate the Compound Annual Growth Rate (CAGR) of any investment and measure its average yearly return. |
| [Compound Interest Calculator](https://dividendcalc.org/calculators/compound-interest-calculator/) | Calculate compound interest and see how your investment grows over time with monthly contributions, interest rate, and compounding frequency. |
| [Dividend Calculator](https://dividendcalc.org/calculators/dividend-calculator/) | Free dividend calculator: enter your investment and yield to see yearly and monthly dividend income, a growth chart and the portfolio size you need. |
| [Dividend Goal Path Calculator](https://dividendcalc.org/calculators/dividend-goal-path-calculator/) | See how long it takes to reach a monthly dividend income goal, your income at 5, 10 and 20 years, and the contribution needed to get there sooner. |
| [Dividend Growth Calculator](https://dividendcalc.org/calculators/dividend-growth-calculator/) | Estimate how your dividend income grows over time with yield and growth rate. |
| [Dividend Payout Ratio Calculator](https://dividendcalc.org/calculators/dividend-payout-calculator/) | Calculate a company's dividend payout ratio from per-share figures or totals, with dividend cover, retained earnings and a plain-English reading. |
| [Dividend Portfolio Income Calculator](https://dividendcalc.org/calculators/dividend-portfolio-income-calculator/) | Add your holdings with their yield and amount to see yearly and monthly dividend income, average yield and how much of your living costs it covers. |
| [Dividend Tax Calculator](https://dividendcalc.org/calculators/dividend-tax-calculator/) | Estimate the tax on your dividend income and the after-tax yield at the tax rate you enter, including foreign withholding, with a table of other rates. |
| [Dividend Yield Calculator](https://dividendcalc.org/calculators/dividend-yield-calculator/) | Free dividend yield calculator: divide the annual dividend by the share price to see the yield, plus a quick guide to what counts as a good or risky yield. |
| [DRIP Calculator (Dividend Reinvestment)](https://dividendcalc.org/calculators/drip-calculator/) | See how reinvesting dividends grows your portfolio and income. Free DRIP calculator with charts, a monthly income estimate and a portfolio goal planner. |
| [Fee Impact Calculator](https://dividendcalc.org/calculators/fee-impact-calculator/) | Use this fee impact calculator to compare investment returns with and without fees and understand how fees affect your portfolio over time. |
| [Inflation Calculator](https://dividendcalc.org/calculators/inflation-calculator/) | Use this inflation calculator to estimate the future value of your money and understand how inflation impacts your purchasing power over time. |
| [Passive Income Calculator](https://dividendcalc.org/calculators/passive-income-calculator/) | Find out how much you need to invest for the passive income you want, how much your current investments cover, and the effect of yield and taxes. |
| [Payback Period Calculator (Annual)](https://dividendcalc.org/calculators/payback-period-calculator-annual/) | Find out how long an investment takes to pay for itself. Calculate the time to recover your initial outlay from projected annual cash flows. |
| [Profit Margin Calculator](https://dividendcalc.org/calculators/profit-margin-calculator/) | Calculate gross profit margin, markup and net profit, and get a clear view of your pricing so your business stays profitable. |
| [Rental Yield Calculator](https://dividendcalc.org/calculators/rental-yield-calculator/) | Calculate gross and net rental yield on a property to compare real estate opportunities and see the annual return on your investment. |
| [Revenue per Customer Calculator (ARPU + LTV)](https://dividendcalc.org/calculators/revenue-per-customer-calculator/) | Calculate Average Revenue Per User (ARPU) and Customer Lifetime Value (LTV) in one place, and see how much each customer adds over time. |
| [ROI Calculator](https://dividendcalc.org/calculators/roi-calculator/) | Calculate the percentage return on your capital and quickly compare the profitability of different investments, assets or business ventures. |
| [Rule of 72 Calculator](https://dividendcalc.org/calculators/rule-of-72-calculator/) | Estimate how long it will take your money to double based on your annual rate of return. |
| [Savings Goal Calculator](https://dividendcalc.org/calculators/savings-goal-calculator/) | Calculate how much you need to save every month to reach your financial goal. |
| [Stock & ETF Dividend Income Calculator](https://dividendcalc.org/calculators/stock-dividend-income-calculator/) | Pick a dividend stock or ETF and see what it could pay you, using daily price, yield and dividend history, with and without reinvesting. |
| [Yield on Cost Calculator](https://dividendcalc.org/calculators/yield-on-cost-calculator/) | See the yield on cost of a dividend stock you own, compare it with the current yield and project how it grows as the dividend rises. |

### Snapshot-based portfolio tools

| Tool | Purpose |
| --- | --- |
| [Dividend screener](https://dividendcalc.org/screener/) | Filter every stock and ETF we cover by dividend yield, five-year dividend growth, years of increases and payment schedule. Data refreshed daily. |
| [Portfolio tracker](https://dividendcalc.org/portfolio-tracker/) | Track your stocks and ETFs: portfolio value, yearly dividends, yield, yield on cost and concentration. CSV import and export, no account needed. |
| [Income goal planner](https://dividendcalc.org/income-goal/) | Enter a monthly dividend goal and see how much money each stock or ETF would need at today's yield, then build a mix and open it in the calculator. |
| [Dividend calendar](https://dividendcalc.org/dividend-calendar/) | Add your stocks and ETFs and see which months they usually pay, how much you could receive each month, and where the gaps are. Free, no sign-up. |
| [Stock and ETF comparison](https://dividendcalc.org/compare-tool/) | Compare two stocks or ETFs side by side: dividend yield, growth, payment schedule and projected income for the same amount invested. Free tool. |

## Access and data processing

The reviewed public calculators and tracker are described as free and do not require accounts. No brokerage connection or trade execution is part of the documented workflow.

Calculations run in client scripts. The tracker stores entered holdings in the current browser and reads /data/market.json for prices and dividend information. This data fetch is distinct from uploading holdings. Actual hosting, analytics and third-party widget behavior are not verified by this review.

## Limitations

- Snapshot prices and dividends can be delayed or wrong; update automation was not run or verified.
- Trailing dividends are historical and can change or stop.
- The tracker is not a brokerage ledger: it does not record paid dividends, trades, tax or multi-currency accounting.
- Clearing browser data can remove saved holdings; export CSV for a portable copy.
- Projections simplify returns and payment timing and are not forecasts.

## Official references

- [Official website](https://dividendcalc.org/)
- [Calculators](https://dividendcalc.org/calculators/)
- [Explore tools](https://dividendcalc.org/explore/)
- [Portfolio tracker](https://dividendcalc.org/portfolio-tracker/)
- [Privacy](https://dividendcalc.org/privacy-policy/)

## Review evidence

- Repository `dividend-site`, revision `59f547c8945555d58e6b25a04166f8c0c8c15842`: `content/calculators/dividend-calculator.md`, `content/calculators/drip-calculator.md`, `content/portfolio-tracker.md`, `content/income-goal.md`, `content/privacy-policy.html`, `static/js/dividend.js`, `static/js/market.js`, `static/js/market-tracker.js`, `hugo.toml`.

Hugo content front matter supplies calculator names and routes. Current client scripts establish local holdings storage and a same-site market snapshot. Snapshot update schedules and current market figures are not certified by the presence of the source files.
