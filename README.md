The average interest rate on a new home loan in the euro area was 3.7% in October 2026, almost three times the rate of early 2022. The average hides a wide spread: about 4.5% in the Baltic states, 4.3% in Germany, 3% in Spain and under 2% in Malta. This dataset gives the average interest rate on new home loans for the euro area and each of its 21 members, by month since January 2003 or when a country's figures begin. Fees come on top.

Updated monthly, about a month after each month ends (see Upkeep).

## What stands out

- **Germany has passed its 2023 peak.** New home loans there reached 4.3% in October 2026, the highest since 2009. It is the only country where the rate is now above its 2023 high, though only just: 4.26% against 4.22%.
- **Rates tripled in under two years.** The euro area average went from 1.3% in January 2022 to 4% in November 2023. On a €200,000 loan over 25 years, that is about €1,060 a month instead of €780, by our own sums and before fees.
- **Malta barely moved.** Its average rate was 1.6% in January 2022 and has not gone above 2.4% since. It has had the lowest rate in the euro area since March 2023, but not the lowest cost once fees are added (see Caveats).
- **Finland usually has the lowest rate, but not since May 2022.** It had the lowest rate in almost two-thirds of the months since 2003, including the record low of 0.7% in April 2021. By October 2023 it was at 4.4%. Nearly all new Finnish home loans have a rate that can change within a year.

## Data

`data/monthly.csv` has one row per country and month:

- `month`: month (YYYY-MM).
- `country`, `country_code`: country name and two-letter code. `Euro area` (code `U2`) is the average of all members, so leave it out when adding or averaging countries.
- `rate`: average interest rate on new home loans agreed that month, % a year.

`data/wide.csv` has the same rates with one column per country, ready for a chart or spreadsheet.

`data/latest.csv` has one row per country: the newest rate, the rate a year earlier, the record low and high, and the year it adopted the euro.

## Caveats

- **Fixed and floating loans are averaged together.** In Finland and the Baltic states almost all new loans have rates that can change within a year, so the average moves sooner when interest rates do. In France and Slovenia almost none do. The ECB publishes the [share by country](https://data.ecb.europa.eu/data/datasets/RAI).
- **"New" includes renegotiated loans.** A borrower who agrees new terms on an old mortgage counts.
- **Fees change the picture.** These are interest rates without charges. The ECB also publishes an [all-in rate](https://data.ecb.europa.eu/data/datasets/MIR) that includes them. In October 2026 it was 3.0% in Malta, 4.3% in Germany and 5.4% in Portugal, the highest of all, where the interest rate alone was 3.2%.
- **Members change.** The euro area average covers whoever had joined by that month: Croatia comes in from 2023 and Bulgaria from 2026. Most later members start when they joined, though Estonia, Slovenia and Slovakia start earlier. No country has a gap after its first month.

## Source and licence

Source: European Central Bank, [bank interest rate statistics](https://data.ecb.europa.eu/data/datasets/MIR) (dataset MIR), cost of borrowing for households for house purchase, series `MIR.M.<country>.B.A2C.AM.R.A.2250.EUR.N`, retrieved 23 December 2026. This is the figure in the headline of the ECB's [monthly press release](https://www.ecb.europa.eu/press/stats/mfi/html/ecb.mir2612~27f1addf40.en.html). It averages loans of every fixation period, weighted by lending over 24 months to smooth out jumps. The ECB's plain monthly average is usually within 0.1 points but has gaps for smaller countries. The file as downloaded is in [`archive/`](https://github.com/datasets/euro-area-mortgage-rates/tree/main/archive).

Licence: the figures are free to reuse with credit, under the ECB's own terms rather than a Creative Commons licence. The [ECB's policy](https://www.ecb.europa.eu/stats/ecb_statistics/governance_and_quality_framework/html/usage_policy.en.html) says: "All publicly available ESCB statistics may be reused free of charge on the condition that the source is quoted (e.g. “Source: ECB statistics.”) and that the statistics (including metadata) are not modified." The rates here are exactly as published. Country names, layout and the low, high and year-earlier columns are by DataHub, and only that work is offered under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/euro-area-mortgage-rates/blob/main/.github/workflows/update.yml) downloads the series on the 9th and 19th of each month and also picks up revisions. The build stops if the columns change, a country drops out or a new one joins, or the euro area average has a gap. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only).
