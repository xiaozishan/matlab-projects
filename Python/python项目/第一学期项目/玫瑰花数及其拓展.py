n=int( input("select"))
for i in range (10**(n-1),10**n):
    s=0
    k=i
    for _ in range (n):
        s+=(i%10)**n
        i=i//10
    if s == k:
        print(k)
    