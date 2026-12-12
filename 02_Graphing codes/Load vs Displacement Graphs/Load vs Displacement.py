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

DISPLACEMENT_KEYWORD = "Position("
LOAD_KEYWORD = "Load("
FRACTURE_FRACTION = 0.5


def find_column(df, keyword):
    matches = [c for c in df.columns if keyword.lower() in str(c).lower()]
    if not matches:
        raise KeyError(
            f"No column header contains '{keyword}'. Headers found: {list(df.columns)}"
        )
    return matches[0]


for idx, filepath in enumerate(data_files):
    base_filename = os.path.basename(filepath)
    clean_label = material_labels[base_filename]
    line_color = plot_colors[idx % len(plot_colors)]

    df = pd.read_csv(filepath, header=0)

    disp_col = find_column(df, DISPLACEMENT_KEYWORD)
    load_col = find_column(df, LOAD_KEYWORD)

    displacement = pd.to_numeric(df[disp_col], errors="coerce")
    load = pd.to_numeric(df[load_col], errors="coerce")

    valid = pd.DataFrame({"disp": displacement, "load": load}).dropna()
    displacement = valid["disp"].reset_index(drop=True)
    load = valid["load"].reset_index(drop=True)

    above = np.where(load > 10)[0]
    if len(above) == 0:
        raise ValueError(f"Load never exceeds 10 N in {base_filename}")
    start_idx = above[0]
    displacement = displacement.iloc[start_idx:].reset_index(drop=True)
    load = load.iloc[start_idx:].reset_index(drop=True)

    peak_idx = int(np.argmax(load))
    peak_load = load.iloc[peak_idx]
    broken = np.where(load.iloc[peak_idx:] < FRACTURE_FRACTION * peak_load)[0]
    if len(broken) == 0:
        raise ValueError(f"Fracture fraction threshold not reached in {base_filename}")
    end_idx = peak_idx + broken[0]
    displacement = displacement.iloc[:end_idx].reset_index(drop=True)
    load = load.iloc[:end_idx].reset_index(drop=True)

    displacement = displacement - displacement.iloc[0]

    peak_idx = int(np.argmax(load))
    failure_load = load.iloc[peak_idx]
    failure_elongation = displacement.iloc[peak_idx]

    plt.figure(figsize=(8, 5))
    plt.plot(
        displacement,
        load,
        color=line_color,
        linewidth=2,
        label=f"Specimen: {clean_label}",
    )
    plt.scatter(
        failure_elongation,
        failure_load,
        color="red",
        zorder=5,
        label=f"Max Load: {failure_load:.2f} N",
    )
    plt.annotate(
        f"Peak: ({failure_elongation:.2f} mm, {failure_load:.2f} N)",
        xy=(failure_elongation, failure_load),
        xytext=(-90, -60),
        textcoords="offset points",
        arrowprops=dict(facecolor="yellow", shrink=0.05, width=1, headwidth=6),
    )

    plt.title(
        f"Load vs. Displacement Diagram\nMaterial: {clean_label}", fontsize=12
    )
    plt.xlabel("Displacement / Elongation (mm)", fontsize=10)
    plt.ylabel("Load / Force (N)", fontsize=10)
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.legend(loc="lower right")
    plt.tight_layout()
    plt.show()
