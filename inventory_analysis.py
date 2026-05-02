import pandas as pd
import matplotlib.pyplot as plt
import os

# Fix paths
base_dir = os.path.dirname(os.path.abspath(__file__))
data_path = os.path.join(base_dir, "data")
visuals_path = os.path.join(base_dir, "visuals")

os.makedirs(data_path, exist_ok=True)
os.makedirs(visuals_path, exist_ok=True)


# Create sample inventory data
data = {
    "Item": [
        "Chicken", "Beef", "Lettuce", "Tomatoes", "Cheese",
        "Bread", "Rice", "Pasta", "Milk", "Eggs"
    ],
    "Category": [
        "Protein", "Protein", "Produce", "Produce", "Dairy",
        "Grains", "Grains", "Grains", "Dairy", "Dairy"
    ],
    "Current_Stock": [20, 15, 30, 25, 18, 40, 50, 35, 22, 60],
    "Reorder_Level": [25, 20, 20, 20, 15, 30, 40, 25, 20, 50],
    "Cost_per_Unit": [5.5, 6.5, 1.2, 1.5, 3.0, 2.0, 1.8, 2.2, 2.5, 0.3],
    "Units_Wasted": [2, 1, 5, 4, 2, 1, 0, 1, 3, 2]
}

df = pd.DataFrame(data)

# Calculations
df["Total_Inventory_Value"] = df["Current_Stock"] * df["Cost_per_Unit"]
df["Waste_Cost"] = df["Units_Wasted"] * df["Cost_per_Unit"]
df["Needs_Reorder"] = df["Current_Stock"] < df["Reorder_Level"]

# Save dataset
df.to_csv(os.path.join(data_path, "inventory_data.csv"), index=False)


# Analysis
low_stock_items = df[df["Needs_Reorder"] == True]["Item"].tolist()
total_inventory_value = df["Total_Inventory_Value"].sum()
total_waste_cost = df["Waste_Cost"].sum()

print("Restaurant Inventory Summary")
print("---------------------------")
print(f"Total Inventory Value: ${total_inventory_value:.2f}")
print(f"Total Waste Cost: ${total_waste_cost:.2f}")
print(f"Items Needing Reorder: {low_stock_items}")


# Visuals
# Inventory levels
plt.figure(figsize=(8, 5))
df.set_index("Item")["Current_Stock"].plot(kind="bar")
plt.title("Current Inventory Levels")
plt.tight_layout()
plt.savefig(os.path.join(visuals_path, "inventory_levels.png"))
plt.close()

# Cost by item
plt.figure(figsize=(8, 5))
df.set_index("Item")["Total_Inventory_Value"].plot(kind="bar")
plt.title("Inventory Value by Item")
plt.tight_layout()
plt.savefig(os.path.join(visuals_path, "cost_by_item.png"))
plt.close()

# Waste analysis
plt.figure(figsize=(8, 5))
df.set_index("Item")["Waste_Cost"].plot(kind="bar")
plt.title("Waste Cost by Item")
plt.tight_layout()
plt.savefig(os.path.join(visuals_path, "waste_analysis.png"))
plt.close()

print("\nCharts saved. Data saved.")