import matplotlib.pyplot as plt

months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
revenue_k = [45, 52, 58, 65, 72, 80] # Revenues in thousands
order_count = [400, 420, 410, 500, 510, 530]

# Create a 1x2 Subplot Grid (1 Rox & 2 Columns)
fig, ax = plt.subplots(nrows=1, ncols=2, figsize=(12,4.5))

# Left Plot (ax[0]): Revenue Trend
ax[0].plot(months, revenue_k, color='#2A9D8F', marker='o', linewidth=2.500)
ax[0].set_title("Monthly Revenue in BDT(k)", fontsize=12, fontweight='bold')
ax[0].set_xlabel("Month")
ax[0].set_ylabel("Revenue (BDT Thousands)")
ax[0].grid(True, linestyle= '--', alpha = 0.5) # alpha = 0.5 Make the grid lines 50% opaque (roughly 50% transparent).

# Right Plot (ax[1]): Order Count
ax[1].bar(months, order_count, color='#E76F51', width=0.5)
ax[1].set_title("Total Monthly Orders", fontsize=12, fontweight='bold')
ax[1].set_xlabel("Month")
ax[1].set_ylabel("Number of Orders")
ax[1].grid(axis='y', linestyle='--', alpha=0.5)

# Global Super Title for the entire figure
fig.suptitle('E-Commerce H1 Business Performance', fontsize=14, fontweight='bold', y=1.02)

# Automatically adjusts spacing so subplots don't overlap!
plt.tight_layout()

plt.show()