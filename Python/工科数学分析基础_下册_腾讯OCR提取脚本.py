#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
工科数学分析基础（下册）PDF OCR提取脚本
使用腾讯云OCR API提取中文内容
"""

import os
import sys
import requests
import base64
import json
import hmac
import hashlib
import time
from pdf2image import convert_from_path
import time as time_module

# 配置参数
SECRET_ID = input("请输入腾讯云Secret ID: ").strip()
SECRET_KEY = input("请输入腾讯云Secret Key: ").strip()

if not SECRET_ID or not SECRET_KEY:
    print("错误: Secret ID和Secret Key不能为空")
    sys.exit(1)

PDF_PATH = "/Users/ssxy/文稿/高等数学/高数教材/工科数学分析基础  下  第3版.pdf"
OUTPUT_FILE = "/Users/ssxy/工科数学分析基础_下册_腾讯OCR提取结果.txt"

def generate_signature(secret_key, method, uri, params, headers, timestamp):
    """生成签名"""
    # 构造签名字符串
    canonical_request = f"{method}\n{uri}\n{params}\n{headers}\n{headers}\n{timestamp}"
    
    # 计算签名
    signature = hmac.new(
        secret_key.encode('utf-8'),
        canonical_request.encode('utf-8'),
        hashlib.sha256
    ).hexdigest()
    
    return signature

def get_access_token():
    """获取访问令牌"""
    # 腾讯云OCR不需要访问令牌，直接使用密钥即可
    return None

def extract_text_from_image(image_path, secret_id, secret_key):
    """使用腾讯云OCR识别图片中的文本"""
    try:
        # 读取图片
        with open(image_path, 'rb') as f:
            img_data = base64.b64encode(f.read()).decode('utf-8')
        
        # 构造请求参数
        timestamp = str(int(time_module.time()))
        service = "ocr"
        action = "GeneralBasicOCR"
        version = "2018-11-19"
        
        # 构造签名字符串
        params = f"Action={action}&Version={version}&Timestamp={timestamp}"
        headers = "Content-Type:application/json"
        uri = f"/{service}/{version}"
        
        # 计算签名
        signature = generate_signature(secret_key, "POST", uri, params, headers, timestamp)
        
        # 构造请求头
        auth_header = f"TC3-HMAC-SHA256 Credential={secret_id}/{timestamp}/ocr/tc3_request, SignedHeaders=content-type;host, Signature={signature}"
        
        # 构造请求体
        request_body = {
            "ImageBase64": img_data,
            "Config": json.dumps({"LanguageType": "1"})
        }
        
        # 发送请求
        url = f"https://ocr.tencentcloudapi.com/"
        headers = {
            "Content-Type": "application/json",
            "Authorization": auth_header,
            "X-TC-Action": action,
            "X-TC-Timestamp": timestamp,
            "X-TC-Version": version,
            "Host": "ocr.tencentcloudapi.com"
        }
        
        response = requests.post(url, json=request_body, headers=headers, timeout=10)
        
        if response.status_code == 200:
            result = response.json()
            if 'Response' in result and 'TextDetections' in result['Response']:
                return [item['DetectedText'] for item in result['Response']['TextDetections']]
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
    print("\n正在初始化腾讯云OCR...")
    access_token = get_access_token()
    print("✓ 腾讯云OCR初始化成功")
    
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
        f.write(f"提取时间: {time_module.strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 60 + "\n\n")
        
        for page_num in range(start_page, end_page + 1):
            print(f"\n处理第 {page_num} 页...")
            
            try:
                # 转换PDF页面为图片
                image = convert_from_path(PDF_PATH, first_page=page_num, last_page=page_num)[0]
                image_path = f"/tmp/page_{page_num}.png"
                image.save(image_path, 'PNG')
                
                # OCR识别
                words = extract_text_from_image(image_path, SECRET_ID, SECRET_KEY)
                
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
                time_module.sleep(1)
                
            except Exception as e:
                print(f"  错误: {e}")
                with open(OUTPUT_FILE, 'a', encoding='utf-8') as f:
                    f.write(f"\n{'='*20} 第 {page_num} 页 {'='*20}\n")
                    f.write(f"(处理失败: {e})\n")
    
    print(f"\n✓ 提取完成！结果已保存到: {OUTPUT_FILE}")
    print(f"✓ 总共提取了 {end_page - start_page + 1} 页内容")

if __name__ == "__main__":
    main()
