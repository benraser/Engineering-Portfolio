import matplotlib.pyplot as plt
import numpy as np

# Data extracted from the laboratory measurements table
resistance = np.array([
    10,
    430,
    100,
    923,
    200,
    300,
    500,
    600,
    650,
    800,
    850,
    900,
    925,
    950,
    975,
    1000,
    1025,
    1050,
    1075,
    1080,
    1100,
    1150,
    1200,
    1500,
    1500,
    1750,
    2000,
    2333,
    5000,
    10000,
    100000,
    1000000,
    4000000,
])

voltage = np.array([
    -2.435,
    -1,
    -2.033,
    -0.1,
    -1.656,
    -1.3269,
    -0.687,
    -0.5787,
    -0.5,
    -0.273,
    -0.198,
    -0.131,
    -0.097,
    -0.0636,
    -0.03039,
    0.058,
    0.03187,
    0.062,
    0.09167,
    0.1,
    0.12,
    0.1759,
    0.2285,
    0.5,
    0.5018,
    0.6843,
    0.8389,
    1,
    1.6742,
    2.0546,
    2.4598,
    2.5045,
    2.508,
])

# Sort data by resistance for a proper sequential line plot on a log scale
sort_idx = np.argsort(resistance)
R_sorted = resistance[sort_idx]
V_sorted = voltage[sort_idx]

# Limit values from SHORT and OPEN states[cite: 2]
v_short = -2.51
v_open = +2.55

# Initialize plot figure
plt.figure(figsize=(10, 6))

# Plot measured data points (circles) connected with a line
plt.plot(
    R_sorted,
    V_sorted,
    marker='o',
    linestyle='-',
    color='tab:blue',
    label='Measured Voltage ($V_0$)',
)

# Plot dashed lines representing SHORT and OPEN limits[cite: 2]
plt.axhline(
    y=v_short,
    color='tab:red',
    linestyle='--',
    linewidth=1.5,
    label=f'SHORT Limit ({v_short} V)',
)
plt.axhline(
    y=v_open,
    color='tab:orange',
    linestyle='--',
    linewidth=1.5,
    label=f'OPEN Limit ({v_open} V)',
)

# Mark the bridge balance point (V_0 = 0 occurs between 975 and 1000 ohms, roughly ~988 ohms)
R_balance = 1000
V_balance = 0.0
plt.annotate(
    'Bridge Balanced\n($V_0 = 0$)',
    xy=(R_balance, V_balance),
    xytext=(250, 1.2),
    arrowprops=dict(facecolor='black', arrowstyle='->', lw=1.5),
    fontsize=10,
    fontweight='semibold',
)

# Formatting axes and title
plt.xscale('log')
plt.xlabel('Decade Box Resistance $R_2$ ($\Omega$)', fontsize=12)
plt.ylabel('Measured Voltage $V_0$ (V)', fontsize=12)
plt.title(
    'Wheatstone Bridge - Lab 6 - $V_0$ vs. $R_2$',
    fontsize=14,
    fontweight='bold',
)

# Grid and legend configuration
plt.grid(True, which='both', linestyle=':', alpha=0.7)
plt.legend(loc='lower right', frameon=True)

plt.tight_layout()
plt.show()