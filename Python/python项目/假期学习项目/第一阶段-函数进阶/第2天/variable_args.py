# 第2天 - 练习1：可变参数
# 学习要求：
# 1. 定义一个 find_max(*args) 函数，返回任意多个数中的最大值
# 2. 定义一个 find_min(*args) 函数，返回任意多个数中的最小值
# 3. 测试这些函数
def find_max(*args):
    if not args :
        return None
    max_num=args[0]
    for num in args:
        if num > max_num:
            max_num = num
    return max_num
def find_min(*args):
    if not args :
        return None
    min_num=args[0]
    for num in args:
        if num < min_num:
            min_num = num
    return min_num
a=input("请输入一些数字，用空格分隔：")
num_list=[int(x) for x in a.split()]
print("最大值是：",find_max(*num_list))
print("最小值是：",find_min(*num_list))