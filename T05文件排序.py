import os
import re

# 获取当前脚本所在的文件夹路径
folder_path = os.path.dirname(os.path.abspath(__file__))

# 遍历文件夹里的所有文件
for filename in os.listdir(folder_path):
    # 只处理 .py 文件，且文件名以数字开头
    if filename.endswith('.py'):
        # 正则表达式：匹配 "数字.名称.py" 的格式
        match = re.match(r'^(\d+)\.(.*)\.py$', filename)
        if match:
            # 提取数字部分，并补全为两位，比如 1 -> 01
            num_str = f"{int(match.group(1)):02d}"
            # 提取原有的中文名称
            original_name = match.group(2)
            
            # 组装新名字，比如 L01_f字符串.py
            new_name = f"L{num_str}_{original_name}.py"
            
            old_file = os.path.join(folder_path, filename)
            new_file = os.path.join(folder_path, new_name)
            
            # 执行重命名
            os.rename(old_file, new_file)
            print(f"✅ 重命名成功: {filename} -> {new_name}")

print("所有文件重命名完成！")