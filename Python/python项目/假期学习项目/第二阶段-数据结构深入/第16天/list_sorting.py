# 第16天 - 列表高级操作（2）
# 学习要求：
# 1. 数字列表排序
# 2. 字符串列表排序（不区分大小写）
# 3. 按对象属性排序
a=input("请输入一个用逗号分隔的数字列表：")
num_list=a.split(",")
print("原始数字列表：",num_list)
def sort_numbers(num_list):
    sorted_list_asc = sorted(num_list, key=int)
    sorted_list_desc = sorted(num_list, key=int, reverse=True)
    return sorted_list_asc, sorted_list_desc
sorted_asc, sorted_desc = sort_numbers(num_list)        
print("升序排列：", sorted_asc)
print("降序排列：", sorted_desc)          
b=input("请输入一个用逗号分隔的字符串列表：")
str_list=b.split(",")       
print("原始字符串列表：",str_list)
def sort_strings(str_list):
    sorted_list_asc = sorted(str_list, key=str.lower)
    sorted_list_desc = sorted(str_list, key=str.lower, reverse=True)
    return sorted_list_asc, sorted_list_desc
sorted_str_asc, sorted_str_desc = sort_strings(str_list)        
print("字符串升序排列（不区分大小写）：", sorted_str_asc)
print("字符串降序排列（不区分大小写）：", sorted_str_desc)          
             