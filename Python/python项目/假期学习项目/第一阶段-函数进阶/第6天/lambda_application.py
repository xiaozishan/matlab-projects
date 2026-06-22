# 第6天 - 练习3：实际应用
# 学习要求：
# 1. 定义一个学生列表（包含姓名和成绩）
# 2. 使用 lambda 按成绩排序
# 3. 使用 lambda 筛选及格的学生
# 4. 使用 lambda 计算平均分
students = [
    {"name": "Alice", "score": 85},
    {"name": "Bob", "score": 72},
    {"name": "Charlie", "score": 90},
    {"name": "David", "score": 60},
    {"name": "Eve", "score": 45}
]
list_score = sorted(students, key=lambda x: x['score'], reverse=True)
passed_students = list(filter(lambda x: x['score'] >= 60, students))
average_score = sum(map(lambda x: x['score'], students)) / len(students)
print("按成绩排序的学生列表:", list_score)
print("及格的学生列表:", passed_students)
print("学生的平均分:", average_score)