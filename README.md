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

---
