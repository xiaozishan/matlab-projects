# 第5天 - 练习2：嵌套函数作用域
# 学习要求：
# 1. 定义一个外层函数，包含一个变量
# 2. 在外层函数内定义内层函数
# 3. 使用 nonlocal 修改外层变量
# 4. 测试并观察结果
def function_outer():
    def function_inner():
        nonlocal var_outer
        var_outer += 5
        print("Inner function, var_outer:", var_outer)
    var_outer = 10
    print("Before calling inner function, var_outer:", var_outer)
    function_inner()
    print("After calling inner function, var_outer:", var_outer)
function_outer()
   
