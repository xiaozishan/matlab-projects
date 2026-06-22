# 第2天 - 练习2：关键字参数
# 学习要求：
# 1. 定义一个 create_person(**kwargs) 函数
# 2.接收姓名、年龄、性别等参数
# 3. 返回一个包含这些信息的字典 
def create_person(**kwargs):
    person = {}
    for key, value in kwargs.items():
        person[key] = value
    return person
a=create_person(name="Alice", age=30, gender="Female")
print(a)