import matplotlib.pyplot as plt 
import numpy as np

dist_in = np.array([0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875, 1.0, 1.125, 1.25, 1.375, 1.5, 1.625, 1.75, 1.875, 2.0])
hrc = np.array([31.75, 30.0, 19.75, 22.0, 11.25, 16.25, 14.5, 14.5, 15.25, 14.5, 15.25, 11.0, 12.25, 12.75, 13.0, 12.25])

fig, ax1 = plt.subplots(figsize=(9, 5), dpi=150)
ax1.plot(dist_in, hrc, 'o-', color='#1f77b4', linewidth=2, label='AISI 4130')
ax1.set_xlabel('Distance from Quenched End (in)')
ax1.set_ylabel('Hardness (HRC)')
ax1.set_ylim(0, 45)
ax1.grid(True, linestyle='--', alpha=0.6)

ax2 = ax1.twiny()
ax2.set_xlim(ax1.get_xlim())
ax2.set_xticks(dist_in)
ax2.set_xticklabels([f"{int(d*16)}" for d in dist_in], rotation=45, fontsize=8)
ax2.set_xlabel('Jominy Position (1/16 in.)')

plt.title('Jominy Hardenability Curve — AISI 4130', pad=20, fontweight='bold')
plt.tight_layout()
plt.show()