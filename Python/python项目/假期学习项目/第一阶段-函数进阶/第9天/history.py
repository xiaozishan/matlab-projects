# 第9天 - 计算器项目（2）：增强功能
# 学习要求：
# 1. 新增高级运算（power, sqrt, percentage, absolute）
# 2. 实现历史记录功能（History 类）
import math
def power(a, b):
    return a ** b
def sqrt(a):
    return math.sqrt(a)
def percentage(a, b):   
    if b == 0:
        print("除数不为零")
    else:
        return (a / b) * 100
def absolute(a):
    return abs(a)
class History:
    def __init__(self):
        self.records = []
    def add_record(self, operation, operands, result):
        record = {
            'operation': operation,
            'operands': operands,
            'result': result
        }
        self.records.append(record)
    def get_history(self):
        return self.records
    def clear_history(self):
        self.records = []
if __name__ == "__main__":
    history = History()
    res1 = power(2, 3)
    history.add_record('power', (2, 3), res1)
    res2 = sqrt(16)
    history.add_record('sqrt', (16,), res2)
    res3 = percentage(50, 200)
    history.add_record('percentage', (50, 200), res3)
    res4 = absolute(-10)
    history.add_record('absolute', (-10,), res4)
    for record in history.get_history():
        print(record)