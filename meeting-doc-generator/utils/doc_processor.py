from docx import Document
from docx.shared import Pt
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from typing import Dict
from config import PROJECT_TYPES

def replace_text_in_runs(runs, placeholder: str, replacement: str):
    """
    在 Run 级别替换文本，处理占位符被分割的情况
    """
    full_text = ''.join([run.text for run in runs])
    
    if placeholder not in full_text:
        return
    
    new_text = full_text.replace(placeholder, replacement)
    
    if len(runs) == 0:
        return
    
    first_run = runs[0]
    
    font_name = first_run.font.name
    font_size = first_run.font.size
    font_bold = first_run.font.bold
    font_italic = first_run.font.italic
    font_color = first_run.font.color.rgb if first_run.font.color else None
    
    first_run.text = new_text
    
    if font_name:
        first_run.font.name = font_name
    if font_size:
        first_run.font.size = font_size
    if font_bold is not None:
        first_run.font.bold = font_bold
    if font_italic is not None:
        first_run.font.italic = font_italic
    if font_color:
        first_run.font.color.rgb = font_color
    
    for i in range(len(runs) - 1, 0, -1):
        runs[i]._element.getparent().remove(runs[i]._element)

def replace_variables(template_path: str, variables: Dict[str, str]) -> Document:
    doc = Document(template_path)
    
    for paragraph in doc.paragraphs:
        for key, value in variables.items():
            placeholder = "{{" + key + "}}"
            if placeholder in paragraph.text:
                replace_text_in_runs(paragraph.runs, placeholder, str(value))
    
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for paragraph in cell.paragraphs:
                    for key, value in variables.items():
                        placeholder = "{{" + key + "}}"
                        if placeholder in paragraph.text:
                            replace_text_in_runs(paragraph.runs, placeholder, str(value))
    
    return doc

def replace_variables_with_project_type(template_path: str, variables: Dict[str, str], project_type: str) -> Document:
    doc = Document(template_path)
    
    for paragraph in doc.paragraphs:
        for key, value in variables.items():
            placeholder = "{{" + key + "}}"
            if placeholder in paragraph.text:
                replace_text_in_runs(paragraph.runs, placeholder, str(value))
        
        for type_key, type_name in PROJECT_TYPES.items():
            placeholder = "{{" + type_name + "}}"
            if placeholder in paragraph.text:
                if type_name == project_type:
                    replace_text_in_runs(paragraph.runs, placeholder, "√")
                else:
                    replace_text_in_runs(paragraph.runs, placeholder, "")
    
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for paragraph in cell.paragraphs:
                    for key, value in variables.items():
                        placeholder = "{{" + key + "}}"
                        if placeholder in paragraph.text:
                            replace_text_in_runs(paragraph.runs, placeholder, str(value))
                    
                    for type_key, type_name in PROJECT_TYPES.items():
                        placeholder = "{{" + type_name + "}}"
                        if placeholder in paragraph.text:
                            if type_name == project_type:
                                replace_text_in_runs(paragraph.runs, placeholder, "√")
                            else:
                                replace_text_in_runs(paragraph.runs, placeholder, "")
    
    return doc

def save_document(doc: Document, output_path: str) -> None:
    doc.save(output_path)
