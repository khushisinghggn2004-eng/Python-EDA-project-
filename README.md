# Python-EDA-project-
An exploratory data analysis (EDA) of **8,523 item-outlet sales records** across **10 outlets** and **1,559 products**. The project cleans a messy retail dataset, finds out what really drives `Item_Outlet_Sales`, and turns the results into business recommendations.

 ## Tools: Python , pandas , NumPy , Matplotlib , Seaborn ,Jupyter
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

##  Column  Meaning :
- Item_Identifier` - Product ID. Prefix `FD` = food, `DR` = drinks, `NC` = non-consumable 
- Item_Weight` - Product weight 
- Item_Fat_Content` - Low Fat / Regular 
- Item_Visibility` - Share of the store's display area given to the product 
- Item_Type - Product category (16 categories) 
- Item_MRP - Maximum retail price 
- `Outlet_Identifier` - Store ID (10 stores) 
- `Outlet_Establishment_Year` - 1985 to 2009 
- Outlet_Size, Outlet_Location_Type - Small / Medium / High and Tier 1 / 2 / 3 
- Outlet_Type - Grocery Store, Supermarket Type 1 / 2 / 3 
- Item_Outlet_Sales - Target.Sales value of the item in that outlet (not units) 
- Profit - Profit value (unit is not documented) 

Sales per record: mean **2,181**, median **1,794**, min 33, max 13,087, skewness 1.18. The top 10% of records account for 26.9% of sales.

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


