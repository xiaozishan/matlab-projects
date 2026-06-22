# 第7天 - 练习2：filter() 练习
# 学习要求：
# 1. 筛选列表中的正数
# 2. 筛选长度大于 5 的字符串
# 3. 筛选成绩及格的学生
a=input("请输入成绩，用空格隔开")
score_list=[int (x)for x in a.split(" ")]
passed=list(filter(lambda x:x>=60,score_list))
print(passed)
b=input("请输入整数用空格隔开")
ints=[int(x)for x in b.split(" ")]
even=list(filter(lambda x:x%2==0,ints))
print(even)
