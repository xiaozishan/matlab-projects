n=int(input("请输入数字的个数："))
nums=input("请输入数字，空格分开：")
num_list=list(map(int, nums.split(' ')))
for i in range(n):
    for j in range(0, n-i-1):
        if num_list[j]>num_list[j+1]:
            num_list[j], num_list[j+1]=num_list[j+1], num_list[j]
print("排序后的数字为：")
for k in num_list:
    print(k, end=' ')
