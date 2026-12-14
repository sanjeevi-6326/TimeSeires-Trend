# Time-Series Trend: Monthly Sales

**Bottom line:** sales grew 12.6% year on year and peak from October to December. Forecast: Dec 2026 ₹5.37 lakh, Jan 2027 ₹4.33 lakh, Feb 2027 ₹3.69 lakh.

![Trend](trend_chart.png)

## What the data shows
- Trend: the 12-month average rises steadily.
- Seasonality: October (index 1.31), November (1.18) and December (1.14) are high; February (0.74) is lowest, partly because it has fewer days.

## Method
Daily sales are aggregated with `resample("MS")`. The trend is a 12-month rolling average. The forecast takes the same month last year and applies the last 12 months' growth.

## Why this method
In a test on the last 3 months, its error (MAPE) was 3.2%, against 19.3% for a 3-month average, which misses seasonality.

## Limitations
The data is simulated with a built-in trend and season, so real data will be harder to forecast. The test uses only 3 months. Holidays and price changes are not included.

## Recommendation
Plan stock for the October to December peak and reduce orders before February.

## What I would do differently next time
Test across several periods and compare with Holt-Winters.

## Run
`python analyse.py` (needs numpy, pandas, matplotlib)
