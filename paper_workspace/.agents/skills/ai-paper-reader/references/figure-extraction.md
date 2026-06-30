# 图表提取

从论文 PDF 中提取图表时阅读本文件。

## 应该提取哪些图

只提取能帮助后续解释的图表：

- 架构图。
- 方法或数据流图。
- 关键结果曲线或表格。
- 消融实验或 scaling 图。
- 技术分类或对比图。

跳过装饰图片、logo、重复的数据集示例和信息量很低的截图。

## 推荐工具

优先使用内置脚本：

```bash
python .agents/skills/ai-paper-reader/scripts/extract_figures.py paper-notes/<slug>/paper.pdf paper-notes/<slug>/images
```

该脚本会尝试用 PyMuPDF 同时提取矢量绘图区域和嵌入式图片。

## 命名方式

提取后，把有用的图片重命名为：

```text
fig1_arch_overall.png
fig2_method_training.png
fig3_result_scaling.png
fig4_ablation_components.png
```

确定图表用途后，优先使用描述性名称，而不是保留页码式名称。

## 笔记中的图注格式

```markdown
![架构图](images/fig1_arch_overall.png)

**图示内容**：

**关键信息**：
- 

**对应论文位置**：
```

## 手动裁剪

如果自动提取漏掉了某张图，可以用 PyMuPDF 手动裁剪：

```python
import fitz

doc = fitz.open("paper.pdf")
page = doc[page_num - 1]
clip = fitz.Rect(x0, y0, x1, y1)
pix = page.get_pixmap(matrix=fitz.Matrix(300 / 72, 300 / 72), clip=clip)
pix.save("images/fig1_arch_overall.png")
doc.close()
```

可以先快速渲染页面，或用 PDF 阅读器估算坐标。
