#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   a_maze_ing.py                                        :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: junruan <junruan@student.42.fr>              +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/18 17:04:40 by junruan             #+#    #+#            #
#   Updated: 2026/04/26 22:40:01 by junruan            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

#!/usr/bin/env python3
import sys
import os
# 确保你的目录结构正确，或者将此脚本放在包的根目录下
from mazegen.maze_generator import MazeGenerator
from mazegen.writer import save_to_file

def main():
    # 模拟 PDF 要求的配置参数
    # 你也可以稍后改为 sys.argv[1] 从文件读取
    config = {
        "WIDTH": 40,
        "HEIGHT": 40,
        "ENTRY": (0, 0),
        "EXIT": (39, 39),
        "PERFECT": True,
        "SEED": 89,
        "OUTPUT_FILE": "test_maze.txt"
    }

    print(f" Testing Maze Generation ({config['WIDTH']}x{config['HEIGHT']}) ")

    try:
        # 1. 初始化生成器 (内部会自动调用 generate() 和 solve_bfs)
        generator = MazeGenerator(
            width=config["WIDTH"],
            height=config["HEIGHT"],
            entry=config["ENTRY"],
            exit_=config["EXIT"],
            perfect=config["PERFECT"],
            seed=config["SEED"]
        )

        # 2. 获取解路径字符串
        solution_str = generator.path_solution()
        print(f"Path found! Length: {len(solution_str)} steps.")

        # 3. 调用你的 writer 模块保存文件
        save_to_file(
            config["OUTPUT_FILE"],
            generator.grid,
            config["ENTRY"],
            config["EXIT"],
            solution_str
        )

        print(f"Success! Maze saved to {config['OUTPUT_FILE']}")
        print("Check the file to see the hex grid and solution.")

    except Exception as e:
        print(f"Error during execution: {e}")
        # 如果是因为 3x3 校验失败，这里会捕获到 ValueError
        sys.exit(1)

if __name__ == "__main__":
    main()
