# 第3天 - 练习2：返回多个值
# 学习要求：
# 1. 定义一个 get_student_info() 函数
# 2. 返回学生的姓名、年龄、成绩
def get_student_info():
    name = a
    age = b
    score = c
    return name, age, score
student_name, student_age, student_score = get_student_info()
a = input("请输入学生姓名：")
b = input("请输入学生年龄：")
c = input("请输入学生成绩：")
print("学生姓名：", student_name)
print("学生年龄：", student_age)
print("学生成绩：", student_score)