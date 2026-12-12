import numpy as np
import matplotlib.pyplot as plt

# -----------------------------------------------------------------------------
# 1. LOAD DATA DIRECTLY FROM YOUR TXT FILE
# -----------------------------------------------------------------------------
# Replace 'tensile_data.txt' with the exact filename of your text file.
# The columns in your file are: [Time, Frame Disp, Extensometer Disp, Load]
data = np.loadtxt(r'C:\Users\benra\Downloads\hw 4 mats graphing\tensile_data.txt', skiprows=1) # skiprows=1 skips the header row

displacement = data[:, 2]  # Extensometer displacement (mm)
load = data[:, 3]          # Load (N)

# -----------------------------------------------------------------------------
# 2. SPECIMEN DIMENSIONS & CALCULATIONS (Problem 3)
# -----------------------------------------------------------------------------
w = 12.5          # Specimen width (mm)[cite: 8]
t = 3.175         # Specimen thickness (mm)[cite: 8]
A0 = w * t        # Initial cross-sectional area = 39.6875 mm^2
L0 = 25.0         # Extensometer gauge length (mm)[cite: 8]

strain = displacement / L0          # Engineering strain (mm/mm)
stress = load / A0                   # Engineering stress (MPa)

E = 68800.0                          # Young's modulus (~68.8 GPa)
uts_idx = np.argmax(stress)
uts_val = stress[uts_idx]            # Ultimate tensile strength
fracture_strain = strain[-1]        # Final strain at failure
fracture_stress = stress[-1]        # Final stress at failure
offset_strain = 0.002                # 0.2% offset

# -----------------------------------------------------------------------------
# 3. CONSTRUCTION LINES DATA
# -----------------------------------------------------------------------------
strain_elastic = np.linspace(0, 0.012, 100)
stress_elastic_line = E * strain_elastic
stress_offset_line = E * (strain_elastic - offset_strain)

# Elastic recovery unloading line at fracture
strain_unloading = np.array([fracture_strain - (fracture_stress / E), fracture_strain])
stress_unloading = np.array([0, fracture_stress])

# -----------------------------------------------------------------------------
# 4. SINGLE PLOT GENERATION
# -----------------------------------------------------------------------------
plt.figure(figsize=(10, 6))

# Plot all raw points smoothly with a thin line connecting them
plt.plot(strain, stress, '-', color='#1f77b4', linewidth=1.5, label='Al 6061-T6 Data')

# Construction & Reference Lines
plt.plot(strain_elastic, stress_elastic_line, 'b--', linewidth=1.5, label=f'Young\'s Modulus ($E$ = {E/1000:.1f} GPa)')
plt.plot(strain_elastic, stress_offset_line, 'g--', linewidth=1.5, label='0.2% Offset Yield Line')
plt.axhline(y=uts_val, color='red', linestyle=':', linewidth=1.2, label=f'Tensile Strength ($\sigma_{{UTS}}$ = {uts_val:.1f} MPa)')
plt.plot(strain_unloading, stress_unloading, 'k--', linewidth=1.5, label='Elastic Recovery Line')
plt.plot(fracture_strain, fracture_stress, 'rx', markersize=9, markeredgewidth=2, label=f'Fracture Point ({fracture_strain:.3f}, {fracture_stress:.1f} MPa)')

# Formatting layout
plt.title('Engineering Stress vs. Strain for Al 6061-T6', fontsize=13, fontweight='bold')
plt.xlabel('Engineering Strain, $\epsilon$ (mm/mm)', fontsize=11)
plt.ylabel('Engineering Stress, $\sigma$ (MPa)', fontsize=11)
plt.xlim(0, max(strain) * 1.05)
plt.ylim(0, max(stress) * 1.15)
plt.grid(True, linestyle=':', alpha=0.7)
plt.legend(loc='lower right', fontsize=9)

plt.tight_layout()
plt.show()
