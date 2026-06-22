# 第5天 - 练习3：作用域规则
# 学习要求：
# 1. 创建多个嵌套的函数
# 2. 在不同层级定义同名变量
# 3. 打印不同层级访问到的变量值
# 4. 理解 LEGB 规则（Local, Enclosing, Global, Built-in）
def outer_function():
    var = "outer variable"
    def middle_function():
        var = "middle variable"

        def inner_function():
            var = "inner variable"
            print("Inner function var:", var)  # 应该打印 "inner variable"

        inner_function()
        print("Middle function var:", var)  # 应该打印 "middle variable"
    middle_function()
    print("Outer function var:", var)  # 应该打印 "outer variable"
outer_function()
