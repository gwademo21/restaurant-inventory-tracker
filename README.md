# Restaurant Inventory Tracker

## Project Demo

This project analyzes restaurant inventory data to track stock levels, identify items that need to be reordered, and evaluate waste-related costs.

It demonstrates an end-to-end workflow:
**data creation → inventory tracking → cost analysis → visualization → business recommendations**

---

## Project Overview

This project simulates an inventory management system for a restaurant. The goal is to help business owners monitor inventory, reduce waste, and make better purchasing decisions.

---

## Business Problem

Restaurants frequently deal with:
- Running out of key ingredients
- Overstocking items that go to waste
- Poor visibility into inventory costs

This project helps answer:

- Which items are below reorder levels?
- What is the total value of inventory on hand?
- How much money is being lost to waste?
- Which items contribute the most to inventory cost?

---

## Tools Used

- Python
- Pandas
- Matplotlib
- VS Code
- Git & GitHub

---

## Dataset

A fictional dataset was created containing:

- Item
- Category
- Current Stock
- Reorder Level
- Cost per Unit
- Units Wasted
- Total Inventory Value (calculated)
- Waste Cost (calculated)
- Reorder Flag (calculated)

---

## Analysis Process

1. Created inventory dataset
2. Calculated:
   - Total inventory value
   - Waste cost
   - Reorder flags
3. Identified low-stock items
4. Built visualizations to analyze:
   - Inventory levels
   - Cost by item
   - Waste impact
5. Generated business insights

---

## Key Findings

- Total inventory value represents capital tied up in stock
- Several items fell below reorder levels
- Waste cost highlights inefficiencies in inventory management
- Some items contribute disproportionately to total inventory cost

---

## Business Insights

- Items below reorder levels should be restocked immediately
- High-cost inventory items should be monitored closely
- Reducing waste can significantly improve profitability
- Overstocking perishable goods leads to unnecessary losses

---

## How a Business Could Use This

A restaurant owner could use this system to:

- Prevent stockouts of key ingredients
- Optimize purchasing decisions
- Reduce food waste and costs
- Track inventory value in real time
- Improve overall operational efficiency

---

## Visualizations

### Inventory Levels
![Inventory Levels](visuals/inventory_levels.png)

### Inventory Value by Item
![Cost by Item](visuals/cost_by_item.png)

### Waste Cost Analysis
![Waste Analysis](visuals/waste_analysis.png)

---

## How to Run This Project
```bash
git clone https://github.com/gwademo21/restaurant-inventory-tracker.git
pip install -r requirements.txt
python inventory_analysis.py