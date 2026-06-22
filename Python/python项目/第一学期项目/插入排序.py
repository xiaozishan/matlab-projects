n=int(input("请输入数字的个数："))
nums=input("请输入数字，空格分开：")
num_list=list(map(int, nums.split(' ')))
for i in range(n):
    k=num_list[i]
    j=i-1
    while j>=0 and num_list[j]>k:
        num_list[j+1]=num_list[j]
        j-=1
    num_list[j+1]=k
print("排序后的数字为：")
for k in num_list:
    print(k, end=' ')