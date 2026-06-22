#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
每日学习成果检测文件
功能：运行当天所有 Python 文件并保存评价结果
"""

import os
import sys
import subprocess
from datetime import datetime

# 自动查找 Python 路径
def find_python():
    """尝试找到可用的 Python"""
    python_paths = [
        "/opt/homebrew/bin/python3",
        "/usr/local/bin/python3",
        "/usr/bin/python3",
        "python3",
        "python"
    ]
    
    for path in python_paths:
        try:
            result = subprocess.run([path, "--version"], capture_output=True, timeout=2)
            if result.returncode == 0:
                return path
        except:
            continue
    
    return "python3"  # 默认返回 python3

PYTHON_PATH = find_python()

def run_python_file(filepath):
    """运行 Python 文件并捕获输出"""
    try:
        # 提供空输入，避免 input() 导致 EOFError
        result = subprocess.run(
            [PYTHON_PATH, filepath],
            capture_output=True,
            text=True,
            timeout=10,
            input=""
        )
        return {
            'success': result.returncode == 0,
            'stdout': result.stdout,
            'stderr': result.stderr
        }
    except subprocess.TimeoutExpired:
        return {
            'success': False,
            'stdout': '',
            'stderr': '程序运行超时'
        }
    except Exception as e:
        return {
            'success': False,
            'stdout': '',
            'stderr': str(e)
        }

def get_all_py_files(directory):
    """获取目录下所有 Python 文件"""
    py_files = []
    for file in os.listdir(directory):
        if file.endswith('.py') and file != '检测.py':
            py_files.append(file)
    return py_files

def main():
    # 获取当前目录
    current_dir = os.path.dirname(os.path.abspath(__file__))
    day_number = os.path.basename(current_dir).replace('第', '').replace('天', '')
    
    print(f"=== 第{day_number}天学习成果检测 ===")
    print(f"使用 Python: {PYTHON_PATH}\n")
    
    # 获取所有 Python 文件
    py_files = get_all_py_files(current_dir)
    
    if not py_files:
        print("没有找到需要检测的 Python 文件")
        return
    
    print(f"找到 {len(py_files)} 个文件需要检测\n")
    
    # 运行所有文件并收集结果
    results = []
    for py_file in sorted(py_files):
        filepath = os.path.join(current_dir, py_file)
        print(f"检测文件: {py_file}")
        
        result = run_python_file(filepath)
        results.append({
            'file': py_file,
            'success': result['success'],
            'output': result['stdout'],
            'error': result['stderr']
        })
        
        if result['success']:
            print(f"  ✓ 运行成功")
        else:
            print(f"  ✗ 运行失败: {result['stderr'][:100]}...")
        print()
    
    # 生成评价报告
    success_count = sum(1 for r in results if r['success'])
    total_count = len(results)
    
    if total_count > 0:
        report = f"""
## 第{day_number}天 - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

### 检测结果
- 总文件数: {total_count}
- 成功运行: {success_count}
- 失败运行: {total_count - success_count}
- 成功率: {success_count/total_count*100:.1f}%

### 文件详情
"""
        
        for r in results:
            status = "✓" if r['success'] else "✗"
            report += f"\n#### {status} {r['file']}\n"
            if r['success'] and r['output']:
                report += f"**输出:**\n```\n{r['output']}\n```\n"
            elif not r['success']:
                report += f"**错误:** {r['error']}\n"
        
        # 保存到总览文件
        overview_path = "/Users/ssxy/文稿/Python/python项目/假期学习项目/学习成果总览.md"
        
        with open(overview_path, 'a', encoding='utf-8') as f:
            f.write(report)
            f.write("\n---\n\n")
        
        print(f"\n检测完成！结果已保存到: 学习成果总览.md")
        print(f"成功运行: {success_count}/{total_count} 个文件")
    else:
        print("没有文件需要检测")

if __name__ == "__main__":
    main()
