import matplotlib.pyplot as plt
import numpy as np

# Sample Data of temperature of 2 citites in a week
days = np.array(["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"])
temp_city_a = np.array([22, 24, 21, 25, 28, 27, 29])
temp_city_b = np.array([18, 19, 20, 22, 21, 23, 22])

# Customize plot for city A
plt.plot(
    days, temp_city_a,
    color="#99EB00",
    linestyle='-',
    linewidth=2.5,
    marker='o',
    markersize=8,
    markerfacecolor='white',
    markeredgecolor='#E76F51',
    alpha=0.9
)

# Customize plot for city B
plt.plot(days, temp_city_b, 'b^--', linewidth=1.5, markersize = 7) # used Shorthand method for line 2

plt.show()