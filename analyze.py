import pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import stats
M = ["Oct","Nov","Dec","Jan","Feb","Mar","Apr","May"]
d = pd.read_csv("houghton_snow_raw.csv")
d.columns = ["Winter"] + M + ["Total"]
d["Winter"] = d["Winter"].str.replace("–","-")
d["Year"] = d["Winter"].str[:4].astype(int)
d["Winter"] = [f"{y}-{(y+1)%100:02d}" for y in d.Year]
s = d[M].sum(axis=1)
d["Diff"] = (s - d.Total).round(2)
d["Complete"] = d.Total.notna() & d[["Oct","Nov","Dec","Jan","Feb","Mar","Apr"]].notna().all(axis=1)
d["Source"] = np.select([d.Year>=2022, d.Year>=2004, d.Year>=2000],
    ["Keweenaw County Online","Keweenaw Research Center","John Dee"], "Not stated")
d = d.sort_values("Year")
d.to_csv("houghton_snow_clean.csv", index=False)
print("Totals that differ from monthly sum by >0.1:")
print(d[d.Total.notna() & (d.Diff.abs()>0.1)][["Winter","Total","Diff"]].to_string(index=False))
print("Incomplete:", list(d[~d.Complete].Winter))
c = d[d.Complete]
print(c.Total.describe().round(1))
def fit(x, label):
    r = stats.linregress(x.Year, x.Total)
    print(f"{label}: n={len(x)} slope/decade={10*r.slope:.1f} r2={r.rvalue**2:.3f} p={r.pvalue:.2g}")
    return r
full = fit(c,"all")
for a,b in [(1890,1999),(1890,1929),(1930,1979),(1980,2025),(1960,2025)]:
    fit(c[c.Year.between(a,b)], f"{a}-{b}")
print(c.groupby((c.Year//10)*10).Total.agg(["count","mean"]).round(1))
print(c.groupby("Source").Total.agg(["count","mean"]).round(1))
print("Monthly means", c[M].mean().round(1).to_dict())
for m in M:
    r = stats.linregress(c.Year, c[m].fillna(0)); print(m, round(10*r.slope,2), f"{r.pvalue:.2g}")
res = c.Total - (full.intercept + full.slope*c.Year)
print("lag1 residual autocorr", round(res.autocorr(),2))
plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False})
fig, ax = plt.subplots(figsize=(10,5))
ax.plot(c.Year, c.Total, color="#9bb7d4", marker="o", ms=3, label="Seasonal total")
ax.plot(d.Year, d.Total.where(d.Complete).rolling(10, min_periods=8).mean(), color="#1f4e79", lw=2.5, label="10-winter moving average")
ax.plot(c.Year, full.intercept+full.slope*c.Year, "--", color="#c0504d", label=f"Linear fit: {10*full.slope:+.1f} in/decade")
ax.set(title="Figure 1. Seasonal snowfall, winters 1890-91 to 2024-25", xlabel="Year winter began", ylabel="Snowfall (inches)")
ax.legend(frameon=False); fig.tight_layout(); fig.savefig("fig1_trend.png", dpi=200)
c2 = c.assign(Period=pd.cut(c.Year,[1889,1919,1949,1979,2009,2025],labels=["1890-1919","1920-1949","1950-1979","1980-2009","2010-2024"]))
fig, ax = plt.subplots(figsize=(10,5))
groups=[g.Total.values for _,g in c2.groupby("Period",observed=True)]
labels=[f"{p}\n(n={len(g)})" for p,g in c2.groupby("Period",observed=True)]
ax.boxplot(groups); ax.set_xticklabels(labels)
ax.set(title="Figure 2. Distribution of seasonal snowfall by period", xlabel="Winters beginning in", ylabel="Snowfall (inches)")
fig.tight_layout(); fig.savefig("fig2_periods.png", dpi=200)
print(c2.groupby("Period",observed=True).Total.median())
