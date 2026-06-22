# 第17天 - 字典深入使用（1）
# 学习要求：
# 1. 词频统计
# 2. 成绩统计
# 3. 配置管理
a=input("请输入一段名字，用空格分隔单词：")
name_list=a.split(" ")
print("输入的名字列表：",name_list)
from collections import defaultdict
def word_frequency(text):
    words = text.split()
    freq_dict = defaultdict(int)
    for word in words:
        freq_dict[word] += 1
    return dict(freq_dict)
freq_result = word_frequency(a)
print("词频统计结果：", freq_result)
b=input("请输入学生姓名和成绩，用逗号分隔每个学生，姓名和成绩之间用冒号分隔（例如：Alice:85,Bob:90）：")
student_entries=b.split(",")
def grade_statistics(entries):
    grades_dict = {}
    for entry in entries:
        name, grade = entry.split(":")
        grades_dict[name] = int(grade)
    average_grade = sum(grades_dict.values()) / len(grades_dict)
    max_grade = max(grades_dict.values())
    min_grade = min(grades_dict.values())
    return grades_dict, average_grade, max_grade, min_grade