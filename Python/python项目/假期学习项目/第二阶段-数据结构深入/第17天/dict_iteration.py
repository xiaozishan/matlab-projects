# 第17天 - 字典深入使用（1）
# 学习要求：
# 1. 遍历字典的键
# 2. 遍历字典的值
# 3. 遍历字典的键值对
a=input("请输入学生的姓名：")
b=int(input("请输入学生的年龄："))
c=input("请输入学生的性别：")
d=input("请输入学生的班级：")
student_info={"姓名":a,"年龄":b,"性别":c,"班级":d}
print("遍历字典的键：")
for key in student_info.keys():
    print(key)
print("遍历字典的值：")
for value in student_info.values():
    print(value)
print("遍历字典的键值对：")
for key, value in student_info.items():
    print(f"{key}: {value}")