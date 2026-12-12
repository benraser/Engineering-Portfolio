import matplotlib.pyplot as plt
import numpy as np

# Data from Table 1: R = 100 ohms, C = 10 microFarad
freq_1 = np.array([10, 50, 100, 106, 111.1, 117, 500, 1000])
amp_1 = np.array([10, 9.2, 7.4, 7.3, 7.1, 6.8, 2.3, 1.4])

# Data from Table 2: R = 200 ohms, C = 10 microFarad
freq_2 = np.array([10, 50, 68, 71, 75, 100, 500, 1000])
amp_2 = np.array([9.7, 8, 7, 6.85, 6.7, 5.5, 1.5, 0.9])

# Sort data by frequency to ensure clean interpolation lines
idx_1 = np.argsort(freq_1)
freq_1, amp_1 = freq_1[idx_1], amp_1[idx_1]

idx_2 = np.argsort(freq_2)
freq_2, amp_2 = freq_2[idx_2], amp_2[idx_2]

# Create figure
plt.figure(figsize=(10, 6))

# Plot curves with semilog
plt.semilogx(freq_1, amp_1, marker='o', linestyle='-', linewidth=2, label='R = 100 $\\Omega$ (Table 1)')
plt.semilogx(freq_2, amp_2, marker='s', linestyle='-', linewidth=2, label='R = 200 $\\Omega$ (Table 2)')

plt.annotate('Cutoff Point: 111.1 Hz, 7.1 $V_{pp}$', 
             xy=(111.1, 7.1), xytext=(200, 8.0),
             arrowprops=dict(facecolor='blue', arrowstyle='->', lw=1.5),
             fontsize=10)

plt.annotate('Cutoff Point: 71 Hz, 6.85 $V_{pp}$', 
             xy=(71, 6.85), xytext=(20, 5.0),
             arrowprops=dict(facecolor='orange', arrowstyle='->', lw=1.5),
             fontsize=10)

# Formatting the plot
plt.title('Low-Pass Filter Measured Amplitude vs. Frequency', fontsize=14, fontweight='bold')
plt.xlabel('Frequency (Hz)', fontsize=12)
plt.ylabel('Amplitude ($V_{pp}$)', fontsize=12)

# Enable grid for both major and minor ticks on log scale
plt.grid(True, which="both", ls="--", alpha=0.6)
plt.legend(fontsize=11)
plt.tight_layout()

# Display the plot
plt.show()