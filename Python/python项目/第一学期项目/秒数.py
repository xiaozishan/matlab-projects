s=int(input("输入秒数"))
h=0
m=0
s0=0
s0=s%60
h=s//3600
m=(s-h*3600-s0)//60
print(f"{h}:{m}:{s0}")