# 第3天 - 练习3：条件返回
# 学习要求：
# 1. 定义一个 grade_to_letter(score) 函数
# 2. 根据分数返回字母等级（A/B/C/D/F）
# 3. 处理无效输入情况
def grade_to_letter(score):
    if not isinstance(score, (int, float)):
        return "无效输入：分数必须是数字"
    if score < 0 or score > 100:
        return "无效输入：分数必须在0到100之间"
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"
a=input("请输入分数（0-100）：")
try:
    score=float(a)
except ValueError:
    print("无效输入：分数必须是数字")
else:
    letter_grade=grade_to_letter(score)
    print("对应的字母等级是：",letter_grade)    