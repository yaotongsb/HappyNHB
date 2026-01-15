import re
from docx import Document
from typing import List, Dict, Set
from config import PROJECT_TYPES

def extract_variables_from_template(template_path: str) -> Set[str]:
    doc = Document(template_path)
    variables = set()
    
    for paragraph in doc.paragraphs:
        matches = re.findall(r'\{\{(.*?)\}\}', paragraph.text)
        variables.update(matches)
    
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                matches = re.findall(r'\{\{(.*?)\}\}', cell.text)
                variables.update(matches)
    
    return variables

def extract_all_variables(template_paths: List[str]) -> Dict[str, Set[str]]:
    result = {}
    for path in template_paths:
        result[path] = extract_variables_from_template(path)
    return result

def get_all_unique_variables(template_paths: List[str]) -> List[str]:
    all_variables = set()
    project_type_names = set(PROJECT_TYPES.values())
    
    for path in template_paths:
        variables = extract_variables_from_template(path)
        for var in variables:
            if var not in project_type_names:
                all_variables.add(var)
    
    return sorted(list(all_variables))

def get_variable_mapping(template_paths: List[str]) -> Dict[str, List[str]]:
    mapping = {}
    for path in template_paths:
        variables = extract_variables_from_template(path)
        for var in variables:
            if var not in mapping:
                mapping[var] = []
            mapping[var].append(path)
    return mapping
