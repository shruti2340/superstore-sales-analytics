# Superstore Sales Analysis — Insights Report

**Analyst:** Shruti Akolkar
**Dataset:** Superstore retail orders, 2009–2012 (8,399 orders, 795 customers, 1,263 products)
**Tools used:** Python (pandas) for cleaning, SQLite for querying, Power BI for visualization

---

## 1. Executive Summary

Total sales across the analysis period were **$14.9M**, generating **$1.5M in profit** (a 10.2% overall margin). However, profitability is highly uneven across product categories and discount levels — this report identifies where the business is losing money and why.

---

## 2. Key Findings

### Finding 1: Furniture is a volume business, not a profit business
Furniture generated $5.18M in sales — nearly as much as Technology's $5.98M — but its profit margin is only **2.27%**, compared to Technology's **14.81%** and Office Supplies' **13.80%**. Furniture is being sold at scale but barely breaking even.

**Recommendation:** Review Furniture pricing and shipping cost allocation (Delivery Truck shipments show the highest concentration of loss-making Furniture orders).

### Finding 2: Discounts are correlated with *worse* margins, not better volume-driven profit
Counter to the usual assumption that discounting drives profitable volume, orders with **no discount** had better average profit margins (-7.4%) than orders with 5–10% discounts (-16.85%). This suggests discounting isn't being used strategically — it's likely applied reactively rather than tied to clearance or bulk-order logic.

**Recommendation:** Audit discount approval policy; consider capping discretionary discounts on Furniture and Technology orders.

### Finding 3: Delivery Truck shipments are the single biggest source of losses
Furniture shipped via Delivery Truck accounts for **-$360,551** in losses — more than any other category/ship-mode combination. Shipping cost for Delivery Truck averages **$45.35/order**, roughly 6x higher than Regular Air ($7.66) or Express Air ($7.99).

**Recommendation:** Model whether switching heavy Furniture items to consolidated freight or renegotiating carrier rates would close this gap.

### Finding 4: A small number of customers drive disproportionate value
The top 10 customers by lifetime sales contributed **$770K+** in revenue. Emily Phan alone generated $117K in sales with a healthy $34K profit — a candidate for an account-management or loyalty program.

### Finding 5: Corporate segment is the most valuable, but not by a huge margin
Corporate customers lead in total sales ($5.5M) and profit ($600K), but Home Office and Consumer segments are close behind on average order value — suggesting the business isn't over-reliant on one segment, which is a resilience strength.

---

## 3. Methodology Notes
- Missing `product_base_margin` values (63 rows) were imputed using the category median rather than dropped, to preserve order-level data.
- Sales outliers (1,042 orders) were flagged, not removed — they reflect genuine large B2B orders (e.g., bulk furniture/technology purchases) rather than data errors.
- All profit figures are as reported in the source data (post-discount, pre-tax).

---

## 4. Suggested Next Steps
1. Build a Power BI dashboard (see `/dashboard`) to let stakeholders explore these cuts interactively.
2. Run a controlled discount experiment: compare margins on identical products with/without discount to isolate causality.
3. Model shipping cost optimization for Furniture specifically.
