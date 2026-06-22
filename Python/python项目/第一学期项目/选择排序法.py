n=int(input("请输入数字的个数："))
nums=input("请输入数字，空格分开：")
num_list=list(map(int, nums.split(' ')))
for i in range (n-1):
    min_index=i
    for j in range(i+1, n):
        if num_list[j]<num_list[min_index]:
            min_index=j
    if min_index!=i:
        num_list[i], num_list[min_index]=num_list[min_index], num_list[i]
print("排序后的数字为：")
for k in num_list:
    print(k, end=' ')