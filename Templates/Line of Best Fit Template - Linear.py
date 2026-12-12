# LINE OF BEST FIT GRAPHING
import matplotlib.pyplot as plt
import numpy as np

# RAW Data
x = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
y = np.array([2.1, 3.8, 6.5, 7.2, 10.1, 12.3, 13.9, 16.2, 18.0, 20.5])

# Calculate line of best fit parameters: y = m*x + b
# deg=1 specifies a linear (1st degree) fit
m, b = np.polyfit(x, y, deg=1)

# Line of Best Fit Variable
y_best_fit = m * x + b

# Creates Plot
fig, ax = plt.subplots(figsize=(8, 5))

# Plots Data Points
ax.scatter(x, y, color='tab:blue', s=50, label='Data Points', zorder=3)

# Plots Line of Best Fit
ax.plot(x, y_best_fit, color='tab:red', linewidth=2, linestyle='--', 
        label=f'Best Fit: y = {m:.2f}x + {b:.2f}')

# Title and Axes
ax.set_title('Scatter Plot with Linear Line of Best Fit', fontsize=13, fontweight='bold')
ax.set_xlabel('X Axis', fontsize=11)
ax.set_ylabel('Y Axis', fontsize=11)
ax.grid(True, linestyle=':', alpha=0.7)
ax.legend(loc='upper left')

plt.tight_layout()
plt.show()