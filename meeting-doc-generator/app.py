import streamlit as st
from pathlib import Path
from utils.variable_extractor import get_all_unique_variables, get_variable_mapping
from utils.doc_processor import replace_variables_with_project_type, save_document
from config import (
    PROJECT_TYPES, DOCUMENT_TYPES, 
    TEMPLATES_DIR, OUTPUTS_DIR,
    get_template_path, get_all_template_paths
)

st.set_page_config(page_title="会议文档生成器", page_icon="📄", layout="wide")

def main():
    st.title("📄 轻松内核V1.0")
    
    if 'generated_files' not in st.session_state:
        st.session_state.generated_files = []
    
    if 'show_results' not in st.session_state:
        st.session_state.show_results = False
    
    if 'last_project_type' not in st.session_state:
        st.session_state.last_project_type = None
    
    st.header("第一步：选择项目类型")
    project_type = st.selectbox(
        "请选择项目类型",
        list(PROJECT_TYPES.values())
    )
    
    if 'last_project_type' not in st.session_state or st.session_state.last_project_type != project_type:
        st.session_state.last_project_type = project_type
        st.rerun()
        return
    
    template_paths = get_all_template_paths()
    
    if not template_paths:
        st.error("未找到任何模板文件，请联系管理员上传模板。")
        return
    
    st.info("📋 正在分析模板文件...")
    all_variables = get_all_unique_variables([path for _, path in template_paths])
    
    if not all_variables:
        st.warning("模板中未找到任何变量（{{变量名}}格式），请检查模板文件。")
        return
    
    with st.expander("🔍 查看变量详情"):
        variable_mapping = get_variable_mapping([path for _, path in template_paths])
        for var in all_variables:
            affected_docs = [doc_type for doc_type, path in template_paths 
                           if path in variable_mapping.get(var, [])]
            st.write(f"**{var}** → 影响文档：{', '.join(affected_docs)}")
    
    st.header(f"第二步：填写会议信息（共 {len(all_variables)} 个变量）")
    variables = {}
    
    for var in all_variables:
        variables[var] = st.text_input(var, key=var)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        if st.button("🚀 生成文档", type="primary", use_container_width=True):
            st.session_state.generated_files = []
            st.session_state.show_results = True
            st.session_state.last_project_type = project_type
            
            for doc_type, template_path in template_paths:
                try:
                    doc = replace_variables_with_project_type(template_path, variables, project_type)
                    
                    output_filename = f"{doc_type}_{variables.get('项目名称', '未命名')}.docx"
                    output_path = str(OUTPUTS_DIR / output_filename)
                    save_document(doc, output_path)
                    
                    st.session_state.generated_files.append((doc_type, output_path, output_filename))
                except Exception as e:
                    st.error(f"生成 {doc_type} 失败：{str(e)}")
    
    with col2:
        if st.button("🔄 重新填写", use_container_width=True):
            st.session_state.generated_files = []
            st.session_state.show_results = False
            st.rerun()
    
    if st.session_state.show_results and st.session_state.generated_files:
        st.header("生成结果")
        
        success_count = len(st.session_state.generated_files)
        
        for doc_type, output_path, output_filename in st.session_state.generated_files:
            with open(output_path, 'rb') as f:
                st.download_button(
                    label=f"📥 下载 {doc_type}",
                    data=f,
                    file_name=output_filename,
                    mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                    key=f"download_{doc_type}"
                )
        
        st.success(f"✅ 成功生成 {success_count}/{len(template_paths)} 个文档")

if __name__ == "__main__":
    main()
