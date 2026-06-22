# 第8天 - 计算器项目（1）：基础框架
# 学习要求：
# 1. 实现 get_number(prompt) - 获取用户输入的数字
# 2. 实现 get_operation() - 获取用户选择的运算
# 3. 实现 lay_menu() - 显示菜单
def get_number(prompt):
    while True:
        try:
            value = float(input(prompt))
            return value
        except ValueError:
            print("输入无效，请输入一个数字。")
def get_operation():
    operations = ['+', '-', '*', '/']
    while True:
        op = input("请选择运算（+，-，*，/）：")
        if op in operations:
            return op
        else:
            print("无效的运算符，请重新选择。")
def lay_menu():     
    print("欢迎使用计算器")
    print("请选择运算：")
    print("+ : 加法")
    print("- : 减法")
    print("* : 乘法")
    print("/ : 除法")
