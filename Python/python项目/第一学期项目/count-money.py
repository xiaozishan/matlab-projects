n = int (input("please enter a number :"))
a=0
b=0
c=0
d=0
e=0
f=0
for i in range (1,7):
    if i == 1:
        a=n//100
        n=n%100
        print(f"100yuan:{a}")
    if i == 2:
        b=n//50
        n=n%50
        print(f"50yuan:{b}")
    if i == 3:
        c=n//20
        n=n%20
        print(f"20yuan{c}")
    if i == 4:
        d=n//10
        n=n%10
        print(f"10yuan:{d}")
    if i == 5:
        e=n//5
        n=n%5
        print(f"5yuan:{e}")
    if i == 6:
        f=n
        print(f"1yuan:{f}")