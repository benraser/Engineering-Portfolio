import matplotlib.pyplot as plt


# Figures and Axes
fig, ax = plt.subplots(figsize=(8, 5), dpi=100)


# Define Data
x = [1, 2, 3, 4, 5, 6, 7]                            # example x data
y = [62.5, 65.0, 68.3, 64.1, 70.2, 72.8, 69.5]       # example y data 


# Plot data
ax.plot(x, y, label='LABEL HERE', color='#1f77b4', linewidth=2) # change line width to change the width of the line


# Titles and Labels
ax.set_title('Insert Title Name', fontsize=14, fontweight='bold')
ax.set_xlabel('X Axis', fontsize=12)
ax.set_ylabel('Y Axis', fontsize=12)

#Grid and Legend
ax.grid(True, linestyle='--', alpha=0.6) 
ax.legend(loc='upper left', frameon=True)
plt.tight_layout()


plt.show()