# 第8天 - 计算器项目（1）：基础框架
# 学习要求：
# 1. 创建项目结构
# 2. 实现运算函数（operations.py）
# 3. 实现工具函数（utils.py）
# 4. 实现主程序（calculator.py）
import sys
import os

# 添加上一级目录到系统路径，以便导入第9天模块
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '第9天'))

from utils import get_number, get_operation, display_menu
from operations import add, subtract, multiply, divide
from history import power, sqrt, percentage, absolute, History


def display_enhanced_menu():
    """显示增强版计算器操作菜单"""
    print("\n" + "=" * 50)
    print("         增强版计算器")
    print("=" * 50)
    print("基础运算:")
    print("  1. 加法 (+)")
    print("  2. 减法 (-)")
    print("  3. 乘法 (×)")
    print("  4. 除法 (÷)")
    print("\n高级运算:")
    print("  5. 幂运算 (^)")
    print("  6. 平方根 (√)")
    print("  7. 百分比 (%)")
    print("  8. 绝对值 (| |)")
    print("\n其他功能:")
    print("  9. 查看历史记录")
    print("  0. 退出")
    print("=" * 50)


def get_enhanced_operation():
    """
    获取用户选择的增强运算

    Returns:
        str: 用户选择的运算符或操作类型
    """
    while True:
        choice = input("请选择运算 (0-9): ").strip()
        if choice == "0":
            return None
        elif choice == "1":
            return "+"
        elif choice == "2":
            return "-"
        elif choice == "3":
            return "*"
        elif choice == "4":
            return "/"
        elif choice == "5":
            return "power"
        elif choice == "6":
            return "sqrt"
        elif choice == "7":
            return "percentage"
        elif choice == "8":
            return "absolute"
        elif choice == "9":
            return "history"
        else:
            print("错误：无效的选择，请重新输入！")


def main():
    """计算器主程序"""
    print("\n" + "🎉" * 20)
    print("欢迎使用增强版计算器！")
    print("🎉" * 20)

    history = History()

    while True:
        # 显示增强菜单
        display_enhanced_menu()

        # 获取用户选择的运算
        operation = get_enhanced_operation()

        # 如果用户选择退出
        if operation is None:
            print("\n感谢使用，再见！👋")
            break

        # 如果用户选择查看历史记录
        if operation == "history":
            history.display_history()
            continue

        # 获取数字并执行计算
        try:
            if operation == "sqrt":
                # 平方根只需要一个数字
                num1 = get_number("请输入数字: ")
                result = sqrt(num1)
                expression = f"√{num1}"
            elif operation == "absolute":
                # 绝对值只需要一个数字
                num1 = get_number("请输入数字: ")
                result = absolute(num1)
                expression = f"|{num1}|"
            else:
                # 其他运算需要两个数字
                num1 = get_number("请输入第一个数字: ")
                num2 = get_number("请输入第二个数字: ")

                if operation == "+":
                    result = add(num1, num2)
                    expression = f"{num1} + {num2}"
                elif operation == "-":
                    result = subtract(num1, num2)
                    expression = f"{num1} - {num2}"
                elif operation == "*":
                    result = multiply(num1, num2)
                    expression = f"{num1} × {num2}"
                elif operation == "/":
                    result = divide(num1, num2)
                    expression = f"{num1} ÷ {num2}"
                elif operation == "power":
                    result = power(num1, num2)
                    expression = f"{num1} ^ {num2}"
                elif operation == "percentage":
                    result = percentage(num1, num2)
                    expression = f"{num1}/{num2} × 100%"

            # 显示结果
            print("\n" + "=" * 50)
            print(f"计算结果: {expression} = {result}")
            print("=" * 50)

            # 添加到历史记录
            history.add_record(expression, result)

        except ZeroDivisionError as e:
            print(f"\n❌ 错误: {e}")
        except ValueError as e:
            print(f"\n❌ 错误: {e}")
        except TypeError as e:
            print(f"\n❌ 错误: {e}")
        except Exception as e:
            print(f"\n❌ 发生错误: {e}")
            
if __name__ == jls_extract_var:
    main()

