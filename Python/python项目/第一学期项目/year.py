i=int(input("years"))
if i%4==0:
    if i%100==0:
        if i%400==0:
            print("leap year")
        else:
            print("not leap year")
    else:
        print("leap year")
