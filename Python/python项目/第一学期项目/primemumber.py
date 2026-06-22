def issingle(a):
    for i in range(2,n):
        if a%i==0:
            return  False
        return True
n=int(input("Enter a number: "))
if issingle(n):
    print(f"{n} is a prime number")
else:
    print(f"{n} is not a prime number")