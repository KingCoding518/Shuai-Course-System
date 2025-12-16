"""
项目启动入口
"""

import os
import sys

# 把当前路径添加根目录
sys.path.append(
    os.path.dirname(__file__)
)


from core import src
if __name__ == '__main__':
    src.run()

