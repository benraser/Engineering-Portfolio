import matplotlib.pyplot as plt
import numpy as np

# 1. RAW Data
x = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
y = np.array([2.5, 3.1, 5.8, 11.2, 17.9, 27.1, 38.0, 51.5, 66.2, 83.1])

# Line of Best Fit - 2nd-degree polynomial (a*x² + b*x + c)
a, b, c = np.polyfit(x, y, deg=2)

# Creates a smooth x-range for rendering 
x_smooth = np.linspace(x.min(), x.max(), 200)
y_smooth = a * x_smooth**2 + b * x_smooth + c

# Plotting
fig, ax = plt.subplots(figsize=(8, 5))

# Plot Data Points
ax.scatter(x, y, color='tab:blue', s=50, label='Data Points', zorder=3)

# Parabolic Best Fit
ax.plot(x_smooth, y_smooth, color='tab:red', linewidth=2, linestyle='--',
        label=f'Parabolic Fit: y = {a:.2f}x² + {b:.2f}x + {c:.2f}')

# Titles and Axes
ax.set_title('Parabolic (Quadratic) Fit', fontsize=13, fontweight='bold')
ax.set_xlabel('X Axis')
ax.set_ylabel('Y Axis')
ax.grid(True, linestyle=':', alpha=0.7)
ax.legend(loc='upper left')

plt.tight_layout()
plt.show()