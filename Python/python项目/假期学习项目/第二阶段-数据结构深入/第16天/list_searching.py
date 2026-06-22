# 第16天 - 列表高级操作（2）
# 学习要求：
# 1. 线性搜索实现
# 2. 使用 bisect 进行二分搜索
# 3. 查找所有匹配的元素
a=input("请输入一个用逗号分隔的数字列表：")
num_list=a.split(",")
print("原始列表：",num_list)
def linear_search(num_list, target):
    for index, value in enumerate(num_list):
        if value == target:
            return index
    return -1
target=input("请输入要搜索的目标值（线性搜索）：")
linear_index = linear_search(num_list, target)
if linear_index != -1:
    print(f"线性搜索：目标值 {target} 在索引 {linear_index} 处找到。")
else:
    print(f"线性搜索：目标值 {target} 未找到。")
import bisect
def binary_search(num_list, target):
    sorted_list = sorted(num_list)
    index = bisect.bisect_left(sorted_list, target)
    if index != len(sorted_list) and sorted_list[index] == target:
        return index
    return -1
target=input("请输入要搜索的目标值（二分搜索）：")
binary_index = binary_search(num_list, target)
if binary_index != -1:
    print(f"二分搜索：目标值 {target} 在排序后列表的索引 {binary_index} 处找到。")
else:
    print(f"二分搜索：目标值 {target} 未找到。")
