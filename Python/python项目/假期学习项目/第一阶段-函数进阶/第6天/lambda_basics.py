# 第6天 - 练习1：基本 lambda 函数
# 学习要求：
# 1. 两数相加
# 2. 计算平方
# 3. 判断奇偶数
# 4. 测试并观察结果
x=float(input("请输入第一个数字："))
y=float(input("请输入第二个数字："))
add = lambda a, b: a + b
square = lambda a: a ** 2
is_even = lambda a: a % 2 == 0      
print("两数之和:", add(x, y))
print("第一个数字的平方:", square(x))
print("第一个数字是偶数吗？", is_even(x))
