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

IN_TO_MM = 25.4
LOAD_KEYWORD = "Load("
STRAIN_KEYWORD = "Extensometer"
FRACTURE_FRACTION = 0.5
ELASTIC_FIT_RANGE = (0.10, 0.50)
PL_TOLERANCE = 0.01
OFFSET_STRAIN = 0.002

STAT_GROUPS = {
    "All specimens": list(material_labels.values()),
    "4130 steels only": [v for v in material_labels.values() if v.startswith("4130")],
}

PROPS = [
    "E (GPa)",
    "Proportional limit (MPa)",
    "Yield strength, 0.2% offset (MPa)",
    "UTS (MPa)",
    "Failure stress (MPa)",
    "Max strain / elongation (%)",
    "Modulus of resilience (MJ/m^3)",
]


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
    if len(above) == 0:
        raise ValueError("Load never exceeds 10 N.")
    start = above[0]
    load, strain = load[start:], strain[start:]

    peak = int(np.argmax(load))
    below = np.where(load[peak:] < FRACTURE_FRACTION * load[peak])[0]
    if len(below) == 0:
        raise ValueError("Fracture fraction threshold not reached.")
    end = peak + below[0]
    load, strain = load[:end], strain[:end]

    eng_strain = (strain - strain[0]) / 100.0
    eng_stress = load / a0_mm2
    return eng_strain, eng_stress


def analyze_curve(eps, sig):
    uts_idx = int(np.argmax(sig))
    uts = sig[uts_idx]

    in_range = np.where(
        (sig >= ELASTIC_FIT_RANGE[0] * uts)
        & (sig <= ELASTIC_FIT_RANGE[1] * uts)
        & (np.arange(len(sig)) < uts_idx)
    )[0]
    run = []
    for k in in_range:
        if run and k != run[-1] + 1:
            break
        run.append(k)
    if len(run) < 3:
        raise ValueError("Insufficient points found in the elastic fit range.")
    run = np.array(run)
    E, b = np.polyfit(eps[run], sig[run], 1)
    x0 = -b / E

    dev = (E * eps + b) - sig
    j = run[0]
    while j < uts_idx and dev[j] <= PL_TOLERANCE * uts:
        j += 1
    pl_idx = max(j - 1, run[0])

    f = sig - (E * (eps - OFFSET_STRAIN) + b)
    cross = np.where((f[1:] <= 0) & (f[:-1] > 0))[0]
    cross = cross[cross >= run[0]]
    if len(cross) == 0:
        raise ValueError("Could not find 0.2% offset yield strength crossing.")
    i = cross[0]
    t = f[i] / (f[i] - f[i + 1])
    ys_eps = eps[i] + t * (eps[i + 1] - eps[i])
    ys_sig = sig[i] + t * (sig[i + 1] - sig[i])

    ur = ys_sig**2 / (2.0 * E)

    return {
        "E": E,
        "b": b,
        "x0": x0,
        "pl_eps": eps[pl_idx],
        "pl_sig": sig[pl_idx],
        "ys_eps": ys_eps,
        "ys_sig": ys_sig,
        "uts_eps": eps[uts_idx],
        "uts_sig": uts,
        "fail_eps": eps[-1],
        "fail_sig": sig[-1],
        "max_strain_pct": eps[-1] * 100.0,
        "ur": ur,
    }


def draw_features(ax, eps, sig, r, color, main):
    E, b, x0 = r["E"], r["b"], r["x0"]
    L = (lambda s: s) if main else (lambda s: None)

    ax.plot(eps, sig, color=color, linewidth=2, zorder=3)
    if not main:
        ax.plot(eps, sig, ".", color=color, markersize=5, zorder=4)

    top = r["ys_sig"]
    x_top = (1.05 * top - b) / E

    xf = np.array([x0, x_top])
    ax.plot(xf, E * xf + b, "--", color="dimgray", linewidth=1.2, zorder=2,
            label=L(f"Elastic fit (E = {E / 1000:.1f} GPa)"))
    
    xo = xf + OFFSET_STRAIN
    ax.plot(xo, E * (xo - OFFSET_STRAIN) + b, "-.", color="black", linewidth=1.2,
            zorder=2, label=L("0.2% offset line"))
    x1 = (r["ys_sig"] - b) / E
    ax.fill([x0, x1, x1], [0, r["ys_sig"], 0], color="orange", alpha=0.35,
            zorder=1, label=L(f"Modulus of resilience: {r['ur']:.3f} MJ/m$^3$"))

    ax.scatter(r["pl_eps"], r["pl_sig"], marker="o", s=60, color="orange",
               edgecolor="black", zorder=6,
               label=L(f"Proportional limit: {r['pl_sig']:.1f} MPa"))
    ax.scatter(r["ys_eps"], r["ys_sig"], marker="s", s=60, color="gold",
               edgecolor="black", zorder=6,
               label=L(f"Yield strength (0.2% offset): {r['ys_sig']:.1f} MPa"))
    ax.scatter(r["uts_eps"], r["uts_sig"], marker="^", s=15, color="red",
               zorder=6, label=L(f"UTS: {r['uts_sig']:.1f} MPa"))
    ax.scatter(r["fail_eps"], r["fail_sig"], marker="X", s=90, color="red",
               edgecolor="black", zorder=6,
               label=L(f"Failure stress: {r['fail_sig']:.1f} MPa"))
    ax.vlines(r["fail_eps"], 0, r["fail_sig"], colors="gray", linestyles=":",
              linewidth=1.5, zorder=2,
              label=L(f"Max strain/Ductility: {r['max_strain_pct']:.2f} % elongation"))


def plot_specimen(eps, sig, r, label, color):
    fig, ax = plt.subplots(figsize=(12, 6.5), constrained_layout=True)
    draw_features(ax, eps, sig, r, color, main=True)

    ax.annotate(
        f"UTS ({r['uts_eps']:.3f}, {r['uts_sig']:.1f} MPa)",
        xy=(r["uts_eps"], r["uts_sig"]), xytext=(-60, -55),
        textcoords="offset points", fontsize=9,
        arrowprops=dict(arrowstyle="->", color="black"),
    )
    ax.annotate(
        f"Failure ({r['fail_eps']:.3f}, {r['fail_sig']:.1f} MPa)",
        xy=(r["fail_eps"], r["fail_sig"]), xytext=(-150, -50),
        textcoords="offset points", fontsize=9,
        arrowprops=dict(arrowstyle="->", color="black"),
    )

    ax.set_title(f"Engineering Stress vs. Strain \nMaterial: {label}", fontsize=12)
    ax.set_xlabel(r"Engineering Strain ($\epsilon$ [mm/mm])", fontsize=10)
    ax.set_ylabel(r"Engineering Stress ($\sigma$ [MPa])", fontsize=10)
    ax.grid(True, linestyle="--", alpha=0.6)
    ax.set_ylim(bottom=0)
    ax.legend(loc="upper left", bbox_to_anchor=(1.01, 1.0), fontsize=9,
              title="Measured properties", frameon=True)
    plt.show()


results = []

for idx, filepath in enumerate(data_files):
    base_filename = os.path.basename(filepath)
    clean_label = material_labels[base_filename]
    line_color = plot_colors[idx % len(plot_colors)]

    dims = specimen_dimensions_in[base_filename]
    A0_mm2 = (dims["W0"] * IN_TO_MM) * (dims["T0"] * IN_TO_MM)

    eps, sig = load_curve(filepath, A0_mm2)
    r = analyze_curve(eps, sig)
    plot_specimen(eps, sig, r, clean_label, line_color)

    results.append(
        {
            "Specimen": clean_label,
            "E (GPa)": r["E"] / 1000.0,
            "Proportional limit (MPa)": r["pl_sig"],
            "Yield strength, 0.2% offset (MPa)": r["ys_sig"],
            "UTS (MPa)": r["uts_sig"],
            "Failure stress (MPa)": r["fail_sig"],
            "Max strain / elongation (%)": r["max_strain_pct"],
            "Modulus of resilience (MJ/m^3)": r["ur"],
        }
    )

if results:
    pd.set_option("display.width", 250)
    pd.set_option("display.max_columns", None)

    summary = pd.DataFrame(results).set_index("Specimen")
    print("\n===== Measured properties per specimen =====")
    print(summary.round(3).to_string())

    stat_rows = {}
    for group, names in STAT_GROUPS.items():
        sub = summary.loc[summary.index.intersection(names), PROPS]
        stat_rows[f"{group} - mean (n={len(sub)})"] = sub.mean()
        stat_rows[f"{group} - std dev"] = sub.std(ddof=1)
    stats = pd.DataFrame(stat_rows).T

    print("\n===== Mean and sample standard deviation =====")
    print(stats.round(3).to_string())

    out_path = os.path.join(folder, "stress_strain_summary.csv")
    pd.concat([summary, stats]).round(4).to_csv(out_path)