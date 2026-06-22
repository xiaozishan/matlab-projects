n=int(input("请输入一个整数："))
sum2=0
for i in range(1,n+1):
    sum2+=i**-1
print(f"1+1/2+...+1/{n}={sum2}")