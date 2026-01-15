from docx import Document
import re

def check_template_variables(template_path):
    doc = Document(template_path)
    
    print(f"\n检查文件: {template_path}")
    print("=" * 50)
    
    print("\n段落中的变量:")
    for i, paragraph in enumerate(doc.paragraphs):
        if "{{" in paragraph.text and "}}" in paragraph.text:
            print(f"段落 {i}: {paragraph.text}")
            print(f"  Runs数量: {len(paragraph.runs)}")
            for j, run in enumerate(paragraph.runs):
                if "{{" in run.text or "}}" in run.text:
                    print(f"    Run {j}: '{run.text}'")
    
    print("\n表格中的变量:")
    for table_idx, table in enumerate(doc.tables):
        for row_idx, row in enumerate(table.rows):
            for cell_idx, cell in enumerate(row.cells):
                if "{{" in cell.text and "}}" in cell.text:
                    print(f"表格 {table_idx}, 行 {row_idx}, 列 {cell_idx}: {cell.text}")
                    for para_idx, paragraph in enumerate(cell.paragraphs):
                        if "{{" in paragraph.text and "}}" in paragraph.text:
                            print(f"  段落 {para_idx}: {paragraph.text}")
                            print(f"    Runs数量: {len(paragraph.runs)}")
                            for run_idx, run in enumerate(paragraph.runs):
                                if "{{" in run.text or "}}" in run.text:
                                    print(f"      Run {run_idx}: '{run.text}'")

if __name__ == "__main__":
    import os
    from pathlib import Path
    
    templates_dir = Path(__file__).parent / "templates"
    
    for template_file in templates_dir.glob("*.docx"):
        check_template_variables(str(template_file))
