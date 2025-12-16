"""
配置文件
"""


import os


# 添加到根目录上
BASE_PATH = os.path.dirname(
    os.path.dirname(__file__)
)


# db文件夹的路径
DB_DIR_path = os.path.join(
    BASE_PATH, 'db'
)

