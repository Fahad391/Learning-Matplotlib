"Display Games unit sold by Genre"

# import Matplotlib & Numpy
import matplotlib.pyplot as plt
import numpy as np

# Sample Dataset
Game_Genre = np.array(["RPG", "AAA", "First Person Shooter", "3rd Person Shooter", "Strategy", "Survival"])
Units_Sold = np.array([45, 100, 78, 78, 50, 65])

plt.figure(figsize=(12, 7))
plt.bar(Game_Genre, Units_Sold, color="red")

plt.title("Games Units sales by Genre (Millions)", fontweight="bold", fontsize=15)

plt.xlabel("Genre", fontsize=15, fontweight="bold", color="Blue")
plt.ylabel("Units Sold", fontsize=15, fontweight="bold", color="Blue")

plt.show()