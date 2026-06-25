# -*- coding: utf-8 -*-
import matplotlib.pyplot as plt
import os
import sys
import argparse

# 设置变换系数
nx = -0.9606183775119218
ny = 0.015960990051233536
nz = -0.2774122916940544

def process_and_plot_files(k, v):
    # 查找当前目录下的所有 .out 文件
    out_files = [f for f in os.listdir('.') if f.endswith('.out')]

    # 处理每个 .out 文件，并创建对应的 .dat 文件
    for out_file in out_files:
        dat_file = out_file.replace('.out', '.dat')
        with open(out_file, 'r') as infile, open(dat_file, 'w') as outfile:
            for line in infile:
                if line.startswith("SMD") and not line.startswith("SMDTITLE"):
                    parts = line.split()
                    if len(parts) >= 8:
                        # 执行坐标的线性变换
                        transformed_coordinate = nx * float(parts[5]) + ny * float(parts[6]) + nz * float(parts[7])
                        outfile.write(f"{parts[1]} {transformed_coordinate}\n")

    # 查找当前目录下的所有 .dat 文件
    dat_files = [f for f in os.listdir('.') if f.endswith('.dat')]

    # 读取每个文件并绘制折线图
    for file in dat_files:
        x, y = [], []
        with open(file, 'r') as f:
            for line in f:
                values = line.split()
                if len(values) == 2:  # 确保每行有两列数据
                    x.append(float(values[0]) / 500)  # 将横坐标数值除以500
                    y.append(float(values[1]))

        # 绘制折线图
        plt.plot(x, y, label=f'k={k}, v={v}', color='k')  # 使用参数作为图例标签

    # 设置图表标题和坐标轴名称
    plt.title('smd')
    plt.xlabel('Time (ps)')
    plt.ylabel('Force (pN)')
    plt.legend()

    # 保存图表为 .png 格式
    plt.savefig('ligsmd.png')

    # 显示图表
    plt.show()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Process .out files and plot SMD results.")
    parser.add_argument('--k', type=float, required=True, help='Value for k')
    parser.add_argument('--v', type=float, required=True, help='Value for v')
    args = parser.parse_args()

    # 调用函数来处理文件和绘图
    process_and_plot_files(args.k, args.v)
