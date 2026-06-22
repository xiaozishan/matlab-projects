def dec2k(a,k):
    digts='0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    result=" "
    if a==0:
        return '0'
    while a>0:
        r=a%k
        result=digts[r]+result
        a//=k
    return result
a=int(input("请输入一个十进制整数:"))   
k=int(input("请输入要转换的进制(2-36):"))

print(f"{a}的{k}进制表示为:{dec2k(a,k)}")