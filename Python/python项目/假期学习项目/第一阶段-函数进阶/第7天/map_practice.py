# 第7天 - 练习1：map() 练习
# 学习要求：
# 1. 将字符串列表转为大写
# 2. 将数字列表转为字符串
# 3. 计算列表中每个数的平方根
# 4. 对列表中的每个元素加 10
a=input("请输入字符串")
b=input("请输入数字，用逗号隔开")
string=[str(x)for x in a]
uppered=list(map(lambda x:chr(ord(x)-32),string))
print(uppered)
numbers=[int(x)for x in b.split(",")]
alphals=list(map(lambda x:chr(x),numbers))
squared=list(map(lambda x:x**2,numbers))
added=list(map(lambda x:x+10,numbers))
print(alphals)
print(squared)
print(added)