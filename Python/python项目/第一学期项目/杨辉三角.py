a=int(input("enter a number"))
t=[]
for i in range(a):
    row=[1]*(i+1)
    for j in range(1,i):
        row[j]=t[i-1][j-1]+t[i-1][j]
    t.append(row)
    print(' '.join(map(str,row)).center(a*a))