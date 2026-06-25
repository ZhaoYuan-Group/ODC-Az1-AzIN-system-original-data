import os
import numpy as np
import matplotlib.pyplot as plt

# ===================== 核心设置 =====================
FRAME_COUNT = 1000    # 每个dat文件 1000 行数据
TOTAL_TIME = 100     # X轴总时间：100 ns
FONT_NAME = "Times New Roman"  # 论文字体

# 获取当前目录下所有 .dat 文件，并排序
dat_files = [f for f in os.listdir('.') if f.endswith('.dat')]
dat_files.sort()  # 保证绘图顺序稳定

# 配色（5条曲线颜色）
colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']

# ===================== 绘图 =====================
plt.figure(figsize=(10, 6), dpi=300)

# 遍历所有 dat 文件并绘图
for idx, file in enumerate(dat_files):
    # 读取数据：跳过第一行，读取 1000 行
    data = np.loadtxt(file, skiprows=1, max_rows=FRAME_COUNT)
    
    # X 轴：0 ~ 100 ns
    x = np.linspace(0, TOTAL_TIME, FRAME_COUNT)
    
    # Y 轴：第二列 / 100
    y = data[:, 1] / 100.0

    # ✅ 去掉文件后缀 .dat 作为图例标签
    label_name = os.path.splitext(file)[0]
    
    # 绘图
    plt.plot(
        x, y,
        label=label_name,  # 无后缀的文件名
        color=colors[idx % len(colors)],
        linewidth=2.5
    )

# ===================== 图表样式 =====================
plt.xlabel("Time (ns)", fontsize=14, fontname=FONT_NAME)
plt.ylabel(r"CVCF ($\times10^2\ \mathrm{\AA^2}$)", fontsize=14, fontname=FONT_NAME)
plt.title("CVCF vs Time", fontsize=16, fontweight="bold", fontname=FONT_NAME)

plt.xticks(fontsize=12, fontname=FONT_NAME)
plt.yticks(fontsize=12, fontname=FONT_NAME)

plt.grid(True, alpha=0.3, linestyle="--")
plt.legend(fontsize=11, frameon=True, fancybox=True, shadow=True)

plt.tight_layout()
plt.savefig("CVCF_plot.png", dpi=300, bbox_inches='tight')
plt.close()

print(f"✅ 绘图完成！已读取 {len(dat_files)} 个 .dat 文件")
print("📊 图片已保存为：CVCF_plot.png")
