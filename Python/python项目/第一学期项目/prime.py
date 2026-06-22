def prime(n):
    if n<=2 :
        return 0
    if n>2 :
        for i in range (2,n):
            if n%i==0 :
                return 1
        return 0
for i in range (10,1001):
    sum = 0
    if prime(i)==0 :
        sum = sum + 1
        if sum%10==0 :
            print ("%3d"%i)
        if sum%10!=0 :
            print ("%3d"%i,end='\t')