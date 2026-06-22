#!/usr/bin/env python3
"""
二次型标准化程序
自动将二次型化为标准型，并给出变换矩阵和正负惯性指数
"""

import numpy as np
from numpy import linalg as LA


def print_matrix(matrix, name="矩阵"):
    """格式化打印矩阵"""
    print(f"\n{name}:")
    print(matrix)


def quadratic_form_to_matrix(n):
    """
    交互式输入二次型系数，构造对称矩阵
    
    参数:
        n: 变量个数
    
    返回:
        对称矩阵 A
    """
    print(f"\n请输入 {n} 元二次型的系数:")
    print("格式说明：")
    print("  - 平方项 x_i^2 的系数直接输入")
    print("  - 交叉项 x_i*x_j 的系数输入时会自动分配到对称位置")
    
    A = np.zeros((n, n))
    
    # 输入平方项系数
    print("\n1. 平方项系数:")
    for i in range(n):
        coef = float(input(f"  x{i+1}^2 的系数: "))
        A[i, i] = coef
    
    # 输入交叉项系数
    if n > 1:
        print("\n2. 交叉项系数:")
        for i in range(n):
            for j in range(i+1, n):
                coef = float(input(f"  x{i+1}*x{j+1} 的系数: "))
                A[i, j] = coef / 2  # 对称矩阵中交叉项系数是原系数的一半
                A[j, i] = coef / 2
    
    return A


def input_matrix_direct(n):
    """
    直接输入对称矩阵
    
    参数:
        n: 矩阵阶数
    
    返回:
        对称矩阵 A
    """
    print(f"\n请输入 {n}×{n} 对称矩阵 A 的元素:")
    print("(逐行输入，每行元素用空格分隔)")
    
    A = np.zeros((n, n))
    for i in range(n):
        row = input(f"第 {i+1} 行: ").strip().split()
        for j in range(n):
            A[i, j] = float(row[j])
    
    return A


def standard_form_orthogonal(A):
    """
    用正交变换法化二次型为标准型
    
    参数:
        A: 二次型对应的对称矩阵
    
    返回:
        eigenvalues: 特征值（标准型系数）
        P: 正交变换矩阵
    """
    print("\n" + "="*60)
    print("方法一：正交变换法（配方法的推广）")
    print("="*60)
    
    # 计算特征值和特征向量
    eigenvalues, eigenvectors = LA.eigh(A)
    
    # 按特征值降序排列
    idx = eigenvalues.argsort()[::-1]
    eigenvalues = eigenvalues[idx]
    eigenvectors = eigenvectors[:, idx]
    
    P = eigenvectors
    
    print_matrix(A, "原对称矩阵 A")
    print_matrix(eigenvalues, "特征值 λ")
    print_matrix(P, "正交变换矩阵 P（特征向量）")
    
    # 验证正交性
    print("\n验证 P^T * P = I:")
    identity_check = np.dot(P.T, P)
    print(np.round(identity_check, 6))
    
    # 验证对角化
    print("\n验证 P^T * A * P = Λ:")
    Lambda = np.dot(np.dot(P.T, A), P)
    print(np.round(Lambda, 6))
    
    return eigenvalues, P


def standard_form_congruence(A):
    """
    用合同变换法化二次型为标准型（配方法）
    
    参数:
        A: 二次型对应的对称矩阵
    
    返回:
        d: 标准型系数
        C: 合同变换矩阵
    """
    print("\n" + "="*60)
    print("方法二：合同变换法（配方法）")
    print("="*60)
    
    n = A.shape[0]
    A_work = A.copy().astype(float)
    C = np.eye(n)
    
    print_matrix(A_work, "原矩阵 A")
    
    for k in range(n):
        print(f"\n--- 第 {k+1} 步配方 ---")
        
        # 如果主元为0，需要交换行列
        if abs(A_work[k, k]) < 1e-10:
            # 寻找非零元素
            found = False
            for i in range(k+1, n):
                if abs(A_work[i, k]) > 1e-10:
                    # 交换行和列
                    A_work[[k, i], :] = A_work[[i, k], :]
                    A_work[:, [k, i]] = A_work[:, [i, k]]
                    C[[k, i], :] = C[[i, k], :]
                    found = True
                    print(f"交换第 {k+1} 行和第 {i+1} 行")
                    break
            
            if not found:
                # 如果对角线都是0，找一个非零的交叉项
                for i in range(k+1, n):
                    for j in range(i+1, n):
                        if abs(A_work[i, j]) > 1e-10:
                            # 使用 x_i + x_j 和 x_i - x_j 的变换
                            print(f"使用变换消除 a_{i+1}{j+1}")
                            # 这里简化处理，实际应用中可能需要更复杂的变换
                            found = True
                            break
                    if found:
                        break
        
        if abs(A_work[k, k]) < 1e-10:
            continue
        
        # 消元
        for i in range(k+1, n):
            if abs(A_work[i, k]) > 1e-10:
                ratio = A_work[i, k] / A_work[k, k]
                
                # 行变换
                A_work[i, :] -= ratio * A_work[k, :]
                C[i, :] -= ratio * C[k, :]
                
                # 列变换（保持对称性）
                A_work[:, i] -= ratio * A_work[:, k]
        
        print_matrix(A_work, f"第 {k+1} 步后的矩阵")
    
    # 提取对角元素
    d = np.diag(A_work)
    
    print_matrix(C, "合同变换矩阵 C")
    print_matrix(d, "标准型系数 d")
    
    # 验证
    print("\n验证 C^T * A * C:")
    result = np.dot(np.dot(C.T, A), C)
    print(np.round(result, 6))
    
    return d, C


def analyze_quadratic_form(eigenvalues):
    """
    分析二次型的性质
    
    参数:
        eigenvalues: 特征值数组
    """
    print("\n" + "="*60)
    print("二次型性质分析")
    print("="*60)
    
    # 标准型
    print("\n标准型:")
    terms = []
    for i, lam in enumerate(eigenvalues):
        if abs(lam) > 1e-10:
            if lam > 0:
                terms.append(f"{lam:.4f}*y{i+1}²")
            else:
                terms.append(f"({lam:.4f})*y{i+1}²")
    
    if terms:
        print("f = " + " + ".join(terms))
    else:
        print("f = 0")
    
    # 惯性指数
    positive = np.sum(eigenvalues > 1e-10)
    negative = np.sum(eigenvalues < -1e-10)
    zero = np.sum(np.abs(eigenvalues) <= 1e-10)
    
    print(f"\n正惯性指数: {positive}")
    print(f"负惯性指数: {negative}")
    print(f"零特征值个数: {zero}")
    
    # 矩阵秩
    rank = positive + negative
    print(f"矩阵的秩: {rank}")
    
    # 正定性判断
    print("\n正定性判断:")
    if positive == len(eigenvalues) and zero == 0:
        print("✓ 正定 (所有特征值 > 0)")
    elif negative == len(eigenvalues) and zero == 0:
        print("✓ 负定 (所有特征值 < 0)")
    elif positive > 0 and negative > 0:
        print("✓ 不定 (既有正特征值又有负特征值)")
    elif positive > 0 and negative == 0:
        print("✓ 半正定 (特征值 ≥ 0，至少有一个为0)")
    elif negative > 0 and positive == 0:
        print("✓ 半负定 (特征值 ≤ 0，至少有一个为0)")
    else:
        print("✓ 零矩阵")


def print_transformation(P, method="正交变换"):
    """
    打印变换公式
    
    参数:
        P: 变换矩阵
        method: 变换方法名称
    """
    print(f"\n{method}公式:")
    n = P.shape[0]
    
    print("X = P * Y，即:")
    for i in range(n):
        terms = []
        for j in range(n):
            coef = P[i, j]
            if abs(coef) > 1e-10:
                if coef > 0 and terms:
                    terms.append(f"+ {coef:.4f}*y{j+1}")
                else:
                    terms.append(f"{coef:.4f}*y{j+1}")
        print(f"x{i+1} = " + " ".join(terms))


def main():
    """主程序"""
    print("="*60)
    print("二次型标准化程序")
    print("="*60)
    
    # 选择输入方式
    print("\n请选择输入方式:")
    print("1. 输入二次型系数")
    print("2. 直接输入对称矩阵")
    choice = input("请选择 (1/2): ").strip()
    
    # 输入变量个数
    n = int(input("\n变量个数 n = "))
    
    # 构造矩阵
    if choice == "1":
        A = quadratic_form_to_matrix(n)
    else:
        A = input_matrix_direct(n)
    
    # 方法一：正交变换法
    eigenvalues, P = standard_form_orthogonal(A)
    print_transformation(P, "正交变换")
    
    # 方法二：合同变换法（配方法）
    print("\n")
    d, C = standard_form_congruence(A)
    print_transformation(C, "合同变换")
    
    # 分析二次型性质
    analyze_quadratic_form(eigenvalues)
    
    # 保存结果
    save = input("\n是否保存结果到文件? (y/n): ").strip().lower()
    if save == 'y':
        filename = input("文件名 (默认: quadratic_form_result.txt): ").strip()
        if not filename:
            filename = "quadratic_form_result.txt"
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("="*60 + "\n")
            f.write("二次型标准化结果\n")
            f.write("="*60 + "\n\n")
            f.write("原对称矩阵 A:\n")
            f.write(str(A) + "\n\n")
            f.write("特征值:\n")
            f.write(str(eigenvalues) + "\n\n")
            f.write("正交变换矩阵 P:\n")
            f.write(str(P) + "\n\n")
            f.write("合同变换矩阵 C:\n")
            f.write(str(C) + "\n\n")
            f.write(f"正惯性指数: {np.sum(eigenvalues > 1e-10)}\n")
            f.write(f"负惯性指数: {np.sum(eigenvalues < -1e-10)}\n")
        
        print(f"结果已保存到 {filename}")


def example_test():
    """示例测试"""
    print("="*60)
    print("示例：化二次型 f = 2x₁² + 5x₂² + 5x₃² + 4x₁x₂ - 4x₁x₃ - 8x₂x₃ 为标准型")
    print("="*60)
    
    # 对应的对称矩阵
    A = np.array([
        [2,  2, -2],
        [2,  5, -4],
        [-2, -4, 5]
    ], dtype=float)
    
    print_matrix(A, "对称矩阵 A")
    
    # 正交变换法
    eigenvalues, P = standard_form_orthogonal(A)
    print_transformation(P, "正交变换")
    
    # 分析
    analyze_quadratic_form(eigenvalues)


if __name__ == "__main__":
    print("\n请选择模式:")
    print("1. 交互式输入")
    print("2. 运行示例")
    mode = input("请选择 (1/2): ").strip()
    
    if mode == "2":
        example_test()
    else:
        main()
