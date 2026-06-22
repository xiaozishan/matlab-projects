# 第6天 - 练习2：lambda 与内置函数
# 学习要求：
# 1. 使用 lambda 和 map() 对列表进行平方运算
# 2. 使用 lambda 和 filter() 筛选偶数
# 3. 使用 lambda 和 sorted() 按特定规则排序
a=input("请输入一串用逗号分隔的数字：")
num_list = [int(x) for x in a.split(",")]
squared = list(map(lambda x: x**2, num_list))
even_numbers = list(filter(lambda x: x % 2 == 0, num_list))
sorted_desc = sorted(num_list, key=lambda x: -x)
print("平方后的列表:", squared)
print("筛选出的偶数:", even_numbers)   
print("按降序排序后的列表:", sorted_desc)
