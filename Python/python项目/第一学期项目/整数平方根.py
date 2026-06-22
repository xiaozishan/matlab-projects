# 从键盘输入一个整数x，输出其平方根（为整数）
# 若输入数大于1000或小于等于0，则输出0，并继续接受下一个输入直至小于等于1000
# 只要输出结果就退出

import math

while True:
    # 从键盘输入一个整数
    try:
        x = int(input("请输入一个整数："))
    except ValueError:
        print("输入无效，请输入一个整数")
        continue

    # 判断输入范围
    if x > 1000 or x <= 0:
        print(0)
    else:
        # 计算平方根并取整数部分
        result = int(math.sqrt(x))
        print(result)
    
    # 只要输出了结果就退出
    break