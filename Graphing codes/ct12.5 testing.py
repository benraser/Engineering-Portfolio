import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


STAGE3_CSV = r'C:\Users\benra\Downloads\Stage3,Ramp_to_20kN.csv'

# CT12.5 Specimen Geometry (ASTM E399, smooth sidewalls: B = B_N = W/2)
B_MM = 12.5          # Specimen thickness (mm)
W_MM = 25.0          # Specimen width from pin centerline to back edge (mm)

# Fatigue Pre-Cracking Parameters (Part A)
R_RATIO = 0.1        # Load ratio (P_min / P_max)
P_MAX_STAGE1_N = 6000.0  # Stage 1 max cyclic load (6 kN)
P_MAX_STAGE2_N = 4000.0  # Stage 2 max cyclic load (4 kN, a = 10 to 15 mm)

# Measured total crack length at end of Stage 2 (average of center & 1/4 points)
A_MEASURED_MM = 15.0

# Stage 3 Linear-Elastic Fit Bounds
FIT_LOW_FRAC = 0.20
FIT_HIGH_FRAC = 0.60
ZERO_OFFSET_CMOD = True 


# ASTM E399 EQUATIONS (CT Specimen, Smooth Sidewalls B = B_N)
def astm_f(a_over_w):
    #ASTM E399 Eq. (A4.2) geometric shape factor f(a/W) for C(T) specimens
    x = np.asarray(a_over_w, dtype=float)
    num = (2.0 + x) * (
        0.886
        + 4.64 * x
        - 13.32 * (x ** 2)
        + 14.72 * (x ** 3)
        - 5.6 * (x ** 4)
    )
    den = (1.0 - x) ** 1.5
    return num / den


def calc_K_MPa_sqrt_m(P_N, a_mm, B_mm=B_MM, W_mm=W_MM):
    """
    ASTM E399 Eq. (A4.1): K = (P / (B * sqrt(W))) * f(a/W) for B = B_N.
    Inputs: P in N; a, B, W in mm. Returns K in MPa*sqrt(m).
    """
    B_m = B_mm * 1e-3
    W_m = W_mm * 1e-3
    f_val = astm_f(np.asarray(a_mm, dtype=float) / W_mm)
    K_Pa_sqrt_m = (P_N / (B_m * np.sqrt(W_m))) * f_val
    return K_Pa_sqrt_m / 1e6


def calc_delta_K(P_max_N, a_mm, R=R_RATIO):
    # Calculates fatigue stress intensity range ΔK = K_max * (1 - R) in MPa*sqrt(m).
    return calc_K_MPa_sqrt_m(P_max_N, a_mm) * (1.0 - R)


# GRAPH 1: delta K vs. Crack Length (a = 10 mm to 15 mm)
a_vals = np.linspace(10.0, 15.0, 200)
dK_stage1 = calc_delta_K(P_MAX_STAGE1_N, a_vals)
dK_stage2 = calc_delta_K(P_MAX_STAGE2_N, a_vals)

dK_s1_end = calc_delta_K(P_MAX_STAGE1_N, 10.0)
dK_s2_start = calc_delta_K(P_MAX_STAGE2_N, 10.0)
dK_s2_end = calc_delta_K(P_MAX_STAGE2_N, 15.0)

fig1, ax1 = plt.subplots(figsize=(8.5, 5.5))
ax1.plot(
    a_vals, dK_stage2, color='#d62728', linewidth=2.5,
    label=f'Stage 2 Load: $P_{{max}} = {P_MAX_STAGE2_N/1000:.0f}$ kN ($R = {R_RATIO}$)'
)
ax1.plot(
    a_vals, dK_stage1, color='#1f77b4', linestyle='--', linewidth=1.8, alpha=0.85,
    label=f'Stage 1 Reference: $P_{{max}} = {P_MAX_STAGE1_N/1000:.0f}$ kN ($R = {R_RATIO}$)'
)

# Mark key transition & endpoint values
ax1.scatter([10.0, 10.0, 15.0], [dK_s1_end, dK_s2_start, dK_s2_end],
            color='black', zorder=5, s=45)

ax1.annotate(
    f'End of Stage 1\n(10 mm, {dK_s1_end:.2f} MPa√m)',
    xy=(10.0, dK_s1_end), xytext=(10.2, dK_s1_end + 6.0),
    arrowprops=dict(arrowstyle='->', color='black')
)
ax1.annotate(
    f'End of Stage 2\n(15 mm, {dK_s2_end:.2f} MPa√m)',
    xy=(15.0, dK_s2_end), xytext=(12.8, dK_s2_end + 0.0),
    arrowprops=dict(arrowstyle='->', color='black')
)

ax1.annotate(
    f'Start of Stage 2\n(10 mm, {dK_s2_start:.2f} MPa√m)',
    xy=(10.0, dK_s2_start), xytext=(10.6, dK_s2_start + 4.0),
    arrowprops=dict(arrowstyle='->', color='black')
)

ax1.set_title('Fatigue Pre-Cracking: Stress Intensity Range ($\\Delta K$) vs. Crack Length ($a$)')
ax1.set_xlabel('Crack Length, $a$ (mm)')
ax1.set_ylabel('Stress Intensity Factor Range, $\\Delta K$ (MPa$\\sqrt{\\mathrm{m}}$)')
ax1.set_xlim(9.8, 15.3)
ax1.grid(True, linestyle='--', alpha=0.6)
ax1.legend(loc='upper left')
fig1.tight_layout()
fig1.savefig('Graph1_DeltaK_vs_a.png', dpi=300)

print("=== PART A / GUIDELINE 1.1: FATIGUE PRE-CRACKING ===")
print(f"Stage 1 end   (a = 10 mm, Pmax = 6 kN): ΔK = {dK_s1_end:.2f} MPa√m")
print(f"Stage 2 start (a = 10 mm, Pmax = 4 kN): ΔK = {dK_s2_start:.2f} MPa√m")
print(f"Stage 2 end   (a = 15 mm, Pmax = 4 kN): ΔK = {dK_s2_end:.2f} MPa√m\n")


# HELPER FUNCTIONS FOR INSTRON WAVEMATRIX CSV FILES

def load_instron_csv(filepath):
    #Detects column header row in an Instron CSV export and strips unit rows
    header_row = 0
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        for i, line in enumerate(f):
            if any(k in line for k in ['Load', 'Total Time', 'CMOD', 'Strain', 'Position']):
                header_row = i
                break

    df = pd.read_csv(filepath, skiprows=header_row)
    df.columns = [str(c).strip() for c in df.columns]
    for col in df.columns:
        df[col] = pd.to_numeric(df[col], errors='coerce')
    return df.dropna(how='all').reset_index(drop=True)


def find_column(df, keywords):
    # Returns the first column name containing any keyword
    for kw in keywords:
        for col in df.columns:
            if kw.lower() in col.lower():
                return col
    raise KeyError(
        f"No column matched {keywords}. Available columns: {list(df.columns)}"
    )


# GRAPH 2: STAGE 3 LOAD vs. CMOD WITH 95% SECANT METHOD (ASTM E399)
try:
    df3 = load_instron_csv(STAGE3_CSV)
    print("Stage 3 CSV columns detected:", list(df3.columns))

    load_col = find_column(df3, ['Load', 'Force'])
    # Prefer clip-gage CMOD/Strain channel over actuator Position
    cmod_col = find_column(df3, ['CMOD', 'Clip', 'Tensile strain', 'Strain', 'Extension', 'Position'])

    df3 = df3[[cmod_col, load_col]].dropna().reset_index(drop=True)

    # Zero-offset CMOD if needed
    cmod_raw = df3[cmod_col].values.astype(float)
    cmod_all = cmod_raw - cmod_raw[0] if ZERO_OFFSET_CMOD else cmod_raw.copy()
    load_all = df3[load_col].values.astype(float)



    # Locate peak load P_max and trim runaway post-fracture actuator points
    p_max_idx = int(np.argmax(load_all))
    p_max = load_all[p_max_idx]
    cmod_at_pmax = cmod_all[p_max_idx]

    # Isolate the final loading ramp (start from the lowest load point before P_max)
    start_idx = int(np.argmin(load_all[:p_max_idx + 1]))
    cmod_all = cmod_all[start_idx:] - cmod_all[start_idx]
    load_all = load_all[start_idx:]

    # Re-locate P_max on the trimmed arrays
    p_max_idx = int(np.argmax(load_all))
    p_max = load_all[p_max_idx]
    cmod_at_pmax = cmod_all[p_max_idx]

    post_peak_loads = load_all[p_max_idx:]
    drop_indices = np.where(post_peak_loads < 0.20 * p_max)[0]
    if len(drop_indices) > 0:
        cutoff_idx = p_max_idx + int(drop_indices[0])
    else:
        cutoff_idx = len(load_all) - 1

    cmod_plot = cmod_all[:cutoff_idx + 1]
    load_plot = load_all[:cutoff_idx + 1]

    # Isolate loading portion up to P_max for linear fit & ASTM E399 95% secant
    cmod_pre = cmod_all[:p_max_idx + 1]
    load_pre = load_all[:p_max_idx + 1]

    elastic_mask = (load_pre >= FIT_LOW_FRAC * p_max) & (load_pre <= FIT_HIGH_FRAC * p_max)
    if np.sum(elastic_mask) < 3:
        raise ValueError(
            "Too few points in the elastic fit window. Adjust FIT_LOW_FRAC / FIT_HIGH_FRAC."
        )

    slope, intercept = np.polyfit(cmod_pre[elastic_mask], load_pre[elastic_mask], 1)
    x_origin = -intercept / slope
    secant_slope = 0.95 * slope

    # Compute P_5: exact crossing where loading curve falls below the 95% secant line
    secant_at_pre = secant_slope * (cmod_pre - x_origin)
    diff = load_pre - secant_at_pre
    fit_end_idx = int(np.where(elastic_mask)[0][-1])

    crossing_idx = None
    for i in range(max(1, fit_end_idx), len(load_pre)):
        if diff[i] <= 0 and diff[i - 1] > 0:
            crossing_idx = i
            break

    if crossing_idx is not None:
        # Linear interpolation between adjacent points around the 95% secant crossing
        t = diff[crossing_idx - 1] / (diff[crossing_idx - 1] - diff[crossing_idx])
        cmod_5 = cmod_pre[crossing_idx - 1] + t * (cmod_pre[crossing_idx] - cmod_pre[crossing_idx - 1])
        p_5 = load_pre[crossing_idx - 1] + t * (load_pre[crossing_idx] - load_pre[crossing_idx - 1])

        # ASTM E399 rule: if a higher peak precedes P_5, that peak is P_Q (Type II)
        preceding_max_idx = int(np.argmax(load_pre[:crossing_idx]))
        if load_pre[preceding_max_idx] > p_5:
            p_q = load_pre[preceding_max_idx]
            cmod_q = cmod_pre[preceding_max_idx]
            curve_type = "Type II (peak load occurs before 95% secant intersection)"
        else:
            p_q = p_5
            cmod_q = cmod_5
            curve_type = "Type I (smooth deviation across 95% secant before Pmax)"
    else:
        # Curve reaches P_max and fails completely before crossing 95% secant (Type III)
        p_q = p_max
        cmod_q = cmod_at_pmax
        curve_type = "Type III (brittle failure prior to 95% secant intersection)"

    # Build tangent & 95% secant lines for plotting
    x_line_max = min(np.max(cmod_plot) * 1.05, x_origin + (p_max * 1.08) / secant_slope)
    x_line = np.linspace(max(0.0, x_origin), x_line_max, 200)
    y_tangent = slope * (x_line - x_origin)
    y_secant = secant_slope * (x_line - x_origin)

    # Plot Stage 3 Load vs. CMOD
    fig2, ax2 = plt.subplots(figsize=(8.5, 5.5))
    ax2.plot(cmod_plot, load_plot, color='#1f77b4', linewidth=1.8, label='Experimental Data')
    ax2.plot(
        x_line[y_tangent <= p_max * 1.08], y_tangent[y_tangent <= p_max * 1.08],
        color='black', linestyle=':', linewidth=1.3, alpha=0.7,
        label=f'Initial Linear Slope ($m = {slope:.1f}$ N/mm)'
    )
    ax2.plot(
        x_line[y_secant <= p_max * 1.08], y_secant[y_secant <= p_max * 1.08],
        color='#555555', linestyle='--', linewidth=2.0,
        label=f'95% Secant Line ($0.95m = {secant_slope:.1f}$ N/mm)'
    )

    ax2.scatter([cmod_q], [p_q], color='#d62728', zorder=6, s=70,
                label=f'$P_Q = {p_q:.1f}$ N')
    ax2.scatter([cmod_at_pmax], [p_max], color='#2ca02c', zorder=6, s=70,
                label=f'$P_{{max}} = {p_max:.1f}$ N')


    ax2.set_xlabel('CMOD (mm)')   # Change to 'CMOD (%)' if CSV units are %
    ax2.set_ylabel('Load (N)')
    ax2.set_xlim(0, 10)

    ax2.set_title('Stage 3: Load vs. CMOD ($K_{Ic}$ Fracture Toughness Test)')
    ax2.set_ylim(bottom=0, top=p_max * 1.12)
    ax2.grid(True, linestyle='--', alpha=0.6)
    ax2.legend(loc='lower right')
    fig2.tight_layout()
    fig2.savefig('Graph2_Stage3_Load_vs_CMOD.png', dpi=300)

    # Guideline 2.2 & 2.3 Calculations
    ratio = p_max / p_q
    is_valid = ratio <= 1.10
    K_Q = calc_K_MPa_sqrt_m(p_q, A_MEASURED_MM)

    print("\n=== GUIDELINES 2.1 - 2.3: STAGE 3 K_Ic EXPERIMENT ===")
    print(f"Curve classification : {curve_type}")
    print(f"Initial linear slope : {slope:.2f} N/mm")
    print(f"95% secant slope     : {secant_slope:.2f} N/mm")
    print(f"P_Q                  : {p_q:.2f} N (at CMOD = {cmod_q:.4f} mm)")
    print(f"P_max                : {p_max:.2f} N (at CMOD = {cmod_at_pmax:.4f} mm)")
    print(f"P_max / P_Q          : {ratio:.3f} -> {'VALID (<= 1.10)' if is_valid else 'INVALID (> 1.10)'}")
    print(f"Provisional K_Q (a = {A_MEASURED_MM:.2f} mm): {K_Q:.2f} MPa√m")
    print(f"Comparison vs Stage 2 max ΔK ({dK_s2_end:.2f} MPa√m): ΔK_max / K_Q = {dK_s2_end / K_Q:.2f}")

except FileNotFoundError:
    print(f"File not found: '{STAGE3_CSV}'. Update STAGE3_CSV at the top of the script.")

plt.show()