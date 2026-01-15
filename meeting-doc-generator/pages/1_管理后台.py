import streamlit as st
from pathlib import Path
from utils.variable_extractor import get_all_unique_variables
from config import (
    PROJECT_TYPES, DOCUMENT_TYPES, 
    TEMPLATES_DIR, get_template_path
)

st.set_page_config(page_title="管理后台", page_icon="🔧", layout="wide")

def main():
    st.title("🔧 管理后台")
    
    tab1, tab2 = st.tabs(["模板管理", "模板预览"])
    
    with tab1:
        st.header("上传新模板")
        
        col1, col2 = st.columns(2)
        
        with col1:
            doc_type = st.selectbox("文档类型", DOCUMENT_TYPES)
        
        with col2:
            uploaded_file = st.file_uploader(
                "选择模板文件",
                type=['docx'],
                key="upload_template"
            )
        
        if uploaded_file is not None:
            if st.button("上传模板", type="primary"):
                save_path = get_template_path(doc_type)
                
                with open(save_path, 'wb') as f:
                    f.write(uploaded_file.getbuffer())
                
                st.success(f"✅ 模板已上传：{save_path}")
                
                variables = get_all_unique_variables([save_path])
                if variables:
                    st.info(f"📋 模板中包含 {len(variables)} 个变量：")
                    st.write(", ".join(variables))
                else:
                    st.warning("⚠️ 未在模板中找到变量（请使用 {{变量名}} 格式）")
        
        st.divider()
        
        st.header("现有模板列表")
        
        templates_found = []
        for doc_type in DOCUMENT_TYPES:
            template_path = get_template_path(doc_type)
            
            if Path(template_path).exists():
                templates_found.append((doc_type, template_path))
        
        if templates_found:
            for doc_type, path in templates_found:
                col1, col2, col3 = st.columns([3, 1, 1])
                
                with col1:
                    st.text(f"📄 {doc_type}")
                
                with col2:
                    variables = get_all_unique_variables([path])
                    st.text(f"📋 {len(variables)} 个变量")
                
                with col3:
                    if st.button("删除", key=f"delete_{doc_type}"):
                        Path(path).unlink()
                        st.rerun()
        else:
            st.info("暂无模板")
    
    with tab2:
        st.header("模板预览")
        
        selected_doc_type = st.selectbox("选择文档类型", DOCUMENT_TYPES)
        
        template_path = get_template_path(selected_doc_type)
        
        if Path(template_path).exists():
            st.success(f"✅ 模板文件存在：{template_path}")
            
            variables = get_all_unique_variables([template_path])
            if variables:
                st.subheader("📋 包含的变量")
                for i, var in enumerate(variables, 1):
                    st.write(f"{i}. {var}")
            else:
                st.warning("⚠️ 未在模板中找到变量")
        else:
            st.error(f"❌ 模板文件不存在：{template_path}")

if __name__ == "__main__":
    main()
