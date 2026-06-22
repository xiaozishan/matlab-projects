# 第7天 - 练习3：reduce() 练习
# 学习要求：
# 1. 计算列表中所有数的乘积
# 2. 找出列表中的最大值
# 3. 将字符串列表连接成一个字符串
# 4. 计算列表的累加和
from functools import reduce
a=input("请输入一串数字，用“,“隔开:")
b=input("请输入一串字符，用“,“隔开:")
numbers=[int(x) for x in a.split(",")]
pi_total=reduce(lambda x,y:x*y,numbers)
print(pi_total)
max=reduce(lambda x,y:x if x>y else y ,numbers)
print(max)
strings=[str(x) for x in b.split(",")]
total_string=reduce(lambda x,y:x+y,strings)
print(total_string)
sigma=reduce(lambda x,y:x+y,numbers)
print(sigma)