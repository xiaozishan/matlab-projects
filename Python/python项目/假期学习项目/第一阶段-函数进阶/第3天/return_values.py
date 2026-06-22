# 第3天 - 练习1：基本返回值
# 学习要求：
# 1. 定义一个 calculate_circle(radius) 函数
# 2. 返回圆的面积和周长
# 3. 测试并输出结果
import math
def calculate_circle(radius):
    area = math.pi * radius ** 2
    circumference = 2 * math.pi * radius
    return area, circumference
r = float(input("请输入圆的半径："))
area, circumference = calculate_circle(r)
print("π的值为：{:.6f}".format(math.pi))
print("圆的面积为：{:.6f}".format(area))
print("圆的周长为：{:.6f}".format(circumference))
