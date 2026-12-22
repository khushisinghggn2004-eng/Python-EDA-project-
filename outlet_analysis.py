"""
Reproduces every number and chart used in README.md.
Run from the project root:  python outlet_analysis.py
Needs: pandas, numpy, matplotlib
"""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

DATA = "data/k_circle_sales.csv"
OUT = "images/"
s = pd.read_csv(DATA)
TOTAL = s["Item_Outlet_Sales"].sum()

# ---------- 1. Cleaning (raw file is never overwritten) ----------
c = s.copy()
c["Item_Fat_Content"] = c["Item_Fat_Content"].replace({"LF": "Low Fat", "low fat": "Low Fat", "reg": "Regular"})
c["Item_Group"] = c["Item_Identifier"].str[:2]                      # FD / DR / NC
c.loc[c["Item_Group"] == "NC", "Item_Fat_Content"] = "Non-consumable"
c["Outlet_Location_Type"] = (c["Outlet_Location_Type"].str.strip()
                             .replace({"--": np.nan, "-": np.nan, "na": np.nan, "?": np.nan, "NAN": np.nan, "Tier1": "Tier 1"}))
c["Item_Weight"] = c["Item_Weight"].replace(0, np.nan)               # a weight of 0 is not real
c["Item_Weight"] = c.groupby("Item_Identifier")["Item_Weight"].transform(lambda x: x.fillna(x.mean()))
c["Item_Visibility"] = c["Item_Visibility"].replace(0, np.nan)       # visibility 0 is a missing-value code
print("Weights still missing after item-level fill:", c["Item_Weight"].isna().sum(), "rows")

# ---------- 2. Outlet summary ----------
g = s.groupby("Outlet_Identifier").agg(
    outlet_type=("Outlet_Type", "first"), year=("Outlet_Establishment_Year", "first"),
    records=("Item_Outlet_Sales", "size"), total_sales=("Item_Outlet_Sales", "sum"),
    mean_sales=("Item_Outlet_Sales", "mean"), median_sales=("Item_Outlet_Sales", "median"))
g["share_of_sales_%"] = g["total_sales"] / TOTAL * 100
g["share_of_records_%"] = g["records"] / len(s) * 100
print(g.round(1).sort_values("total_sales", ascending=False))

t = s.groupby("Outlet_Type").agg(outlets=("Outlet_Identifier", "nunique"), records=("Item_Outlet_Sales", "size"),
                                 total_sales=("Item_Outlet_Sales", "sum"), mean_sales=("Item_Outlet_Sales", "mean"),
                                 median_sales=("Item_Outlet_Sales", "median"))
t["share_of_sales_%"] = t["total_sales"] / TOTAL * 100
print(t.round(1))

# ---------- 3. Like-for-like: same item, different outlet ----------
p = s.pivot_table(index="Item_Identifier", columns="Outlet_Identifier", values="Item_Outlet_Sales")
t1 = ["OUT013", "OUT017", "OUT035", "OUT045", "OUT046", "OUT049"]
base = p[t1].mean(axis=1)
for o in ["OUT027", "OUT018", "OUT010", "OUT019"]:
    print(f"{o}: median of (item sales / same item's avg in Type 1 stores) = {(p[o] / base).median():.2f}")

# ---------- 4. Price bands and implied units ----------
s["implied_units"] = s["Item_Outlet_Sales"] / s["Item_MRP"]
s["band"] = pd.cut(s["Item_MRP"], [0, 69, 136, 203, 300], labels=["<=69", "70-136", "137-203", "204+"])
b = s.groupby("band", observed=True).agg(records=("band", "size"), mean_sales=("Item_Outlet_Sales", "mean"),
                                         implied_units=("implied_units", "mean"), total=("Item_Outlet_Sales", "sum"))
b["share_%"] = b["total"] / TOTAL * 100
print(b.round(1))

# ---------- 5. Visibility check ----------
print("Visibility > 0.2 rows:", (s.Item_Visibility > 0.2).sum(),
      "| outlets:", s[s.Item_Visibility > 0.2]["Outlet_Identifier"].unique())
print("Visibility vs sales, within each outlet:\n",
      s.groupby("Outlet_Identifier").apply(lambda d: d.Item_Visibility.corr(d.Item_Outlet_Sales)).round(3))

# ---------- 6. Data-quality map ----------
dq = s.groupby("Outlet_Identifier").agg(
    records=("Item_Weight", "size"),
    bad_weight=("Item_Weight", lambda x: (x.isna() | (x == 0)).sum()),
    missing_size=("Outlet_Size", lambda x: x.isna().sum()))
print(dq)

# ================= CHARTS =================
col = {"Grocery Store": "#d9534f", "Supermarket Type1": "#5b8def", "Supermarket Type2": "#f0ad4e", "Supermarket Type3": "#2e9e5b"}

# Chart 1: share of sales by outlet
d = g.sort_values("total_sales")
fig, ax = plt.subplots(figsize=(8, 5))
ax.barh(d.index, d["total_sales"] / 1e6, color=[col[x] for x in d["outlet_type"]])
for i, (v, sh) in enumerate(zip(d["total_sales"] / 1e6, d["share_of_sales_%"])):
    ax.text(v + 0.03, i, f"{v:.2f}M ({sh:.1f}%)", va="center", fontsize=9)
ax.set_xlabel("Total sales (millions)"); ax.set_title("Total sales by outlet"); ax.set_xlim(0, 4.3)
ax.legend(handles=[plt.Rectangle((0, 0), 1, 1, color=v) for v in col.values()], labels=list(col), loc="lower right", fontsize=8)
plt.tight_layout(); plt.savefig(OUT + "01_sales_by_outlet.png", dpi=150); plt.close()

# Chart 2: average sales per record by outlet type
d = t.sort_values("mean_sales")
fig, ax = plt.subplots(figsize=(7, 4))
ax.bar(d.index, d["mean_sales"], color=[col[x] for x in d.index])
for i, v in enumerate(d["mean_sales"]): ax.text(i, v + 40, f"{v:,.0f}", ha="center")
ax.set_ylabel("Average sales per record"); ax.set_title("Average sales per record by outlet type")
plt.xticks(rotation=15); plt.tight_layout(); plt.savefig(OUT + "02_avg_sales_by_type.png", dpi=150); plt.close()

# Chart 3: price bands
fig, ax = plt.subplots(1, 2, figsize=(10, 4))
ax[0].bar(b.index.astype(str), b["mean_sales"], color="#5b8def")
for i, v in enumerate(b["mean_sales"]): ax[0].text(i, v + 40, f"{v:,.0f}", ha="center")
ax[0].set_title("Average sales per record"); ax[0].set_xlabel("MRP band")
ax[1].bar(b.index.astype(str), b["implied_units"], color="#f0ad4e")
for i, v in enumerate(b["implied_units"]): ax[1].text(i, v + 0.2, f"{v:.1f}", ha="center")
ax[1].set_title("Implied units (Sales / MRP)"); ax[1].set_xlabel("MRP band"); ax[1].set_ylim(0, 20)
plt.tight_layout(); plt.savefig(OUT + "03_price_bands.png", dpi=150); plt.close()

# Chart 4: visibility is a grocery-store effect
fig, ax = plt.subplots(figsize=(7, 4.5))
gro = s["Outlet_Type"] == "Grocery Store"
ax.scatter(s[~gro]["Item_Visibility"], s[~gro]["Item_Outlet_Sales"], s=6, alpha=.35, color="#5b8def", label="Supermarkets")
ax.scatter(s[gro]["Item_Visibility"], s[gro]["Item_Outlet_Sales"], s=8, alpha=.7, color="#d9534f", label="Grocery stores")
ax.axvline(0.2, ls="--", color="grey", lw=1)
ax.set_xlabel("Item visibility"); ax.set_ylabel("Item outlet sales")
ax.set_title("Low sales at high visibility come only from grocery stores"); ax.legend()
plt.tight_layout(); plt.savefig(OUT + "04_visibility_confounding.png", dpi=150); plt.close()

# Chart 5: data quality by outlet
fig, ax = plt.subplots(figsize=(8, 4.5))
x = np.arange(len(dq)); w = .4
ax.bar(x - w/2, dq["bad_weight"] / dq["records"] * 100, w, label="Weight missing or 0", color="#d9534f")
ax.bar(x + w/2, dq["missing_size"] / dq["records"] * 100, w, label="Size / location missing", color="#f0ad4e")
ax.set_xticks(x); ax.set_xticklabels(dq.index, rotation=45); ax.set_ylabel("% of the outlet's records")
ax.set_title("Data problems are tied to specific outlets"); ax.legend()
plt.tight_layout(); plt.savefig(OUT + "05_data_quality_by_outlet.png", dpi=150); plt.close()
print("Charts saved to", OUT)
