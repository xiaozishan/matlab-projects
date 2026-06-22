# 第4天 - 练习1：编写文档字符串
# 学习要求：
# 1. 为 calculate_area(length, width) 添加文档字符串
# 2. 为 is_prime(n) 添加文档字符串
# 3. 为 factorial(n) 添加文档字符串
def calculate_area(length, width):
    """
    计算矩形的面积。

    参数:
    length (float): 矩形的长度。
    width (float): 矩形的宽度。

    返回:
    float: 矩形的面积。
    """
    return length * width
def is_prime(n):
    """
    判断一个数是否为质数。

    参数:
    n (int): 要判断的整数。

    返回:
    bool: 如果是质数返回 True，否则返回 False。
    """
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True
def factorial(n):
    """
    计算一个非负整数的阶乘。
    参数:

    n (int): 非负整数。 
    返回:

    int: n 的阶乘。
    """
    if n < 0:
        raise ValueError("输入必须是非负整数")
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
# 测试代码
if __name__ == "__main__":
    print(calculate_area(5, 3))  # 输出: 15
    print(is_prime(11))          # 输出: True
    print(factorial(5))         # 输出: 120

# 运行 help() 查看文档字符串
    help(calculate_area)
    help(is_prime)
    help(factorial)

            