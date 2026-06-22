#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
工科数学分析基础（下册）PDF OCR提取脚本
使用百度OCR API提取中文内容
"""

import os
import sys
import requests
import base64
import json
from pdf2image import convert_from_path
import time

# 配置参数
API_KEY = input("请输入百度OCR的API Key: ").strip()
SECRET_KEY = input("请输入百度OCR的Secret Key: ").strip()

if not API_KEY or not SECRET_KEY:
    print("错误: API Key和Secret Key不能为空")
    sys.exit(1)

PDF_PATH = "/Users/ssxy/文稿/高等数学/高数教材/工科数学分析基础  下  第3版.pdf"
OUTPUT_FILE = "/Users/ssxy/工科数学分析基础_下册_百度OCR提取结果.txt"

def get_access_token():
    """获取访问令牌"""
    auth_url = f'https://aip.baidubce.com/oauth/2.0/token?grant_type=client_credentials&client_id={API_KEY}&client_secret={SECRET_KEY}'
    
    try:
        response = requests.post(auth_url, timeout=10)
        if response.status_code == 200:
            result = response.json()
            if 'access_token' in result:
                return result['access_token']
            else:
                print(f"错误: {result}")
                return None
        else:
            print(f"HTTP错误: {response.status_code}")
            return None
    except Exception as e:
        print(f"请求失败: {e}")
        return None

def extract_text_from_image(image_path, access_token):
    """使用百度OCR识别图片中的文本"""
    try:
        # 读取图片
        with open(image_path, 'rb') as f:
            img_data = base64.b64encode(f.read()).decode('utf-8')
        
        # OCR识别
        ocr_url = f'https://aip.baidubce.com/rest/2.0/ocr/v1/general_basic?access_token={access_token}'
        headers = {'Content-Type': 'application/x-www-form-urlencoded'}
        data = {'image': img_data, 'language_type': 'CHN_ENG'}
        
        response = requests.post(ocr_url, headers=headers, data=data, timeout=10)
        
        if response.status_code == 200:
            result = response.json()
            if 'words_result' in result:
                return [item['words'] for item in result['words_result']]
            else:
                print(f"识别失败: {result}")
                return []
        else:
            print(f"HTTP错误: {response.status_code}")
            return []
    except Exception as e:
        print(f"识别失败: {e}")
        return []

def main():
    print("=" * 60)
    print("工科数学分析基础（下册）PDF OCR提取工具")
    print("=" * 60)
    
    # 获取访问令牌
    print("\n正在获取访问令牌...")
    access_token = get_access_token()
    if not access_token:
        print("获取访问令牌失败！")
        sys.exit(1)
    print("✓ 访问令牌获取成功")
    
    # 获取PDF信息
    try:
        reader = convert_from_path(PDF_PATH)
        total_pages = len(reader)
        print(f"\nPDF信息:")
        print(f"  文件路径: {PDF_PATH}")
        print(f"  总页数: {total_pages}")
    except Exception as e:
        print(f"错误: 无法读取PDF文件 - {e}")
        sys.exit(1)
    
    # 提取指定页数（从第33页开始，假设这是第五章的开始）
    start_page = 33
    end_page = min(start_page + 20, total_pages)  # 提取20页
    
    print(f"\n开始提取第 {start_page} 到 {end_page} 页内容...")
    
    # 创建输出文件
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        f.write(f"工科数学分析基础（下册）OCR提取结果\n")
        f.write(f"提取页数: 第 {start_page} 到 {end_page} 页\n")
        f.write(f"提取时间: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 60 + "\n\n")
        
        for page_num in range(start_page, end_page + 1):
            print(f"\n处理第 {page_num} 页...")
            
            try:
                # 转换PDF页面为图片
                image = convert_from_path(PDF_PATH, first_page=page_num, last_page=page_num)[0]
                image_path = f"/tmp/page_{page_num}.png"
                image.save(image_path, 'PNG')
                
                # OCR识别
                words = extract_text_from_image(image_path, access_token)
                
                # 保存结果
                f.write(f"\n{'='*20} 第 {page_num} 页 {'='*20}\n")
                if words:
                    for word in words:
                        f.write(f"{word}\n")
                else:
                    f.write("(OCR识别失败或无文本)\n")
                
                # 删除临时文件
                os.remove(image_path)
                
                # 添加延迟，避免请求过快
                time.sleep(1)
                
            except Exception as e:
                print(f"  错误: {e}")
                with open(OUTPUT_FILE, 'a', encoding='utf-8') as f:
                    f.write(f"\n{'='*20} 第 {page_num} 页 {'='*20}\n")
                    f.write(f"(处理失败: {e})\n")
    
    print(f"\n✓ 提取完成！结果已保存到: {OUTPUT_FILE}")
    print(f"✓ 总共提取了 {end_page - start_page + 1} 页内容")

if __name__ == "__main__":
    main()
