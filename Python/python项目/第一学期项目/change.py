for i in "XJTU":
    print(i , end=" ");
str= input ("Please input a string: ")
for i in str:
    if 'a' <= i <= 'z':
        i= chr (ord(i) - 32);
    print(i, end=" _");