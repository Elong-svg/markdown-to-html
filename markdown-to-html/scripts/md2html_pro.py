#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Markdown to HTML 一键转换脚本 v4.1
多套模板 | 颜色自定义 | 自动排版 | 图片居中优化

更新日志 v4.1 (2026-04-05):
- 新增：图片自动居中样式
- 新增：图片圆角边框和阴影效果
- 新增：响应式图片尺寸（max-width: 100%）
- 优化：图片与文档整体风格统一

使用经验：
- 图片格式：PNG/JPG（避免使用 HTML 文件）
- 图片尺寸：800x450（避免过大导致爆开）
- 图片路径：与 Markdown 同目录（避免子目录引用）
"""

import markdown
import sys
import os
import re

# 多套颜色模板
COLOR_THEMES = {
    'blue': {'name': '深蓝色学术', 'primary': '#1a365d', 'secondary': '#2c5282', 'accent': '#2b6cb0', 'light': '#ebf4ff'},
    'red': {'name': '深红色专业', 'primary': '#742A2A', 'secondary': '#9B2C2C', 'accent': '#C53030', 'light': '#FED7D7'},
    'green': {'name': '深绿色自然', 'primary': '#22543D', 'secondary': '#276749', 'accent': '#38A169', 'light': '#C6F6D5'},
    'purple': {'name': '深紫色优雅', 'primary': '#44337A', 'secondary': '#553C9A', 'accent': '#6B46C1', 'light': '#E9D8FD'},
}

def get_css_template(theme='blue'):
    """获取指定主题的 CSS 模板"""
    if theme not in COLOR_THEMES:
        theme = 'blue'
    
    t = COLOR_THEMES[theme]
    bg = f"linear-gradient(135deg, {t['primary']} 0%, {t['secondary']} 50%, {t['primary']} 100%)"
    
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{{{TITLE}}}}</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ font-family: Georgia, "Microsoft YaHei", serif; line-height: 1.8; color: #2D3748; background: {bg}; min-height: 100vh; }}
        .container {{ max-width: 1400px; margin: 0 auto; padding: 40px 20px; }}
        .header {{ background: {bg}; color: white; padding: 80px 60px; border-radius: 20px; margin-bottom: 50px; box-shadow: 0 20px 60px rgba(0,0,0,0.4); text-align: center; }}
        .header h1 {{ font-size: 3em; margin-bottom: 20px; font-weight: 700; text-shadow: 2px 2px 4px rgba(0,0,0,0.3); }}
        .header .subtitle {{ font-size: 1.5em; opacity: 0.95; }}
        .header .meta {{ margin-top: 30px; padding-top: 30px; border-top: 2px solid rgba(255,255,255,0.3); display: flex; justify-content: center; gap: 60px; font-size: 1.1em; flex-wrap: wrap; }}
        .section {{ background: white; border-radius: 20px; padding: 50px; margin-bottom: 40px; box-shadow: 0 10px 40px rgba(0,0,0,0.15); }}
        .section h1 {{ color: {t['primary']}; font-size: 2.5em; margin-bottom: 30px; padding-bottom: 20px; border-bottom: 4px solid {t['secondary']}; font-weight: 700; }}
        .section h2 {{ color: {t['secondary']}; font-size: 2em; margin: 40px 0 25px 0; padding-bottom: 15px; border-bottom: 3px solid #e2e8f0; font-weight: 600; }}
        .section h3 {{ color: {t['accent']}; font-size: 1.5em; margin: 30px 0 20px 0; font-weight: 600; }}
        .section h4 {{ color: {t['accent']}; font-size: 1.2em; margin: 25px 0 15px 0; font-weight: 600; }}
        .section p {{ margin: 20px 0; color: #4A5568; font-size: 1.05em; text-align: justify; }}
        .section ul, .section ol {{ margin: 20px 0 20px 40px; line-height: 2.2; }}
        .section li {{ margin: 12px 0; color: #4A5568; }}
        .section strong {{ color: {t['primary']}; font-weight: 600; }}
        .highlight-box {{ background: linear-gradient(135deg, {t['light']} 0%, #e2e8f0 100%); border-left: 5px solid {t['secondary']}; padding: 30px; margin: 30px 0; border-radius: 10px; box-shadow: 0 4px 15px rgba(0,0,0,0.08); }}
        table {{ width: 100%; border-collapse: collapse; margin: 20px 0; font-size: 0.95em; box-shadow: 0 4px 15px rgba(0,0,0,0.1); border-radius: 10px; overflow: hidden; }}
        table thead {{ background: {bg}; color: white; }}
        table th {{ padding: 18px 12px; text-align: left; font-weight: 600; text-transform: uppercase; font-size: 0.85em; letter-spacing: 0.5px; }}
        table td {{ padding: 15px 12px; border-bottom: 1px solid #e2e8f0; color: #4A5568; }}
        table tbody tr:nth-child(even) {{ background-color: #f7fafc; }}
        table tbody tr:hover {{ background-color: #edf2f7; }}
        a {{ color: {t['accent']}; text-decoration: none; }}
        a:hover {{ text-decoration: underline; }}
        .footer {{ background: {bg}; color: white; padding: 40px; border-radius: 20px; margin-top: 50px; text-align: center; box-shadow: 0 10px 40px rgba(0,0,0,0.3); }}
        code {{ background: #f7fafc; padding: 2px 6px; border-radius: 3px; font-family: Consolas, monospace; font-size: 0.9em; color: {t['secondary']}; }}
        pre {{ background: {t['primary']}; color: white; padding: 20px; border-radius: 8px; overflow-x: auto; margin: 20px 0; }}
        pre code {{ background: none; padding: 0; color: white; }}
        blockquote {{ border-left: 4px solid {t['accent']}; padding-left: 20px; margin: 20px 0; color: #4A5568; font-style: italic; }}
        hr {{ border: none; border-top: 2px solid #e2e8f0; margin: 40px 0; }}
        img {{ max-width: 100%; height: auto; display: block; margin: 30px auto; border-radius: 10px; box-shadow: 0 4px 15px rgba(0,0,0,0.15); }}
        .section p:has(img) {{ text-align: center; }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>{{{{TITLE}}}}</h1>
            <div class="subtitle">{{{{SUBTITLE}}}}</div>
            <div class="meta">
                <span>📅 {{{{DATE}}}}</span>
                <span>📄 {{{{CHARS}}}} 字符</span>
                <span>✨ {COLOR_THEMES[theme]['name']}排版</span>
            </div>
        </div>
        <div class="section">
{{{{CONTENT}}}}
        </div>
        <div class="footer">
            <p><strong>Markdown to HTML 一键转换 v4.0</strong> | {COLOR_THEMES[theme]['name']}风格</p>
            <p>完整内容 + 专业排版 | 原始文件：{{{{SOURCE_FILE}}}}</p>
            <p>生成时间：{{{{DATE}}}}</p>
        </div>
    </div>
</body>
</html>
"""

def convert_md_to_html(md_file, output_file=None, theme='blue'):
    """一键转换 Markdown 为 HTML"""
    
    with open(md_file, 'r', encoding='utf-8') as f:
        md_content = f.read()
    
    # 预处理：在表格前后添加空行
    table_pattern = r'(\n?)(\|.+\|\n\|.+-.*\|(\n\|.+\|)*)'
    def add_newlines(match):
        return '\n\n' + match.group(2) + '\n'
    md_content = re.sub(table_pattern, add_newlines, md_content)
    
    html_body = markdown.markdown(md_content, extensions=['extra', 'codehilite', 'tables', 'toc'])
    title = md_content.split('\n')[0].lstrip('#').strip() if md_content.startswith('#') else '文档标题'
    
    css_template = get_css_template(theme)
    html_full = css_template.replace('{{TITLE}}', title)
    html_full = html_full.replace('{{SUBTITLE}}', '专业文档')
    html_full = html_full.replace('{{DATE}}', '2026 年 4 月 4 日')
    html_full = html_full.replace('{{CHARS}}', f'{len(md_content):,}')
    html_full = html_full.replace('{{CONTENT}}', html_body)
    html_full = html_full.replace('{{SOURCE_FILE}}', os.path.basename(md_file))
    
    if not output_file:
        output_file = md_file.replace('.md', '.html')
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html_full)
    
    print(f'[SUCCESS] 转换完成！')
    print(f'主题：{COLOR_THEMES[theme]["name"]}')
    print(f'原始文件：{os.path.basename(md_file)} ({len(md_content):,} 字符)')
    print(f'输出文件：{os.path.basename(output_file)}')

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('用法：python md2html_pro.py <markdown 文件> [输出文件] [主题]')
        print('主题选项：blue (默认), red, green, purple')
        print('示例：')
        print('  python md2html_pro.py 文档.md')
        print('  python md2html_pro.py 文档.md 输出.html red')
    else:
        md_file = sys.argv[1]
        output_file = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith('-') else None
        theme = 'blue'
        for arg in sys.argv[3:]:
            if arg in COLOR_THEMES:
                theme = arg
        convert_md_to_html(md_file, output_file, theme)
