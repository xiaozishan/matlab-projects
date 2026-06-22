# 第18天 - 字典深入使用（2）
# 学习要求：
# 1. 使用 defaultdict 统计
# 2. 使用 Counter 分析
# 3. 字典排序和筛选
from collections import defaultdict, Counter
a=input("请输入学生的姓名：")
b=int(input("请输入学生的年龄："))      
c=input("请输入学生的性别：")
d=input("请输入学生的班级：")
student_info={"姓名":a,"年龄":b,"性别":c,"班级":d}
student_info_list={}
student_info_list[a]=student_info
print("学生信息字典：",student_info_list)
# 使用 defaultdict 统计各班级学生人数
class_count = defaultdict(int)
for info in student_info_list.values():
    class_count[info["班级"]] += 1      
print("各班级学生人数统计：", dict(class_count))    
