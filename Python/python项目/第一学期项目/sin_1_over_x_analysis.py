#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
函数f(x) = sin(1/x)/x 当x趋于0时的行为分析
说明当x→0时它是无界量，不是无穷大量
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import find_peaks
import matplotlib
matplotlib.rcParams['font.sans-serif'] = ['SimHei', 'Arial Unicode MS', 'DejaVu Sans']
matplotlib.rcParams['axes.unicode_minus'] = False

def sin_1_over_x(x):
    """计算f(x) = sin(1/x)/x"""
    return np.sin(1/x) / x

def main():
    print("=" * 60)
    print("函数f(x) = sin(1/x)/x 当x趋于0时的行为分析")
    print("=" * 60)
    
    # 1. 计算指定点的函数值
    x_values = np.array([0.1, 0.01, 0.001, 0.0001])
    
    print("\n1. 指定点的函数值计算：")
    print("x\t\tf(x)")
    print("-" * 30)
    
    for x in x_values:
        f_x = sin_1_over_x(x)
        print(f"{x:.4f}\t\t{f_x:.6f}")
    
    # 2. 创建不同范围的x值用于绘图
    x1 = np.linspace(0.1, 0.001, 1000)
    x2 = np.linspace(0.01, 0.0001, 1000)
    x3 = np.linspace(0.001, 0.00001, 1000)
    
    f1 = sin_1_over_x(x1)
    f2 = sin_1_over_x(x2)
    f3 = sin_1_over_x(x3)
    
    # 3. 创建第一个图形：基本分析
    fig1, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 12))
    
    # 子图1：较大范围的x值
    ax1.plot(x1, f1, 'b-', linewidth=1.5)
    ax1.grid(True, alpha=0.3)
    ax1.set_title('f(x) = sin(1/x)/x, x ∈ [0.001, 0.1]', fontsize=14)
    ax1.set_xlabel('x', fontsize=12)
    ax1.set_ylabel('f(x)', fontsize=12)
    ax1.set_ylim([-100, 100])
    
    # 子图2：中等范围的x值
    ax2.plot(x2, f2, 'r-', linewidth=1.5)
    ax2.grid(True, alpha=0.3)
    ax2.set_title('f(x) = sin(1/x)/x, x ∈ [0.0001, 0.01]', fontsize=14)
    ax2.set_xlabel('x', fontsize=12)
    ax2.set_ylabel('f(x)', fontsize=12)
    ax2.set_ylim([-1000, 1000])
    
    # 子图3：很小范围的x值
    ax3.plot(x3, f3, 'g-', linewidth=1.5)
    ax3.grid(True, alpha=0.3)
    ax3.set_title('f(x) = sin(1/x)/x, x ∈ [0.00001, 0.001]', fontsize=14)
    ax3.set_xlabel('x', fontsize=12)
    ax3.set_ylabel('f(x)', fontsize=12)
    ax3.set_ylim([-10000, 10000])
    
    # 子图4：对数坐标显示
    x_combined = np.concatenate([x1, x2, x3])
    f_combined = np.concatenate([f1, f2, f3])
    ax4.semilogx(x_combined, f_combined, 'm-', linewidth=1)
    ax4.grid(True, alpha=0.3)
    ax4.set_title('f(x) = sin(1/x)/x (对数坐标)', fontsize=14)
    ax4.set_xlabel('x (log scale)', fontsize=12)
    ax4.set_ylabel('f(x)', fontsize=12)
    ax4.set_ylim([-1000, 1000])
    
    plt.tight_layout()
    plt.savefig('/Users/ssxy/sin_1_over_x_analysis.png', dpi=300, bbox_inches='tight')
    print("\n图形1已保存为：sin_1_over_x_analysis.png")
    
    # 4. 创建第二个图形：详细振荡分析
    fig2, (ax5, ax6) = plt.subplots(1, 2, figsize=(16, 6))
    
    # 分析函数在x→0时的振荡行为
    x_fine = np.linspace(0.0001, 0.001, 10000)
    f_fine = sin_1_over_x(x_fine)
    
    # 寻找极大值和极小值
    peaks, locs = find_peaks(f_fine)
    valleys, valley_locs = find_peaks(-f_fine)
    
    # 绘制详细图形
    ax5.plot(x_fine, f_fine, 'b-', linewidth=0.8, alpha=0.7)
    ax5.plot(x_fine[locs], f_fine[locs], 'ro', markersize=6, linewidth=2, label='极大值点')
    ax5.plot(x_fine[valley_locs], f_fine[valley_locs], 'go', markersize=6, linewidth=2, label='极小值点')
    ax5.grid(True, alpha=0.3)
    ax5.set_title('f(x) = sin(1/x)/x 的振荡行为', fontsize=14)
    ax5.set_xlabel('x', fontsize=12)
    ax5.set_ylabel('f(x)', fontsize=12)
    ax5.legend()
    
    # 分析极值的趋势
    ax6.plot(x_fine[locs], np.abs(f_fine[locs]), 'ro-', markersize=4, linewidth=1.5, label='极大值绝对值')
    ax6.plot(x_fine[valley_locs], np.abs(f_fine[valley_locs]), 'go-', markersize=4, linewidth=1.5, label='极小值绝对值')
    ax6.grid(True, alpha=0.3)
    ax6.set_title('|极值| 随 x 的变化趋势', fontsize=14)
    ax6.set_xlabel('x', fontsize=12)
    ax6.set_ylabel('|极值|', fontsize=12)
    ax6.legend()
    
    plt.tight_layout()
    plt.savefig('/Users/ssxy/sin_1_over_x_detailed.png', dpi=300, bbox_inches='tight')
    print("图形2已保存为：sin_1_over_x_detailed.png")
    
    # 5. 理论分析
    print("\n" + "=" * 60)
    print("理论分析")
    print("=" * 60)
    print("当x→0时：")
    print("1. 1/x → ∞")
    print("2. sin(1/x) 在 [-1, 1] 之间振荡")
    print("3. f(x) = sin(1/x)/x 的振幅为 1/|x| → ∞")
    print("4. 但函数值在 [-1/x, 1/x] 之间振荡，不趋于单一的无穷大值")
    print("5. 因此f(x)是无界量，但不是无穷大量")
    
    # 6. 特殊点分析
    print("\n" + "=" * 60)
    print("特殊点分析")
    print("=" * 60)
    print("当sin(1/x) = 1时，f(x) = 1/x")
    print("当sin(1/x) = -1时，f(x) = -1/x")
    print("当sin(1/x) = 0时，f(x) = 0")
    
    print("\n具体特殊点示例：")
    print("x\t\t1/x\t\tsin(1/x)\t\tf(x)")
    print("-" * 60)
    
    # 找一些具体的特殊点
    for k in range(1, 6):
        x_special = 1/((2*k-1)*np.pi/2)  # sin(1/x) = ±1的点
        if 0.0001 < x_special < 0.1:
            f_special = sin_1_over_x(x_special)
            print(f"{x_special:.6f}\t{1/x_special:.6f}\t{np.sin(1/x_special):.6f}\t\t{f_special:.6f}")
    
    # 7. 进一步分析：寻找使函数值为0的点
    print("\n使f(x) = 0的点（sin(1/x) = 0）：")
    print("x\t\t1/x\t\tf(x)")
    print("-" * 40)
    
    for k in range(1, 6):
        x_zero = 1/(k*np.pi)  # sin(1/x) = 0的点
        if 0.0001 < x_zero < 0.1:
            f_zero = sin_1_over_x(x_zero)
            print(f"{x_zero:.6f}\t{1/x_zero:.6f}\t{f_zero:.6f}")
    
    # 8. 结论
    print("\n" + "=" * 60)
    print("结论")
    print("=" * 60)
    print("函数f(x) = sin(1/x)/x当x→0时：")
    print("1. 是无界量：函数值的绝对值可以任意大")
    print("2. 不是无穷大量：函数值不趋于单一的无穷大值")
    print("3. 函数在x=0附近无限振荡，振幅趋于无穷大")
    print("4. 函数在x=0处无极限")
    print("5. 对于任意M > 0，存在x充分接近0使得|f(x)| > M（无界性）")
    print("6. 但对于任意ε > 0，在x=0的任意小邻域内都存在x使得|f(x)| < ε（不是无穷大量）")
    
    # 9. 创建第三个图形：展示无界性但不是无穷大量的概念
    fig3, ax7 = plt.subplots(1, 1, figsize=(12, 8))
    
    # 在更小的范围内展示振荡
    x_very_small = np.linspace(0.00001, 0.0001, 5000)
    f_very_small = sin_1_over_x(x_very_small)
    
    ax7.plot(x_very_small, f_very_small, 'b-', linewidth=1, alpha=0.8)
    ax7.axhline(y=1000, color='r', linestyle='--', alpha=0.5, label='y = 1000')
    ax7.axhline(y=-1000, color='r', linestyle='--', alpha=0.5, label='y = -1000')
    ax7.axhline(y=0, color='g', linestyle='-', alpha=0.3, label='y = 0')
    ax7.grid(True, alpha=0.3)
    ax7.set_title('f(x) = sin(1/x)/x 展示无界性但不是无穷大量', fontsize=14)
    ax7.set_xlabel('x', fontsize=12)
    ax7.set_ylabel('f(x)', fontsize=12)
    ax7.set_ylim([-2000, 2000])
    ax7.legend()
    
    # 添加说明文字
    ax7.text(0.00002, 1500, '函数值可以超过任意大的M值\n(无界性)', fontsize=10, 
             bbox=dict(boxstyle="round,pad=0.3", facecolor="yellow", alpha=0.5))
    ax7.text(0.00008, -1500, '但函数值也经常回到0附近\n(不是无穷大量)', fontsize=10,
             bbox=dict(boxstyle="round,pad=0.3", facecolor="lightblue", alpha=0.5))
    
    plt.tight_layout()
    plt.savefig('/Users/ssxy/sin_1_over_x_concept.png', dpi=300, bbox_inches='tight')
    print("图形3已保存为：sin_1_over_x_concept.png")
    
    print("\n" + "=" * 60)
    print("分析完成！")
    print("=" * 60)

if __name__ == "__main__":
    main()