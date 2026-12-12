import matplotlib.pyplot as plt

# Solar panel data extracted from the table
# Tuple structure: (Voltage in V, Power in W)
raw_data = [
    (0.00, 0.000000),  # Short circuit (P = 0)
    (0.4222, 0.135526),
    (0.752, 0.233120),
    (1.62, 0.507060),
    (3.354, 1.083342),
    (5.71, 1.821490),
    (7.07, 1.838200),
    (8.06, 2.546960),
    (8.10, 2.235600),
    (9.26, 3.055800),
    (13.43, 4.525910),
    (16.38, 5.323500),  # Peak Power Point
    (17.28, 5.045760),
    (17.65, 4.536050),
    (18.50, 4.736000),
    (18.54, 4.375440),
    (19.20, 3.686400),
    (20.73, 0.000000),  # Open circuit (P = 0)
]

# Sort data points sequentially by voltage
sorted_data = sorted(raw_data, key=lambda x: x[0])
voltage = [pt[0] for pt in sorted_data]
power = [pt[1] for pt in sorted_data]

# Identify Maximum Power Point (MPP)
max_power_pt = max(sorted_data, key=lambda x: x[1])
v_mpp, p_mpp = max_power_pt

# Create plot
plt.figure(figsize=(9, 6))

# Plot P-V curve with circular markers connected by lines
plt.plot(
    voltage,
    power,
    marker="o",
    linestyle="-",
    color="darkorange",
    linewidth=2,
    markersize=6,
    label="P-V Curve Data",
)

# Highlight Maximum Power Point (MPP)
plt.plot(
    v_mpp,
    p_mpp,
    marker="*",
    color="red",
    markersize=14,
    label=f"Peak Power Point ({v_mpp:.2f} V, {p_mpp:.2f} W)",
)

# Annotate Peak Power Point on graph
plt.annotate(
    f"$P_{{max}} = {p_mpp:.2f}\\text{{ W}}$\n($V_{{max}} = {v_mpp:.2f}\\text{{ V}}$)",
    xy=(v_mpp, p_mpp),
    xytext=(v_mpp - 4, p_mpp - 1.8),
    arrowprops=dict(facecolor="black", shrink=0.08, width=1, headwidth=6),
    fontsize=10,
    fontweight="bold",
    bbox=dict(boxstyle="round,pad=0.3", fc="yellow", alpha=0.5),
)

# Labels, Title, and Styling
plt.title("Solar Panel P-V Curve", fontsize=14, fontweight="bold")
plt.xlabel("Voltage (V)", fontsize=12)
plt.ylabel("Power (W)", fontsize=12)

plt.xlim(-1, 22)
plt.ylim(-0.2, 6.0)
plt.grid(True, linestyle=":", alpha=0.7)
plt.legend(loc="upper left", fontsize=11)

plt.tight_layout()
plt.show()