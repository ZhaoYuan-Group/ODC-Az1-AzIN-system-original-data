import numpy as np
import matplotlib.pyplot as plt
from matplotlib import rcParams

font_options = [
    'Times New Roman',
    'Times',
    'Liberation Serif',
    'DejaVu Serif',
    'serif'
]
rcParams['font.family'] = font_options
rcParams['mathtext.fontset'] = 'stix'
rcParams['font.weight'] = 'bold'

colors = ['#2ca02c', '#1f77b4', '#ff7f0e', '#d62728', '#9467bd']

start_num = 25
end_num = 52

data_list = []
time_ns_list = []
rmsd_list = []
file_names = []
file_count = 0

for i in range(start_num, end_num + 1):
    for j in range(6):
        filename = f'{i}-{j}.dat'
        try:
            data = np.loadtxt(filename, comments=['#', '%'])
            time_ns = data[:, 0] / 50
            rmsd = data[:, 1]

            data_list.append(data)
            time_ns_list.append(time_ns)
            rmsd_list.append(rmsd)
            label_name = filename.replace('.dat', '').replace('-', '.') + ' Å'
            file_names.append(label_name)
            file_count += 1

            if file_count % 5 == 0:
                fig, ax = plt.subplots(figsize=(15, 6))
                fig.set_facecolor('white')

                for k in range(len(data_list)):
                    ax.plot(time_ns_list[k], rmsd_list[k],
                            color=colors[k % len(colors)],
                            linewidth=3.0,
                            solid_capstyle='round',
                            label=file_names[k])

                min_time = min([t.min() for t in time_ns_list])
                max_time = max([t.max() for t in time_ns_list])
                max_rmsd = max([r.max() for r in rmsd_list])

                ax.set_xlim(min_time - 3, max_time + 3)
                ax.set_ylim(0, max_rmsd + 2)
                ax.set_xlabel("Time (ns)", fontsize=18, fontweight='bold', labelpad=8)
                ax.set_ylabel("RMSD (Å)", fontsize=18, fontweight='bold', labelpad=8)

                ax.tick_params(
                    axis='both',
                    which='major',
                    labelsize=18,
                    width=1.5,
                    length=5
                )

                for label in ax.get_xticklabels() + ax.get_yticklabels():
                    label.set_fontweight('bold')


                legend = ax.legend(
                    fontsize=14,
                    frameon=False,
                    loc='upper right',
                    bbox_to_anchor=(0.98, 0.98), 
                    handletextpad=0.5,
                    borderaxespad=0.5
                )

                for text in legend.get_texts():
                    text.set_fontweight('bold')


                for spine in ax.spines.values():
                    spine.set_linewidth(3.0)


                ax.grid(
                    True,
                    linestyle=':', 
                    linewidth=0.8, 
                    alpha=0.4, 
                    color='gray' 
                )


                plt.subplots_adjust(
                    left=0.1, 
                    right=0.85,  
                    bottom=0.12,
                    top=0.95
                )


                output_filename = f'rmsd_comparison_{i}-{j}.png'
                plt.savefig(
                    output_filename,
                    dpi=300,
                    bbox_inches='tight',
                    facecolor='white'
                )
                plt.show()


                data_list = []
                time_ns_list = []
                rmsd_list = []
                file_names = []

        except FileNotFoundError:
            print(f"File {filename} not found. Skipping...")


if data_list:

    fig, ax = plt.subplots(figsize=(15, 6))
    fig.set_facecolor('white') 


    for k in range(len(data_list)):
        ax.plot(time_ns_list[k], rmsd_list[k],
                color=colors[k % len(colors)], 
                linewidth=3.0,
                solid_capstyle='round', 
                label=file_names[k])


    min_time = min([t.min() for t in time_ns_list])
    max_time = max([t.max() for t in time_ns_list])
    max_rmsd = max([r.max() for r in rmsd_list])

    ax.set_xlim(min_time - 3, max_time + 3)
    ax.set_ylim(0, max_rmsd + 2)
    ax.set_xlabel("Time (ns)", fontsize=18, fontweight='bold', labelpad=8)
    ax.set_ylabel("RMSD (Å)", fontsize=18, fontweight='bold', labelpad=8)


    ax.tick_params(
        axis='both',
        which='major',
        labelsize=18,
        width=1.5,
        length=5
    )

    for label in ax.get_xticklabels() + ax.get_yticklabels():
        label.set_fontweight('bold')


    legend = ax.legend(
        fontsize=14,
        frameon=False,
        loc='upper right',
        bbox_to_anchor=(0.98, 0.98),
        handletextpad=0.5,  
        borderaxespad=0.5
    )

    for text in legend.get_texts():
        text.set_fontweight('bold')


    for spine in ax.spines.values():
        spine.set_linewidth(3.0)


    ax.grid(
        True,
        linestyle=':',
        linewidth=0.8,  
        alpha=0.4,
        color='gray'
    )


    plt.subplots_adjust(
        left=0.1,
        right=0.85, 
        bottom=0.12,
        top=0.95
    )


    output_filename = f'rmsd_comparison_remaining.png'
    plt.savefig(
        output_filename,
        dpi=300,
        bbox_inches='tight',
        facecolor='white'
    )
    plt.show()
