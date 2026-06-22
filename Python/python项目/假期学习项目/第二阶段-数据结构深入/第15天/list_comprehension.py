# 第15天 - 列表高级操作（1）
# 学习要求：
# 1. 生成平方数列表
# 2. 筛选偶数列表
# 3. 生成字符串长度列表
a=input("请输入一个用逗号分隔的数字列表：")         
num_list=a.split(",")
print("原始列表：",num_list)
def list_comprehension_example(num_list):
    squared_list = [int(x)**2 for x in num_list]
    even_list = [int(x) for x in num_list if int(x) % 2 == 0]
    string_length_list = [len(x) for x in num_list]
    return squared_list, even_list, string_length_list
squared_list, even_list, string_length_list = list_comprehension_example(num_list)
print("列表元素的平方：", squared_list)
print("列表中的偶数：", even_list)
print("列表中每个元素的长度：", string_length_list)
