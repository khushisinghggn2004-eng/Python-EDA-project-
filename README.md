# Python-EDA-project-
An exploratory data analysis (EDA) of **8,523 item-outlet sales records** across **10 outlets** and **1,559 products**. The project cleans a messy retail dataset, finds out what really drives `Item_Outlet_Sales`, and turns the results into business recommendations.

 ## Tools: Python , pandas , NumPy , Matplotlib , Seaborn ,Jupyter, scikit learn 
 ##  Finding  Evidence :
###  1. **One store sells far more than the rest.** OUT027 (Supermarket Type 3) | 18.6% of all sales from 11.0% of records. Average sales per record **3,694** vs **2,316** in Type 1 supermarkets.
###  2. **Two grocery stores barely sell** (OUT010, OUT019) | 12.7% of records but **2.0%** of sales. Average **340** per record, about 7x lower than Type 1 supermarkets. 
###  3. **The gap is about the store, not the products** | The *same items* sell about **1.59x** the Type 1 average at OUT027 and only **0.12x to 0.14x** at the grocery stores. 
###  4. **Price is the strongest numeric driver of sales (r = 0.57)** | But implied units are almost the same in every price band (15.1 to 15.5), so this is largely price x quantity. 
###  5. **Shelf visibility does not drive sales** | The "high visibility, low sales" pattern comes only from the two grocery stores. Within each outlet the correlation is between -0.04 and +0.03. 
### 6. **17% of weights and 28% of outlet attributes were unusable** | Problems sit in specific outlets, not scattered at random (see Data Quality). |

Total sales in the dataset: **18,591,125**.

##  Dataset:
- File: `data/k_circle_sales.csv` (8,523 rows x 13 columns).

| Column | Meaning |
|---|---|
| `Item_Identifier` | Product ID. Prefix `FD` = food, `DR` = drinks, `NC` = non-consumable |
| `Item_Weight` | Product weight |
| `Item_Fat_Content` | Low Fat / Regular |
| `Item_Visibility` | Share of the store's display area given to the product |
| `Item_Type` | Product category (16 categories) |
| `Item_MRP` | Maximum retail price |
| `Outlet_Identifier` | Store ID (10 stores) |
| `Outlet_Establishment_Year` | 1985 to 2009 |
| `Outlet_Size`, `Outlet_Location_Type` | Small / Medium / High and Tier 1 / 2 / 3 |
| `Outlet_Type` | Grocery Store, Supermarket Type 1 / 2 / 3 |
| `Item_Outlet_Sales` | **Target.** Sales value of the item in that outlet (not units) |
| `Profit` | Profit value (unit is not documented) |

Sales per record: mean **2,181**, median **1,794**, min 33, max 13,087, skewness 1.18. The top 10% of records account for 26.9% of sales.

---

 ##  What Was Done:

1. **Univariate analysis:** histograms/KDE for numeric columns, count plots for categorical columns, skewness check.
2. **Bivariate analysis:** scatter plots, correlation matrix and box plots against sales.
3. **Data cleaning**
   - Missing values: `Item_Weight` (749), `Outlet_Size` (2,410), `Outlet_Location_Type` (2,050).
   - Hidden missing values: 360 junk entries (`--`, `-`, `na`, `NAN`, `?`) in `Outlet_Location_Type` converted to real nulls.
   - Inconsistent labels in `Item_Fat_Content` (`LF`, `low fat`, `reg`) merged into two classes.
   - Zero values in `Item_Weight` treated as invalid and re-imputed.
4. **Feature engineering:** product group from the ID prefix, perishable vs non-perishable flag, non-consumable flag.
5. **Outlier review:** box plots for visibility, sales and profit.
6. **Scaling and encoding practice:** Standard, MinMax and Robust scaling, dummy / one-hot encoding, log transform of `Profit`.

## Business Questions

1. Which outlets and outlet types perform best and worst?
2. Which product factors (price, weight, fat content, category, shelf visibility) are linked to higher sales?
3. Is the data reliable enough for decisions, and what must be fixed?
 

##  Findings:
### 1. Outlet performance

![Total sales by outlet](images/01_sales_by_outlet.png)

| Outlet type | Outlets | Records | Share of sales | Avg sales per record | Median |
|---|---|---|---|---|---|
| Supermarket Type 3 | 1 | 935 | 18.6% | **3,694** | 3,365 |
| Supermarket Type 1 | 6 | 5,577 | 69.5% | 2,316 | 1,991 |
| Supermarket Type 2 | 1 | 928 | 10.0% | 1,995 | 1,655 |
| Grocery Store | 2 | 1,083 | 2.0% | **340** | 257 |

- The six Type 1 stores are very consistent: their average sales per record range only from 2,192 to 2,439.
- OUT027 holds **65 of the 100 largest sales records**.
- OUT018 (Type 2, opened 2009) is about **14% below** Type 1 on average (1,995 vs 2,316).

![Average sales per record by outlet type](images/02_avg_sales_by_type.png)

**Like-for-like check.** Because products differ between stores, I compared each item with *itself*: its sales in one outlet divided by its average sales in the six Type 1 stores, then took the median across items.

| Outlet | Same-item sales vs Type 1 average |
|---|---|
| OUT027 | **1.59x** |
| OUT018 | 0.81x |
| OUT019 | 0.14x |
| OUT010 | 0.12x |

So the differences come from the stores, not from which products they sell.

### 2. Price

![Price bands](images/03_price_bands.png)

| MRP band | Records | Avg sales per record | Implied units | Share of sales |
|---|---|---|---|---|
| up to 69 | 1,340 | 736 | 15.1 | 5.3% |
| 70 to 136 | 2,741 | 1,615 | 15.4 | 23.8% |
| 137 to 203 | 3,013 | 2,628 | 15.5 | 42.6% |
| 204 and above | 1,429 | 3,681 | 15.5 | 28.3% |

- Correlation of `Item_MRP` with sales is **0.568**. All other numeric columns are below 0.13 in absolute value (visibility -0.129, establishment year -0.049, weight -0.035, profit 0.001).
- Implied units (`Sales / MRP`) are about 15 in every band. Higher-priced items earn more revenue per record, not because more units sell. This is a derived measure, since the data has no unit counts.
- The 137+ price bands are 52% of records but **70.9% of sales**.

### 3. Shelf visibility

![Visibility](images/04_visibility_confounding.png)

- All **134 records** with visibility above 0.2 come from the two grocery stores, and they average only 337 in sales.
- Inside each outlet, the correlation between visibility and sales is close to zero (-0.044 to +0.026). The overall -0.129 is caused by *which store* the record belongs to, not by shelf space.
- **526 records (6.2%) have visibility = 0**, spread across all 10 outlets. These items still sold about 2,222 on average, so 0 is a missing-value code.

### 4. Product categories

- Average sales per record are similar across the 16 categories (1,926 to 2,374), and across Low Fat (2,164), Regular (2,225) and Non-consumable (2,143).
- The categories with the most revenue (Fruits & Vegetables 15.2%, Snack Foods 14.7%, Household 11.1%) lead mainly because they have the most records, not because each record sells more.

### 5. Profit

- Mean 13.41, median 13.90, middle 50% between 13.15 and 14.30. Every outlet averages between 13.3 and 13.5.
- Correlation with sales is 0.001 and with MRP 0.004. The column carries little signal, and its unit is unknown.
- 336 records (3.9%) have profit below 10, 72 are below 5 and 7 are above 15. They are spread across all outlets and make up 4.1% of sales.

**Cleaning decisions**
- **Weight:** each item has exactly one valid weight in the data, so zeros were set to missing and filled from the same item in other outlets. 4 records stay missing (items sold only in OUT019/OUT027).
- **Size and location:** these cannot be inferred. Every record of three outlets is missing, so filling with the most common value would invent data. Size and tier map one-to-one (Medium = Tier 2, Small = Tier 1, High = Tier 3), so only one of them is needed.
- The raw columns are never overwritten, so analysis by outlet and item type stays possible.

### Business Recommendations

| Priority | Problem | Evidence | Recommended action | Check first |
|---|---|---|---|---|
| 1 | Grocery stores OUT010 / OUT019 underperform | 2.0% of sales, same items sell at 0.12x to 0.14x | Review costs, footfall and local competition. Decide between upgrade, reformat or close. | Rent, staffing and margin per store (not in this data) |
| 2 | OUT027 is a one-off success | 1.59x same-item sales, 65 of the top 100 records | Audit layout, range depth, staffing and promotions. Pilot 1 or 2 changes in a Type 1 store. | There is only one Type 3 store, so results may not transfer |
| 3 | OUT018 lags other supermarkets | 0.81x same-item sales, 14% lower average | Compare with Type 1 stores and review trend over time. | It is the newest store (2009), so it may still be maturing |
| 4 | Revenue is concentrated in higher price bands | 137+ bands = 70.9% of sales; units are flat across bands | Protect stock and range in the upper bands, and test price/mix changes. | Real unit sales and price elasticity |
| 5 | Shelf-space decisions based on visibility | No relationship within any outlet | Do **not** change shelf rules based on this chart. Run a controlled shelf test if needed. | A store-level experiment |
| 6 | Unreliable master data | 17% bad weights, 28% missing outlet attributes, 6% zero visibility | Add validation (weight > 0, visibility > 0, standard labels) and correct the outlet records at source. | Whether the problem is in the source system or the export |
| 7 | Profit column cannot guide decisions | Near-constant across outlets and unrelated to sales | Confirm its definition. If it is a margin, review the 336 records below 10. | Business definition and unit |

## Limitations

- `Item_Outlet_Sales` is a value, not units, so price effects are partly built in.
- Only 10 outlets exist and Type 2 and Type 3 have one each, so outlet-type effects cannot be separated from individual-store effects.
- Cross-sectional data cannot prove cause and effect, and it has no dates, so trends cannot be analysed.
- No cost, footfall or margin data, so store closure decisions cannot be made from sales alone.
- Implied units (`Sales / MRP`) are an estimate, not observed quantities.

## Conclusion

Sales are driven mainly by **which outlet** sells an item and by **price**, not by weight, fat content, category or shelf visibility. One supermarket (OUT027) sells the same items about 1.6x better than the typical Type 1 store, while the two grocery stores sell roughly one-eighth as much. The next step is to combine this data with cost and footfall figures to decide what to do with the weak stores, and to fix the outlet-level data problems before any dashboard or model relies on it.

## Author

**Your Name** · Aspiring Data Analyst
[LinkedIn](https://www.linkedin.com/in/khushi-singh-4295b9426/) · [GitHub](https://github.com/khushisinghggn2004-eng) · [Email](khushisinghggn2004@gmail.com)


