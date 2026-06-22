# 第15天 - 列表高级操作（1）
# 学习要求：
# 1. 使用切片提取子列表
# 2. 实现列表反转
# 3. 实现列表的部分提取
a=input("请输入一个用逗号分隔的数字列表：")
num_list=a.split(",")
print("原始列表：",num_list)
def list_slicing_example(num_list):
    sublist = num_list[1:4]
    reversed_list = num_list[::-1]
    partial_list = num_list[::2]
    return sublist, reversed_list, partial_list 
sublist, reversed_list, partial_list = list_slicing_example(num_list)
print("提取的子列表（索引1到3）：", sublist)
print("反转后的列表：", reversed_list)
print("部分提取的列表（步长为2）：", partial_list)
