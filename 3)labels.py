import matplotlib.pyplot as plt
import numpy as np

# Sample Dataset: 6 weeks of cardio tracking

weeks = np.array([1,2,3,4,5,6])
running_km = [5, 8, 10, 12, 14, 18]
cycling_km = [15, 20, 22, 28, 30, 35]

#Plot lines - Notice the 'label' argument needed for the legend!
plt.plot(
    weeks, running_km, 
    color="#4EB8F1", marker='o', linewidth=2.5, 
    label='Running'
)

plt.plot(
    weeks, cycling_km, 
    color="#350166", marker='s', linestyle='--', linewidth=2.5, 
    label='Cycling'
)

# Add a title with customization
plt.title(
    "Weekly Workout Distance Progress",
    fontsize=20,
    fontweight="bold",
    color="#AB1313", 
    pad=15
)

# Add X&Y Labels
plt.xlabel("Training Week (Week 1-6)",
           fontsize=10,
           fontweight="bold",
           color="#6E8401")
plt.ylabel("Distance Covered (Km)",
           fontsize=10,
           fontweight="bold",
           color="#6A06C8")

# Add Legend (uses labels defined in plt.plot)
plt.legend(loc="upper left", fontsize=10, shadow=True ) # Try shadow = False and see, change loc value and see

plt.show()