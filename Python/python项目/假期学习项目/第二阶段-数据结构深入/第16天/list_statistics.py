# 第16天 - 列表高级操作（2）
# 学习要求：
# 1. 计算平均值、中位数、众数
# 2. 找出前 N 大的元素
# 3. 统计元素频率
a=input("请输入一个用逗号分隔的数字列表：") 
num_list=a.split(",")
num_list=[int(x) for x in num_list]
print("原始数字列表：",num_list)
import statistics
def average(num_list):
    return statistics.mean(num_list)
def median(num_list):
    return statistics.median(num_list)
def mode(num_list):
    return statistics.mode(num_list)
avg = average(num_list)
med = median(num_list)
mod = mode(num_list)
print("平均值：", avg)
print("中位数：", med)
print("众数：", mod)
def top_n_elements(num_list, n):
    return sorted(num_list, reverse=True)[:n]
n=int(input("请输入要查找的前 N 大元素的 N 值："))
if n > len(num_list):
    print("N 值超过列表长度，调整为列表长度。")
    n = len(num_list)   
top_n = top_n_elements(num_list, n)
print(f"前 {n} 大的元素：", top_n)

