#!/bin/bash

# 统计.dat文件数量
dat_count=$(ls -1 *.dat 2>/dev/null | wc -l)

if [ $dat_count -eq 0 ]; then
    echo "未找到任何.dat文件"
    exit 1
fi

echo "找到 $dat_count 个.dat文件，开始处理..."

# 遍历所有.dat文件
for dat_file in *.dat; do
    # 仅处理文件（排除目录）
    if [ -f "$dat_file" ]; then
        # 生成输出文件名（替换扩展名.dat为.z）
        output_file="${dat_file%.dat}.z"
        
        echo "正在处理: $dat_file -> $output_file"
        
        # 提取75001到100000行并写入输出文件
        sed -n '20001,50000p' "$dat_file" > "$output_file"
    fi
done

echo "所有文件处理完成"
