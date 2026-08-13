"Very Basic Matplotlib example"

import matplotlib.pyplot as plot # for now let's call it as plot

# Took X & Y coordinates
x = [2020, 2021, 2022, 2023, 2024, 2025, 2026] # Shows year
y = [100, 30, 75, 90,25, 200, 570] # Numbers  we can call it something else instead of x,y too (any name)
plot.title("Number of People up-skilled and employed within 6 years since 2020")
plot.plot(x,y) # we plot how we show the data (try a vice-versa way to see what happens)
plot.show() # Displays Output/Result