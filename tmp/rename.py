import os
import re

folder_mp4 = r"D:\\TMP\\BilibiliDown.v6.40.win_x64_jre11.release\download\\逍遥散人"
folder_ass = r"D:\\TMP\\【散人】神作！斗智悬疑推理 人狼村之谜（完结共46P）"

# Step 1: 从第二个文件夹的 .ass 文件中建立 编号 -> 完整标题名 的映射
title_map = {}
for filename in os.listdir(folder_ass):
    if filename.lower().endswith('.ass'):
        match = re.match(r'^(\d+)\s*-\s*(.+)\.ass$', filename)
        if match:
            num = int(match.group(1))
            title = f"{match.group(1)} - {match.group(2)}"
            title_map[num] = title

# Step 2: 遍历第一个文件夹的 .mp4 文件并重命名
renamed = 0
for filename in os.listdir(folder_mp4):
    if filename.lower().endswith('.mp4'):
        match = re.search(r'-p(\d+)-', filename)
        if match:
            num = int(match.group(1))
            if num in title_map:
                new_name = title_map[num] + '.mp4'
                os.rename(
                    os.path.join(folder_mp4, filename),
                    os.path.join(folder_mp4, new_name)
                )
                print(f"[重命名] {filename} -> {new_name}")
                renamed += 1
print(f"\n完成！共重命名 {renamed} 个文件。")
