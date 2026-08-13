import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Set seed for exact reproducibility using numpy
np.random.seed(50)

# Create synthetic 100 row dataset
dates = pd.date_range(start='2026-01-01', periods=100, freq='D')
regions = np.random.choice(["North", "South", "East", "West"], size=100)
categories =np.random.choice(['Electronics', 'Clothing', 'Home & Kitchen'], size=100)
sales = np.random.randint(150, 1200, size=100)
profit = sales * np.random.uniform(0.15, 0.45, size=100)
ratings = np.random.uniform(3.2, 5.0, size=100)

df = pd.DataFrame({
    'Date': dates,
    'Region': regions,
    'Category': categories,
    'Sales in BDT': sales,
    'Profit in BDT': profit,
    'Customer Rating': np.round(ratings, 1)
})

# Save to CSV & reload (Simulating real world workflow)
df.to_csv("Store_Sales_100Days.csv", index=False)
df = pd.read_csv("Store_Sales_100Days.csv", parse_dates=['Date'])

# Time to use Matplotlib

# Scatter plot directly from DataFrame columns
ax = df.plot.scatter(
    x='Sales in BDT', 
    y='Profit in BDT', 
    c='Customer Rating', # Map color to rating column
    cmap='viridis',      # Colormap palette
    s=60,                # Marker size
    figsize=(9, 5), 
    sharex=False         # Fixes a known Pandas display bug for colorbars
)

ax.set_title('Sales vs. Profitability (Color-Coded by Rating)', fontsize=13, fontweight='bold', pad=12)
ax.set_xlabel('Sales in BDT', fontweight='bold')
ax.set_ylabel('Profit in BDT', fontweight='bold')
ax.grid(True, linestyle='--', alpha=0.4)

plt.show()