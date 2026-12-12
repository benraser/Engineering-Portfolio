import matplotlib.pyplot as plt

# Solar panel data extracted from the image
# Measured points (Voltage in V, Current in A) sorted by Voltage
data = [
    (0.00, 0.396),  # Short circuit point
    (0.4222, 0.321),
    (0.752, 0.310),
    (1.62, 0.313),
    (3.354, 0.323),
    (5.71, 0.319),
    (7.07, 0.260),
    (8.06, 0.316),
    (8.10, 0.276),
    (9.26, 0.330),
    (13.43, 0.337),
    (16.38, 0.325),
    (17.28, 0.292),
    (17.65, 0.257),
    (18.50, 0.256),
    (18.54, 0.236),
    (19.20, 0.192),
    (20.73, 0.000),  # Open circuit point
]

# Separate voltage (X-axis) and current (Y-axis)
voltage = [pt[0] for pt in data]
current = [pt[1] for pt in data]

# Key characteristic values
I_sc = 0.396  # Short-circuit current (Current when V = 0)
V_oc = 20.73  # Open-circuit voltage (Voltage when I = 0)

# Create plot
plt.figure(figsize=(9, 6))

# Plot data points as circles connected with a line
plt.plot(
    voltage,
    current,
    marker="o",
    linestyle="-",
    color="blue",
    label="I-V Curve Data",
)

# Reference line for Short-Circuit Current (I_sc)
plt.axhline(
    y=I_sc,
    color="red",
    linestyle="--",
    linewidth=1.5,
    label=f"$I_{{sc}}$ = {I_sc} A",
)

# Reference line for Open-Circuit Voltage (V_oc)
plt.axvline(
    x=V_oc,
    color="green",
    linestyle="--",
    linewidth=1.5,
    label=f"$V_{{oc}}$ = {V_oc} V",
)

# Graph formatting
plt.title("Solar Panel I-V Curve", fontsize=14, fontweight="bold")
plt.xlabel("Voltage (V)", fontsize=12)
plt.ylabel("Current (A)", fontsize=12)

# Set axis boundaries with padding
plt.xlim(-1, 22)
plt.ylim(-0.02, 0.45)

plt.grid(True, linestyle=":", alpha=0.7)
plt.legend(loc="lower left", fontsize=11)

plt.tight_layout()
plt.show()