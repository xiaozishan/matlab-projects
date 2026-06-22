# 第1天 - 练习3：关键字参数
# 学习要求：
# 1. 定义一个 calculate(price, quantity, discount=0) 函数
# 2. 使用关键字参数调用该函数

def calculate(price, quantity, discount=0):
    income = price * quantity
    if discount:
        income = income * (discount/10)
    return income
p=float(input("请输入单价："))
q=int(input("请输入数量："))
d=input("请输入折扣（默认无折扣）：")
if d=="" or d=="0":
    print("总收入是：",calculate(price=p, quantity=q))
else:
    discount=float(d)
    print("总收入是：",calculate(quantity=q, price=p, discount=discount))

