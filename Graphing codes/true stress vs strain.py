import os
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

folder = r"C:\Users\benra\Downloads\ME2111A__Materials_and_Mech._Lab_Fall__Lab_5_Data (1)"
data_files = [
    os.path.join(folder, "4130Quenched.steps.tracking.csv"),
    os.path.join(folder, "4130QuenchedTempered.steps.tracking.csv"),
    os.path.join(folder, "4130Untreated.steps.tracking.csv"),
    os.path.join(folder, "6061T6Aluminum.steps.tracking.csv"),
]

material_labels = {
    "4130Quenched.steps.tracking.csv": "4130 Steel - Quenched",
    "4130QuenchedTempered.steps.tracking.csv": "4130 Steel - Quenched & Tempered",
    "4130Untreated.steps.tracking.csv": "4130 Steel - Untreated",
    "6061T6Aluminum.steps.tracking.csv": "6061-T6 Aluminum",
}

plot_colors = ["blue", "green", "crimson", "purple"]

specimen_dimensions_in = {
    "4130Quenched.steps.tracking.csv": {"W0": 0.1215, "T0": 0.532},
    "4130QuenchedTempered.steps.tracking.csv": {"W0": 0.1185, "T0": 0.529},
    "4130Untreated.steps.tracking.csv": {"W0": 0.1235, "T0": 0.532},
    "6061T6Aluminum.steps.tracking.csv": {"W0": 0.1207, "T0": 0.5327},
}

specimen_final_dimensions_in = {
    "4130Quenched.steps.tracking.csv": {"Wf": 0.1068, "Tf": 0.4762},
    "4130QuenchedTempered.steps.tracking.csv": {"Wf": 0.085, "Tf": 0.4275},
    "4130Untreated.steps.tracking.csv": {"Wf": 0.081, "Tf": 0.426},
    "6061T6Aluminum.steps.tracking.csv": {"Wf": 0.0998, "Tf": 0.4523},
}

IN_TO_MM = 25.4
LOAD_KEYWORD = "Load("
STRAIN_KEYWORD = "Extensometer"
FRACTURE_FRACTION = 0.5


def find_column(df, keyword):
    matches = [c for c in df.columns if keyword.lower() in str(c).lower()]
    if not matches:
        raise KeyError(
            f"No column header contains '{keyword}'. Headers found: {list(df.columns)}"
        )
    return matches[0]


def load_curve(filepath, a0_mm2):
    df = pd.read_csv(filepath, header=0)

    load_col = find_column(df, LOAD_KEYWORD)
    strain_col = find_column(df, STRAIN_KEYWORD)

    valid = (
        pd.DataFrame(
            {
                "load": pd.to_numeric(df[load_col], errors="coerce"),
                "strain": pd.to_numeric(df[strain_col], errors="coerce"),
            }
        )
        .dropna()
        .reset_index(drop=True)
    )
    load = valid["load"].to_numpy()
    strain = valid["strain"].to_numpy()

    above = np.where(load > 10)[0]
    start = above[0] if len(above) else 0
    load, strain = load[start:], strain[start:]

    peak = int(np.argmax(load))
    below = np.where(load[peak:] < FRACTURE_FRACTION * load[peak])[0]
    end = peak + below[0] if len(below) else len(load)
    load, strain = load[:end], strain[:end]

    eng_strain = (strain - strain[0]) / 100.0 
    eng_stress = load / a0_mm2 
    return eng_strain, eng_stress


def true_curve(eps, sig, a0_mm2, af_mm2):
    uts_idx = int(np.argmax(sig))
    eps_u, sig_u = eps[: uts_idx + 1], sig[: uts_idx + 1]

    true_strain = np.log1p(eps_u)
    true_stress = sig_u * (1.0 + eps_u)

    if af_mm2 is None:
        raise ValueError("Final dimensions cannot be None.")
    if af_mm2 >= a0_mm2:
        raise ValueError("Final area (Af) must be smaller than initial area (A0).")

    fracture_strain = np.log(a0_mm2 / af_mm2)
    neck_strain = true_strain[-1]

    if fracture_strain <= neck_strain:
        raise ValueError("Fracture strain cannot be less than or equal to necking strain.")

    force_f = sig[-1] * a0_mm2
    fracture_stress = force_f / af_mm2
    reduction_area_pct = (a0_mm2 - af_mm2) / a0_mm2 * 100.0

    return {
        "true_strain": true_strain,
        "true_stress": true_stress,
        "neck_strain": neck_strain,
        "neck_stress": true_stress[-1],
        "fracture_strain": fracture_strain,
        "fracture_stress": fracture_stress,
        "reduction_area_pct": reduction_area_pct,
    }


def plot_true(eps, sig, res, label, color):
    fig, ax = plt.subplots(figsize=(12, 6.5), constrained_layout=True)

    ax.plot(eps, sig, color=color, alpha=0.35, linewidth=1.5,
            label="Engineering stress-strain (for comparison)")

    ax.plot(res["true_strain"], res["true_stress"], color=color, linewidth=2.5,
            label="True stress-strain (uniform deformation, up to UTS)")

    ax.scatter(res["neck_strain"], res["neck_stress"], marker="^", s=90,
               color="black", zorder=6,
               label=(f"Onset of necking (max load): "
                      f"$\\sigma_T$ = {res['neck_stress']:.1f} MPa, "
                      f"$\\epsilon_T$ = {res['neck_strain']:.4f}"))

    ax.plot([res["neck_strain"], res["fracture_strain"]],
            [res["neck_stress"], res["fracture_stress"]],
            linestyle="--", color=color, linewidth=2,
            label="Post-necking (approximated by straight line)")
    
    ax.scatter(res["fracture_strain"], res["fracture_stress"], marker="X",
               s=110, color="red", edgecolor="black", zorder=6,
               label=(f"Fracture (final area): "
                      f"$\\sigma_T$ = {res['fracture_stress']:.1f} MPa, "
                      f"$\\epsilon_T$ = {res['fracture_strain']:.4f}"))
    
    ax.plot([], [], " ",
            label=f"Reduction in area: {res['reduction_area_pct']:.1f} %")

    ax.set_title(
        "True Stress vs. True Strain\n"
        f"Material: {label}",
        fontsize=12,
    )
    ax.set_xlabel(r"True Strain ($\epsilon_T$ [mm/mm])", fontsize=10)
    ax.set_ylabel(r"True Stress ($\sigma_T$ [MPa])", fontsize=10)
    ax.grid(True, linestyle="--", alpha=0.6)
    ax.set_xlim(left=0)
    ax.set_ylim(bottom=0)
    ax.legend(loc="upper left", bbox_to_anchor=(1.01, 1.0), fontsize=9,
              title="True stress-strain results", frameon=True)
    plt.show()


results = []

for idx, filepath in enumerate(data_files):
    base_filename = os.path.basename(filepath)
    clean_label = material_labels.get(base_filename, base_filename)
    line_color = plot_colors[idx % len(plot_colors)]

    dims = specimen_dimensions_in[base_filename]
    a0_mm2 = (dims["W0"] * IN_TO_MM) * (dims["T0"] * IN_TO_MM)

    fdims = specimen_final_dimensions_in.get(base_filename, {})
    wf, tf = fdims.get("Wf"), fdims.get("Tf")
    af_mm2 = (wf * IN_TO_MM) * (tf * IN_TO_MM) if (wf and tf) else None

    eps, sig = load_curve(filepath, a0_mm2)
    res = true_curve(eps, sig, a0_mm2, af_mm2)
    plot_true(eps, sig, res, clean_label, line_color)

    results.append(
        {
            "Specimen": clean_label,
            "A0 (mm^2)": a0_mm2,
            "Af (mm^2)": af_mm2,
            "Necking true strain": res["neck_strain"],
            "Necking true stress (MPa)": res["neck_stress"],
            "Fracture true strain": res["fracture_strain"],
            "Fracture true stress (MPa)": res["fracture_stress"],
            "Reduction in area (%)": res["reduction_area_pct"],
        }
    )

if results:
    pd.set_option("display.width", 250)
    pd.set_option("display.max_columns", None)
    print("\n===== True stress-strain results =====")
    print(pd.DataFrame(results).set_index("Specimen").round(4).to_string())