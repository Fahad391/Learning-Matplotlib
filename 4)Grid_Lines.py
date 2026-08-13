import matplotlib.pyplot as plt
import numpy as np

# Sample Dataset: Monthly Revenue in BDT
months = np.array(
    ["Jan", "Feb", "Mar", "April", "May", "Jun", "July", "Aug", "Sept", "Oct", "Nov", "Dec"]
)

revenue = np.array(
    [14500, 28930, 15000, 16700, 16500, 35000, 48000, 45000, 50000, 50000, 40000, 75000]
)

# plot data line
plt.plot(
    months, revenue,
    color='#2A9D8F', 
    marker='o', 
    linewidth=2.5, 
    markersize=8, 
    label='Street food Revenue'
)

# Time to grid
plt.grid(
    visible=True,
    axis="y", # Show grid lines only accross Y-axis
    color="gray", 
    linestyle="dashed", # Dashed lines
    linewidth=1, # Thin Line
    alpha=0.5 # Semi-Transparent
)

# Add Tiles & Labels
plt.title("Monthy Revenue From street food cart (2026)",
          fontsize=10, fontweight='bold')
plt.xlabel("Month", fontsize=10, fontweight="bold")
plt.ylabel("Revenue (BDT)", fontsize=10, fontweight="bold")

plt.show()