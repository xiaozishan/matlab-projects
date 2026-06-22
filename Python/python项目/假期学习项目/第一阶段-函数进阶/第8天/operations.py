# 第8天 - 计算器项目（1）：基础框架
# 学习要求：
# 1. 实现 add(a, b) - 加法
# 2. 实现 subtract(a, b) - 减法
# 3. 实现 multiply(a, b) - 乘法
# 4. 实现 divide(a, b) - 除法（处理除数为 0）
def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def mutiply(a,b):
    return a*b
def divide(a,b):
    if b==0 :
        print("除数不为零")
    else:
        return a/b