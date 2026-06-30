#!/usr/bin/env python3
"""使用 PyMuPDF 从论文 PDF 中提取候选图表。"""

from __future__ import annotations

import argparse
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, add_help=False)
    parser._positionals.title = "位置参数"
    parser._optionals.title = "可选参数"
    parser.add_argument("-h", "--help", action="help", help="显示帮助信息并退出")
    parser.add_argument("pdf", help="输入 PDF 路径")
    parser.add_argument("output_dir", help="提取图片的输出目录")
    parser.add_argument("--dpi", type=int, default=220, help="渲染 DPI")
    parser.add_argument("--min-size", type=float, default=100.0, help="PDF 点单位下的最小宽度/高度")
    args = parser.parse_args()

    try:
        import fitz  # type: ignore
    except ImportError as exc:
        raise SystemExit("需要安装 PyMuPDF。安装命令：pip install pymupdf") from exc

    pdf_path = Path(args.pdf)
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    doc = fitz.open(pdf_path)
    zoom = args.dpi / 72
    matrix = fitz.Matrix(zoom, zoom)
    vector_count = 0
    embedded_count = 0

    for page_index, page in enumerate(doc):
        page_no = page_index + 1

        try:
            rects = page.cluster_drawings(x_tolerance=3, y_tolerance=3)
        except Exception:
            rects = []

        for rect_index, rect in enumerate(rects, start=1):
            if rect.width < args.min_size or rect.height < args.min_size:
                continue
            clip = (rect + (-10, -10, 10, 10)) & page.rect
            pix = page.get_pixmap(matrix=matrix, clip=clip)
            path = output_dir / f"p{page_no}_vec{rect_index}.png"
            pix.save(path)
            vector_count += 1

        for image_index, image in enumerate(page.get_images(full=True), start=1):
            xref = image[0]
            base = doc.extract_image(xref)
            if base.get("width", 0) < 100 or base.get("height", 0) < 100:
                continue
            ext = base.get("ext", "png")
            path = output_dir / f"p{page_no}_img{image_index}.{ext}"
            path.write_bytes(base["image"])
            embedded_count += 1

    doc.close()
    print(f"已提取 {vector_count} 个矢量候选图和 {embedded_count} 个嵌入式图片到 {output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
