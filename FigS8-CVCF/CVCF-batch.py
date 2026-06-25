import os
import math
import numpy as np
import MDAnalysis as mda
import matplotlib.pyplot as plt



top_file = "model.prmtop"
atom_selection = "protein and backbone"

# umbrella windows
start = 25.0
end = 55.5
step = 0.5

windows_per_fig = 5

out_data_dir = "sumCVCF_dat"
out_fig_dir = "sumCVCF_fig"

os.makedirs(out_data_dir, exist_ok=True)
os.makedirs(out_fig_dir, exist_ok=True)

def format_window(x):
    return f"{x:.1f}".replace(".", "-")

def calculate_cvcf(nc_file):

    u = mda.Universe(
        top_file,
        nc_file,
        format="NCDF"
    )

    atoms = u.select_atoms(atom_selection)

    coords = []

    for ts in u.trajectory:
        coords.append(atoms.positions.copy())

    coords = np.array(coords, dtype=np.float64)

    n_frames = coords.shape[0]
    n_atoms = coords.shape[1]

    print(f"    Frames = {n_frames}")
    print(f"    Selected atoms N = {n_atoms}")

    cvcf = []

    for t in range(1, n_frames + 1):

        current = coords[:t]

        # cumulative mean position
        mean_pos = np.mean(current, axis=0)

        # variance for each atom xyz
        # shape = (n_atoms, 3)
        var_per_atom_xyz = np.mean(
            (current - mean_pos) ** 2,
            axis=0
        )

        var = np.sum(var_per_atom_xyz)

        cvcf.append(var)

    return np.array(cvcf)


all_results = {}

window_values = np.arange(start, end + 0.001, step)

for w in window_values:

    win = format_window(w)

    nc_file = f"{win}.nc"

    if not os.path.exists(nc_file):
        print(f"[WARNING] Missing {nc_file}, skipped.")
        continue

    print(f"\n[INFO] Processing {nc_file}")

    cvcf = calculate_cvcf(nc_file)

    all_results[win] = cvcf

    out_dat = os.path.join(
        out_data_dir,
        f"CVCF_{win}.dat"
    )

    np.savetxt(
        out_dat,
        np.column_stack((
            np.arange(1, len(cvcf) + 1),
            cvcf
        )),
        header="Frame SumCVCF_A2",
        fmt=["%d", "%.8f"]
    )

    print(f"[INFO] Saved {out_dat}")

print(f"\n[INFO] Finished calculation for {len(all_results)} windows.")


wins = list(all_results.keys())

n_groups = math.ceil(len(wins) / windows_per_fig)

for g in range(n_groups):

    group_wins = wins[
        g * windows_per_fig:
        (g + 1) * windows_per_fig
    ]

    plt.figure(figsize=(8, 5))

    for win in group_wins:

        cvcf = all_results[win]

        time_ns = np.linspace(
            0,
            20,
            len(cvcf)
        )

        cvcf_scaled = cvcf / 100.0

        plt.plot(
            time_ns,
            cvcf_scaled,
            linewidth=2.2,
            label=f"{win} Å"
        )


    plt.xlabel(
        "Time (ns)",
        fontsize=14
    )

    plt.ylabel(
        r"CVCF ($\times 10^2$ $\mathrm{\AA^2}$)",
        fontsize=14
    )


    plt.legend(
        frameon=False,
        fontsize=10,
        loc="best"
    )

    plt.grid(
        True,
        linestyle="--",
        linewidth=0.7,
        alpha=0.35
    )


    plt.tick_params(
        axis="both",
        labelsize=12,
        direction="in",
        length=5,
        width=1.2
    )


    ax = plt.gca()

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    ax.spines["left"].set_linewidth(1.2)
    ax.spines["bottom"].set_linewidth(1.2)


    plt.tight_layout()


    out_png = os.path.join(
        out_fig_dir,
        f"CVCF_group_{g+1}_{group_wins[0]}_to_{group_wins[-1]}.png"
    )

    plt.savefig(
        out_png,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    print(f"[INFO] Saved figure {out_png}")


summary_file = "sumCVCF_summary.dat"

with open(summary_file, "w") as f:

    f.write(
        "Window "
        "Final_sumCVCF_A2 "
        "Mean_sumCVCF_A2 "
        "Max_sumCVCF_A2\n"
    )

    for win, cvcf in all_results.items():

        f.write(
            f"{win} "
            f"{cvcf[-1]:.8f} "
            f"{np.mean(cvcf):.8f} "
            f"{np.max(cvcf):.8f}\n"
        )

print(f"\n[INFO] Saved summary: {summary_file}")
