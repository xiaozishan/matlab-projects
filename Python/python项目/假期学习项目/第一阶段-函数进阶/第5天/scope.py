# 第5天 - 练习1：局部和全局变量
# 学习要求：
# 1. 定义一个全局变量 count = 0
# 2. 创建一个函数 increment()，使用 global 修改 count
# 3. 创建另一个函数访问 count
# 4. 测试并观察结果
count=0
def increment():
    global count
    count += 1
    print("Inside increment(), count:", count)
def display_count():
    print("Inside display_count(), count:", count)
increment()
display_count()
