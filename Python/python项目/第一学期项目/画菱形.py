a=int(input("请输入行数：(奇数)"))
for i in range(1, a+1, 2):
    print(' ' * ((a - i) // 2) + '*' * i)
for j in range(a-2, 0, -2):
    print(' ' * ((a - j) // 2) + '*' * j)
