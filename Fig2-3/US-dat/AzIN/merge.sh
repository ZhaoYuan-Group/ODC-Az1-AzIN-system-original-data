#!/bin/bash

# 定义起始和结束的主数字
START_MAIN=25
END_MAIN=52

# 循环遍历主数字（25到52）
for main_num in $(seq $START_MAIN $END_MAIN); do
    # 定义当前主数字对应的子编号列表
    sub_nums=()
    
    # 25号只处理5_15
    if [ $main_num -eq 25 ]; then
        sub_nums=("5_15")
    # 26到51号处理0_15和5_15
    elif [ $main_num -ge 26 ] && [ $main_num -le 51 ]; then
        sub_nums=("0_15" "5_15")
    # 52号只处理2_15
    elif [ $main_num -eq 52 ]; then
        sub_nums=("2_15")
    fi

    # 遍历当前主数字的子编号，执行合并操作
    for sub_num in "${sub_nums[@]}"; do
        # 拼接完整的编号（如25-5_15、26-0_15）
        target_id="${main_num}-${sub_num}"
        
        # 定义要合并的文件和输出文件
        file1="${target_id}.dat"
        file2="${target_id}Bu.dat"
        output_file="${target_id}-to.dat"

        echo "========================================"
        echo "正在处理: $target_id"
        
        # 检查源文件是否存在（至少存在一个才执行合并）
        if [ -f "$file1" ] || [ -f "$file2" ]; then
            # 执行合并操作，覆盖输出文件
            cat "$file1" "$file2" > "$output_file" 2>/dev/null
            
            # 检查合并是否成功
            if [ $? -eq 0 ]; then
                echo "✅ 合并完成: $output_file"
                # 输出文件行数，便于核对
                echo "📊 输出文件行数: $(wc -l < "$output_file")"
            else
                echo "❌ 合并失败: $target_id"
            fi
        else
            echo "⚠️  源文件不存在，跳过: $file1 / $file2"
        fi
    done
done

echo "========================================"
echo "📢 所有编号处理完成！"
