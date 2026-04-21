#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
图片检查脚本 - 检查 Markdown 文件中的图片是否符合最佳实践
检查项目：
- 图片格式（PNG/JPG vs HTML）
- 图片尺寸（推荐 800x450）
- 文件大小（推荐 ≤100KB）
- 图片路径（是否存在）

用法：
    python check_images.py 输入.md
"""

import sys
import os
import re
from pathlib import Path

# 图片格式要求
ALLOWED_FORMATS = ['.png', '.jpg', '.jpeg', '.gif', '.webp']
FORBIDDEN_FORMATS = ['.html', '.htm', '.svg']

# 尺寸要求
MAX_WIDTH = 1000
MAX_HEIGHT = 600
RECOMMENDED_WIDTH = 800
RECOMMENDED_HEIGHT = 450

# 文件大小要求
MAX_FILE_SIZE = 100 * 1024  # 100KB

def extract_image_paths(md_content):
    """从 Markdown 内容中提取图片路径"""
    # Markdown 图片格式：![alt](path)
    pattern = r'!\[([^\]]*)\]\(([^\)]+)\)'
    matches = re.findall(pattern, md_content)
    return [(alt, path) for alt, path in matches]

def check_image(image_path, md_file_dir):
    """检查单个图片"""
    results = {
        'path': image_path,
        'exists': False,
        'format_ok': True,
        'size_ok': True,
        'dimensions_ok': True,
        'file_size': 0,
        'width': 0,
        'height': 0,
        'warnings': [],
        'errors': []
    }
    
    # 检查是否为 HTML 文件
    if any(image_path.lower().endswith(ext) for ext in FORBIDDEN_FORMATS):
        results['format_ok'] = False
        results['errors'].append(f"[错误] 格式错误：不能使用 {os.path.splitext(image_path)[1]} 文件作为图片")
        return results
    
    # 构建完整路径
    if os.path.isabs(image_path):
        full_path = image_path
    else:
        full_path = os.path.join(md_file_dir, image_path)
    
    # 检查文件是否存在
    if not os.path.exists(full_path):
        results['errors'].append(f"[错误] 文件不存在：{full_path}")
        return results
    
    results['exists'] = True
    results['file_size'] = os.path.getsize(full_path)
    
    # 检查文件大小
    if results['file_size'] > MAX_FILE_SIZE:
        results['size_ok'] = False
        results['warnings'].append(f"[警告] 文件过大：{results['file_size']/1024:.1f}KB（建议≤{MAX_FILE_SIZE/1024:.0f}KB）")
    
    # 检查图片尺寸
    try:
        from PIL import Image
        with Image.open(full_path) as img:
            results['width'], results['height'] = img.size
            
            if results['width'] > MAX_WIDTH or results['height'] > MAX_HEIGHT:
                results['dimensions_ok'] = False
                results['warnings'].append(f"[警告] 尺寸过大：{results['width']}x{results['height']}（建议≤{MAX_WIDTH}x{MAX_HEIGHT}）")
            
            if results['width'] != RECOMMENDED_WIDTH or results['height'] != RECOMMENDED_HEIGHT:
                results['warnings'].append(f"[建议] 建议尺寸：{RECOMMENDED_WIDTH}x{RECOMMENDED_HEIGHT}（当前：{results['width']}x{results['height']}）")
    except ImportError:
        results['warnings'].append("[建议] 未安装 Pillow，无法检查图片尺寸")
    except Exception as e:
        results['warnings'].append(f"[建议] 无法读取图片尺寸：{str(e)}")
    
    return results

def check_markdown_images(md_file):
    """检查 Markdown 文件中的所有图片"""
    print(f"\n[Image Check] Markdown 文件：{md_file}")
    print("=" * 60)
    
    with open(md_file, 'r', encoding='utf-8') as f:
        md_content = f.read()
    
    images = extract_image_paths(md_content)
    
    if not images:
        print("[检查完成] 未发现图片引用")
        return True
    
    print(f"[信息] 发现 {len(images)} 个图片引用\n")
    
    all_ok = True
    for i, (alt, path) in enumerate(images, 1):
        print(f"[{i}/{len(images)}] {path}")
        if alt:
            print(f"    说明：{alt}")
        
        result = check_image(path, os.path.dirname(os.path.abspath(md_file)))
        
        if result['errors']:
            for error in result['errors']:
                print(f"    {error}")
            all_ok = False
        
        if result['warnings']:
            for warning in result['warnings']:
                print(f"    {warning}")
        
        if result['exists'] and result['format_ok'] and result['size_ok'] and result['dimensions_ok']:
            print(f"    [通过] 检查通过")
            
            # 显示文件信息
            if result['file_size'] > 0:
                print(f"    大小：{result['file_size']/1024:.1f}KB")
            if result['width'] > 0:
                print(f"    尺寸：{result['width']}x{result['height']}px")
        
        print()
    
    print("=" * 60)
    if all_ok:
        print("[检查完成] 所有图片检查通过！")
    else:
        print("[检查失败] 发现图片问题，请先修复后再转换")
    
    return all_ok

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("用法：python check_images.py 输入.md")
        print("\n检查 Markdown 文件中的图片是否符合最佳实践：")
        print("  - 图片格式：PNG/JPG（避免 HTML）")
        print("  - 图片尺寸：≤1000x600（推荐 800x450）")
        print("  - 文件大小：≤100KB")
        print("  - 图片路径：确保文件存在")
        sys.exit(1)
    
    md_file = sys.argv[1]
    
    if not os.path.exists(md_file):
        print(f"[错误] 文件不存在：{md_file}")
        sys.exit(1)
    
    success = check_markdown_images(md_file)
    sys.exit(0 if success else 1)
