a=float(input("输入本金："))
b=float(input("输入年利率："))/100
e=int(input("请输入还款能力："))
y=0
for i in range(100):
    a=a*(1+b)-e
    y+=1
    if a<=0:
        break
    if a>0:
        continue
print(f"需要还款{y}年")
