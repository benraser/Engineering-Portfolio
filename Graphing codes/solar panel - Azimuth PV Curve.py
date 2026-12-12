import matplotlib.pyplot as plt

# Data extracted from the Azimuth Angle section
azimuth_angles = [-180, -90, -45, 0, 45, 90, 180]
voltage = [1.3, 5.3, 10.1, 15.1, 10.5, 5.9, 1.3]       # Volts
current = [0.06, 0.22, 0.413, 0.613, 0.43, 0.28, 0.06] # Amperes

# Calculate delivered power (P = V * I) in Watts
power = [v * i for v, i in zip(voltage, current)]

# Create the plot
plt.figure(figsize=(8, 5))
plt.plot(azimuth_angles, power, marker='o', color='b', linestyle='-', linewidth=2, label='Delivered Power')

# Formatting and Labels
plt.title('Delivered Panel Power vs. Azimuth Orientation', fontsize=14, pad=12)
plt.xlabel('Azimuth Angle (Degrees)', fontsize=12)
plt.ylabel('Power (Watts)', fontsize=12)
plt.xticks(azimuth_angles, ['-180°', '-90°', '-45°', '0°\n(Direct)', '+45°', '90°', '180°'])
plt.grid(True, linestyle='--', alpha=0.7)

# Annotate data values above markers
for angle, p in zip(azimuth_angles, power):
    plt.annotate(f'{p:.2f}W', 
                 (angle, p), 
                 textcoords="offset points", 
                 xytext=(0, 8), 
                 ha='center', 
                 fontsize=9)

# Adjust y-axis limit to accommodate labels
plt.ylim(0, max(power) * 1.15)

plt.tight_layout()
plt.show()