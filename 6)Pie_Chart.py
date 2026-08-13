import matplotlib.pyplot as plt
import numpy as np

sources = np.array(["Organic Search", "Social Media", "Email Campaign", "Referrals"])
traffic = np.array([4000, 2650, 2400, 650])
this_colors = ['#2A9D8F', '#E76F51', '#F4A261', '#264653']


plt.figure(figsize=(8,6)) # window size while open will be width = 8 & height = 6

# Draw Pie Chart without direct slice text labels
patches, texts, autotexts = plt.pie(
    traffic,
    autopct="%.0f%%", # Whole Number percentages only
    pctdistance= 0.75,  # Positions percentage text closer to the center
    startangle= 90,
    colors= this_colors,
    wedgeprops= {'edgecolor': 'white', 'linewidth': 1.5}
)

# Style percentage numbers inside the slices
for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_weight('bold')

# Place Category Names cleanly inside a Legend box on the side
plt.legend(
    sources, 
    title="Traffic Channels", 
    loc="center left", 
    bbox_to_anchor=(1, 0, 0.5, 1)  # Moves legend outside the chart area
)

plt.title('Website Traffic Source Breakdown', fontsize=13, fontweight='bold', pad=15)

plt.show()