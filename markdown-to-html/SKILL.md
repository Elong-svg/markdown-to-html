---
name: markdown-to-html
description: Markdown 转 HTML 一键转换技能 - 支持 4 套专业模板（蓝/红/绿/紫），自动排版，完整内容转换
triggers:
  - markdown 转 html
  - md 转 html
  - markdown 转换
  - 生成 html
  - 一键转换
  - markdown-to-html
  - md2html
version: 1.0.0
author: Claw
---

# markdown-to-html 技能

## 技能概述

**核心功能**：将 Markdown 文档一键转换为专业的 HTML 网页，支持 4 套颜色模板。

**转换时间**：5-10 秒（不会长线程崩溃）

**特点**：
- ✅ 一键转换 - 一个命令完成
- ✅ 4 套模板 - 蓝/红/绿/紫随意切换
- ✅ 自动排版 - 专业学术风格
- ✅ 完整内容 - 所有文字、表格、代码都保留
- ✅ 表格优化 - 自动修复表格格式问题

---

## 快速开始

### 基本用法

```bash
# 使用默认蓝色模板
python scripts/md2html_pro.py 输入.md

# 指定输出文件
python scripts/md2html_pro.py 输入.md 输出.html

# 使用红色模板
python scripts/md2html_pro.py 输入.md 输出.html red

# 使用绿色模板
python scripts/md2html_pro.py 输入.md 输出.html green

# 使用紫色模板
python scripts/md2html_pro.py 输入.md 输出.html purple
```

### 在对话中调用

```
使用 markdown-to-html 技能，将 文档.md 转换为 HTML
```

**默认使用蓝色模板**，如需其他颜色请说明：
- "使用红色模板"
- "使用绿色模板"
- "使用紫色模板"

### 🔍 图片检查（推荐）

转换前建议先检查图片是否符合规范：

```bash
# 检查图片格式、尺寸、路径
python scripts/check_images.py 输入.md
```

**检查项目**：
- ✅ 图片格式（PNG/JPG vs HTML）
- ✅ 图片尺寸（≤1000x600）
- ✅ 文件大小（≤100KB）
- ✅ 图片路径（文件是否存在）

---

## 支持的模板

| 模板名 | 颜色 | 适用场景 |
|--------|------|---------|
| **blue** | 深蓝色 | 学术报告、技术文档、企业文档 |
| **red** | 深红色 | 专业报告、投资建议、正式文档 |
| **green** | 深绿色 | 自然主题、环保文档、健康报告 |
| **purple** | 深紫色 | 优雅风格、创意文档、设计报告 |

---

## 功能特性

### ✅ 完整内容转换

- ✅ 标题（H1-H6）
- ✅ 段落（支持粗体、斜体）
- ✅ 列表（有序/无序）
- ✅ 表格（自动修复格式）
- ✅ 代码块（带语法高亮）
- ✅ 引用块
- ✅ 链接
- ✅ 图片（保留引用）

### ✅ 表格自动修复

自动在表格前后添加空行，确保所有 Markdown 表格都能正确转换为 HTML `<table>` 元素。

**修复前**：
```markdown
**设计模板**:
| 类型 | 封面图案 | 视觉风格 |
|------|---------|---------|
| report | fullbleed | 深色背景 |
```

**修复后**：
```markdown
**设计模板**:

| 类型 | 封面图案 | 视觉风格 |
|------|---------|---------|
| report | fullbleed | 深色背景 |

```

### ✅ 专业排版

- 渐变背景（根据主题颜色）
- 白色卡片式布局
- 分级标题样式
- 专业表格样式（渐变表头）
- 代码高亮
- 引用样式
- 悬停效果

---

## 技术细节

### 脚本结构

```
markdown-to-html/
├── SKILL.md                      # 技能主文档
├── scripts/
│   └── md2html_pro.py           # 核心转换脚本
└── templates/                    # 模板目录（可选）
    ├── blue.html
    ├── red.html
    ├── green.html
    └── purple.html
```

### 依赖库

```bash
pip install markdown
```

### 转换流程

1. **读取 Markdown** - 读取.md 文件内容
2. **预处理** - 自动修复表格格式
3. **Markdown 解析** - 使用 markdown 库转换为 HTML
4. **模板应用** - 套用选定的颜色模板
5. **输出 HTML** - 保存为.html 文件

---

## 使用示例

### 示例 1：转换学术报告

```bash
python scripts/md2html_pro.py 会计研究综述.md 会计研究综述.html blue
```

**效果**：深蓝色学术风格，适合学术报告

### 示例 2：转换投资建议

```bash
python scripts/md2html_pro.py 投资报告.md 投资报告.html red
```

**效果**：深红色专业风格，适合投资建议

### 示例 3：转换技能文档

```bash
python scripts/md2html_pro.py 技能清单.md 技能清单.html green
```

**效果**：深绿色自然风格，适合技能文档

---

## 输出规格

| 属性 | 值 |
|------|-----|
| **文件格式** | HTML5 |
| **编码** | UTF-8 |
| **响应式** | 支持（最大宽度 1400px） |
| **字体** | Georgia + Microsoft YaHei |
| **表格** | 渐变表头 + 斑马纹 |
| **代码** | 语法高亮 |
| **兼容性** | 所有现代浏览器 |

---

## 常见问题

### Q1: 表格没有正确转换怎么办？

**A**: 脚本已自动修复表格格式。如果仍有问题，检查 Markdown 表格语法：
- 确保有分隔行（`|------|------|`）
- 确保列对齐
- 确保前后有空行

### Q2: 可以自定义颜色吗？

**A**: 可以！修改脚本中的 `COLOR_THEMES` 字典：

```python
COLOR_THEMES = {
    'custom': {
        'name': '自定义颜色',
        'primary': '#你的主色',
        'secondary': '#你的次级色',
        'accent': '#你的强调色',
        'light': '#你的浅色'
    }
}
```

### Q3: 支持图片转换吗？

**A**: 支持图片引用保留，但不会转换图片文件本身。图片路径会原样保留在 HTML 中。

---

## 📸 图片处理最佳实践（重要！）

### 图片格式要求

**✅ 推荐格式**：PNG、JPG
- 使用静态图片文件（`.png`、`.jpg`）
- 避免使用 HTML 文件作为图片源（`.html`）
- 避免使用 SVG（除非特殊需求）

### 图片尺寸标准

**✅ 推荐尺寸**：
- **宽度**：800px（最大不超过 1000px）
- **高度**：450px（保持 16:9 比例）
- **文件大小**：20KB-100KB

**❌ 避免尺寸**：
- 宽度过大（如 1200px、1920px）会导致 HTML 中图表爆开
- 文件过大（如 >200KB）会影响加载速度

### 图片路径规范

**✅ 推荐做法**：
```markdown
# 图片与 Markdown 文件在同一目录
![描述](image.png)

# 或使用子目录（但需确保技能支持）
![描述](images/image.png)
```

**❌ 避免做法**：
```markdown
# 避免复杂的相对路径
![描述](../../charts/image.png)

# 避免使用 HTML 文件作为图片
![描述](chart.html)
```

### 图片居中显示

**已自动处理**：
- 图片自动居中显示
- 添加圆角边框（10px）
- 添加阴影效果
- 响应式尺寸（max-width: 100%）

**CSS 样式**：
```css
img {
  max-width: 100%;
  height: auto;
  display: block;
  margin: 30px auto;
  border-radius: 10px;
  box-shadow: 0 4px 15px rgba(0,0,0,0.15);
}
```

### 图表生成建议

如果使用 Plotly 生成图表：

```python
# ✅ 推荐：适合文档嵌入的尺寸
fig.write_image("chart.png", width=800, height=450, scale=1)

# ❌ 避免：尺寸过大
fig.write_image("chart.png", width=1200, height=600, scale=2)
```

### 检查清单

转换前请检查：
- [ ] 图片格式为 PNG 或 JPG
- [ ] 图片尺寸 ≤ 800x450
- [ ] 图片文件大小 ≤ 100KB
- [ ] 图片路径正确（与 Markdown 同目录）
- [ ] 不使用 HTML 文件作为图片源

### Q4: 转换大文件会慢吗？

**A**: 不会！15,000 字符的文件只需 1-2 秒即可完成转换。

---

## 更新日志

### v1.1.0 (2026-04-05) - 图片优化版

- ✅ **新增图片居中样式** - 所有图片自动居中显示
- ✅ **新增图片美化效果** - 圆角边框（10px）+ 阴影效果
- ✅ **新增响应式尺寸** - max-width: 100%, height: auto
- ✅ **新增图片处理最佳实践文档** - 详细规范说明
- ✅ **优化 CSS 模板** - 图片与文档风格统一
- 📝 **经验总结**：基于网易商业计划书项目实战优化

### v1.0.0 (2026-04-04)

- ✅ 初始版本发布
- ✅ 支持 4 套颜色模板
- ✅ 自动表格修复
- ✅ 完整内容转换
- ✅ 专业排版

---

## 参考文档

- [md2html_pro.py](scripts/md2html_pro.py) - 核心转换脚本
- [templates/](templates/) - 模板目录（可选）

---

**技能位置**: `C:\Users\吴传奇\.workbuddy\skills\markdown-to-html\`

**创建日期**: 2026-04-04  
**维护者**: Claw
