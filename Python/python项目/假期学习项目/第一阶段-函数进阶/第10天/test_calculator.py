# 第10天 - 计算器项目（3）：代码重构
# 学习要求：
# 1. 遵循 PEP 8 规范
# 2. 优化函数命名
# 3. 提取重复代码
# 4. 添加类型提示
import re
import os
import sys
import tty
import terimios
import math
def print_separator(char="="):
   """
    输出匹配终端宽度的分隔线
    """
try:
    columns = os.get_terminal_size().columns
    print(char * columns)
except OSError:
    print(char * 80)
def get_char():

def caculator():
    """
    主函数：接收用户输入
    """
print("计算器")
print_separator(char="=")
