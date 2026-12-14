import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
# Simulated daily sales, Dec 2023 to Nov 2026
rng = np.random.default_rng(3)
days = pd.date_range("2023-12-01", "2026-11-30")
season = days.month.map({1:.90,2:.85,3:.95,4:1.00,5:.95,6:.90,7:.95,8:1.05,9:1.05,10:1.30,11:1.25,12:1.15}).to_numpy()
sales = (10000 + 5*np.arange(len(days))) * season * rng.normal(1, .15, len(days))
pd.DataFrame({"date": days, "sales": sales.round()}).to_csv("daily_sales.csv", index=False)

m = pd.read_csv("daily_sales.csv", parse_dates=["date"], index_col="date").sales.resample("MS").sum()
trend = m.rolling(12).mean()
index = (m / m.rolling(12, center=True).mean()).groupby(m.index.month).mean()

def seasonal(history, h=3):
    growth = history[-12:].sum() / history[-24:-12].sum()
    return history[-12:][:h].to_numpy() * growth

train, test = m[:-3], m[-3:]
mape = lambda f: np.mean(np.abs(test.to_numpy() - f) / test.to_numpy()) * 100
a, b = mape(seasonal(train)), mape(np.repeat(train[-3:].mean(), 3))
fc = pd.Series(seasonal(m), index=pd.date_range("2026-12-01", periods=3, freq="MS"))
yoy = (m[-12:].sum() / m[-24:-12].sum() - 1) * 100
text = (f"Year-on-year growth (last 12 months): {yoy:.1f}%\n"
        f"Backtest error (MAPE): seasonal method {a:.1f}%, 3-month average {b:.1f}%\n"
        + "".join(f"Forecast {d:%b %Y}: {v/1e5:.2f} lakh\n" for d, v in fc.items())
        + "Seasonal index:\n" + index.round(2).to_string() + "\n")
print(text); open("results.txt", "w").write(text)
m.to_csv("monthly_sales.csv")

plt.figure(figsize=(12, 12))
plt.plot(m/1e5, marker="o", label="Monthly sales")
plt.plot(trend/1e5, label="12-month average (trend)")
plt.plot(pd.concat([m[-1:], fc])/1e5, "--o", label="Forecast")
plt.title("Monthly Sales Trend and 3-Month Forecast (simulated data)", fontsize=18)
plt.ylabel("Sales (₹ lakh)"); plt.grid(alpha=.3); plt.legend(fontsize=14)
plt.tight_layout(); plt.savefig("trend_chart.png", dpi=100)
