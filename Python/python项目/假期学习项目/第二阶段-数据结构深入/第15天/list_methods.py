# 第15天 - 列表高级操作（1）
# 学习要求：
# 1. 练习列表方法（append, insert, extend, remove, pop）
# 2. 练习列表切片
# 3. 练习列表推导式
a=input("请输入一个用逗号分隔的数字列表：")
num_list=a.split(",")
print("原始列表：",num_list)
def list_methods_example(num_list):
    num_list.append("100")
    num_list.insert(0, "0")
    num_list.extend(["200", "300"])
    num_list.remove(num_list[1])
    popped_element = num_list.pop()
    return num_list, popped_element
modified_list, popped_element = list_methods_example(num_list)
print("修改后的列表：", modified_list)
print("弹出的元素：", popped_element)   
def list_slicing_example(num_list):
    sublist = num_list[1:4]
    reversed_list = num_list[::-1]
    partial_list = num_list[::2]
    return sublist, reversed_list, partial_list 
sublist, reversed_list, partial_list = list_slicing_example(num_list)
print("提取的子列表（索引1到3）：", sublist)
print("反转后的列表：", reversed_list)
print("部分提取的列表（步长为2）：", partial_list)
def list_comprehension_example(num_list):           
    squared_list = [int(x)**2 for x in num_list]
    even_list = [int(x) for x in num_list if int(x) % 2 == 0]
    return squared_list, even_list
squared_list, even_list = list_comprehension_example(num_list)
print("列表元素的平方：", squared_list)
print("列表中的偶数：", even_list)  
