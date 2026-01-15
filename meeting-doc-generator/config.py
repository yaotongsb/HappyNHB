import os
from pathlib import Path

BASE_DIR = Path(__file__).parent
TEMPLATES_DIR = BASE_DIR / "templates"
OUTPUTS_DIR = BASE_DIR / "outputs"
CACHE_DIR = BASE_DIR / "cache"

for directory in [TEMPLATES_DIR, OUTPUTS_DIR, CACHE_DIR]:
    directory.mkdir(exist_ok=True)

PROJECT_TYPES = {
    "type_1": "首发",
    "type_2": "再融资",
    "type_3": "新三板",
    "type_4": "公司债",
    "type_5": "并购重组",
    "type_6": "ABS"
}

DOCUMENT_TYPES = [
    "内核委员承诺函",
    "内核会议议程",
    "内核会议决议",
    "内核审核投票表",
    "内核问题答复签字页",
    "内核会议纪要签字页",
    "会议记录签字页",
    "项目尽职调查与信息披露质量评价表"
]

def get_template_path(doc_type: str) -> str:
    filename = f"{doc_type}.docx"
    return str(TEMPLATES_DIR / filename)

def get_all_template_paths() -> list:
    paths = []
    for doc_type in DOCUMENT_TYPES:
        path = get_template_path(doc_type)
        if os.path.exists(path):
            paths.append((doc_type, path))
    return paths
