import matplotlib.pyplot as plt
import numpy as np

# Dataset for 6 properties
sqft = np.array([1100, 1500, 1800, 2400, 3000, 3500])
price_per_sq = np.array([220, 290, 310, 450, 520, 680])
bedrooms = np.array([2, 3, 3, 4, 4, 5])

# Scale up bedroom counts so markers are large enough to see
bubble_sizes = [b * 80 for b in bedrooms]


plt.figure(figsize=(8, 5))# window size while open will be width = 8 & height = 5

# Pass array of sizes to 's'
plt.scatter(
    sqft, price_per_sq,
    s= bubble_sizes, # Dynamic sizing based on bedrooms
    color='#E76F51',
    alpha=0.6,
    edgecolors='black',
    linewidth=1.5
)

plt.title('Housing Market: Size vs. Price vs. Bedrooms', fontsize=13, fontweight='bold', pad=12)
plt.xlabel('Square Footage (sq ft)', fontweight='bold')
plt.ylabel('Price ($ in Thousands)', fontweight='bold')
plt.grid(True, linestyle='--', alpha=0.5)

plt.show()