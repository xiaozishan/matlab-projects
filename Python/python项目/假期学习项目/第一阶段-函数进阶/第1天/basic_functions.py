# 第1天 - 练习1：基本函数定义
# 学习要求：
# 1. 定义一个 add(a, b) 函数，返回两个数的和
# 2. 定义一个 subtract(a, b) 函数，返回两个数的差
# 3. 定义一个 multiply(a, b) 函数，返回两个数的积
# 4. 定义一个 divide(a, b) 函数，返回两个数的商

def add(a, b):
    return a+b
def subtract(a, b):
    return a-b
def multiply(a, b):
    return a*b
def divide(a, b):
    if b != 0:
        return a/b
    else:
        return "Error: Division by zero"
a=float(input("请输入第一个数字："))
b=float(input("请输入第二个数字："))
m=int(input("请选择运算类型：(1.加法 2.减法 3.乘法 4.除法 ):"))
if m==1:
    print("结果是：",add(a,b))
elif m==2:
    print("结果是：",subtract(a,b))
elif m==3:          
    print("结果是：",multiply(a,b))
elif m==4:
    print("结果是：",divide(a,b))
