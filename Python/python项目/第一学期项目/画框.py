m=int(input("请输入行数："))
n=int(input("请输入列数："))
print('*' * n)
for i in range(m-2):
    print('*' + ' ' * (n-2) + '*')
if m > 1:
    print('*' * n)
    