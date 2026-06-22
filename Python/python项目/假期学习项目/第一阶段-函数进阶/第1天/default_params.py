# 第1天 - 练习2：带默认参数的函数
# 学习要求：
# 1. 定义一个 greet(name, greeting="你好") 函数
# 2. 测试调用 greet("小明") 和 greet("小明", "Hello")

def greet(name, greeting="你好"):
    return f"{greeting}, {name}!"
a=input("请输入名字：")
b=input("请输入问候语（默认“你好”）：")
if b=="":
    print(greet(a))
else:
    print(greet(a,b))
