numbers=input("请输入数字，空格分开：")
num_list=list(map(int, numbers.split(' ')))
max_num=num_list[0]
min_num=num_list[0]
average=0
total=0
for i in num_list:
    if i>max_num:
        max_num=i
    if i<min_num:
        min_num=i
    total+=int(i)
average=total/len(num_list)
print(f"最大值：{max_num}")
print(f"最小值：{min_num}")
print(f"平均值：{average}")