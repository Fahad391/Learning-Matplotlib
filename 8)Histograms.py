import matplotlib.pyplot as plt

# 1. Dataset: Ages of 20 employees
ages = [21, 22, 23, 24, 25, 28, 29, 31, 32, 34, 35, 38, 41, 42, 45, 48, 52, 55, 58, 62]

plt.figure(figsize=(10, 7)) # window size while open will be width = 10 & height = 7

# 2. Draw Histogram with 6 equal bins
plt.hist(
    ages, 
    bins=6, 
    color='#2A9D8F', 
    edgecolor='black',   # Adds crisp vertical borders between bins
    linewidth=1.2
)

plt.title('Employee Age Distribution', fontsize=13, fontweight='bold', pad=12)
plt.xlabel('Age Range (Years)', fontweight='bold')
plt.ylabel('Number of Employees (Frequency)', fontweight='bold')
plt.grid(axis='y', linestyle='--', alpha=0.5)

plt.show()