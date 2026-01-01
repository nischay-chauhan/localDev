"""LocalDev Streamlit UI - The Autonomous Software House."""

import streamlit as st
import os

from src.localdev import app, create_initial_state


st.set_page_config(
    page_title="LocalDev - AI Software Engineer",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for premium look
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 16px;
        margin-bottom: 2rem;
        text-align: center;
    }
    .main-header h1 {
        color: white;
        font-size: 2.5rem;
        margin: 0;
        font-weight: 700;
    }
    .main-header p {
        color: rgba(255,255,255,0.8);
        font-size: 1.1rem;
        margin-top: 0.5rem;
    }
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 0.75rem 2rem;
        font-size: 1.1rem;
        font-weight: 600;
        border-radius: 12px;
        width: 100%;
        transition: transform 0.2s, box-shadow 0.2s;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.4);
    }
    .file-card {
        background: #1A1D24;
        padding: 1rem;
        border-radius: 12px;
        border: 1px solid #2D3748;
        margin: 0.5rem 0;
    }
    .status-badge {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
    }
    .badge-success { background: #10B981; color: white; }
    .badge-pending { background: #F59E0B; color: white; }
    .badge-error { background: #EF4444; color: white; }
    .code-preview {
        background: #1E1E1E;
        border-radius: 12px;
        padding: 1rem;
        border: 1px solid #333;
    }
    div[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1A1D24 0%, #0E1117 100%);
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="main-header">
    <h1>🏗️ LocalDev</h1>
    <p>The Autonomous AI Software Engineer</p>
</div>
""", unsafe_allow_html=True)

# Initialize session state
if "result" not in st.session_state:
    st.session_state.result = None
if "logs" not in st.session_state:
    st.session_state.logs = []
if "is_running" not in st.session_state:
    st.session_state.is_running = False

# Sidebar
with st.sidebar:
    st.markdown("### ⚙️ Configuration")
    model = st.selectbox("LLM Model", ["qwen2.5-coder", "llama3.2", "codellama"])
    max_retries = st.slider("Max Retries", 1, 5, 3)
    
    st.markdown("---")
    st.markdown("### 📁 Output")
    if os.path.exists("output"):
        files = os.listdir("output")
        if files:
            for f in files:
                st.markdown(f"- `{f}`")
        else:
            st.markdown("*No files generated yet*")
    
    st.markdown("---")
    st.markdown("### 📊 Graph")
    if os.path.exists("docs/workflow_graph.png"):
        st.image("docs/workflow_graph.png", caption="Workflow Graph")

# Main content
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.markdown("### 📝 Task Input")
    task = st.text_area(
        "Describe what you want to build:",
        placeholder="Create a Snake game in Python with arrow key controls...",
        height=120
    )
    
    if st.button("🚀 Build Project", disabled=st.session_state.is_running):
        if task:
            st.session_state.is_running = True
            st.session_state.logs = []
            
            with st.spinner("Building your project..."):
                try:
                    initial_state = create_initial_state(task)
                    st.session_state.result = app.invoke(initial_state)
                    st.session_state.logs.append(f"✅ Completed: {st.session_state.result.get('completed_files', [])}")
                except Exception as e:
                    st.session_state.logs.append(f"❌ Error: {str(e)}")
                    st.error(f"Error: {e}")
            
            st.session_state.is_running = False
            st.rerun()
        else:
            st.warning("Please enter a task description.")
    
    # Plan & Logs
    st.markdown("### 📋 Build Plan")
    if st.session_state.result:
        file_plan = st.session_state.result.get("file_plan", [])
        completed = st.session_state.result.get("completed_files", [])
        
        for f in file_plan:
            status = "success" if f in completed else "pending"
            icon = "✅" if status == "success" else "⏳"
            st.markdown(f"""
            <div class="file-card">
                {icon} <strong>{f}</strong>
                <span class="status-badge badge-{status}">
                    {"Completed" if status == "success" else "Pending"}
                </span>
            </div>
            """, unsafe_allow_html=True)
        
        if st.session_state.result.get("error_count", 0) > 0:
            st.warning(f"Encountered {st.session_state.result['error_count']} error(s)")
    else:
        st.markdown("*Enter a task and click Build to start*")

with col2:
    st.markdown("### 💻 Code Preview")
    
    if st.session_state.result and st.session_state.result.get("completed_files"):
        completed_files = st.session_state.result["completed_files"]
        
        if completed_files:
            selected_file = st.selectbox("Select file to preview:", completed_files)
            
            filepath = f"output/{selected_file}"
            if os.path.exists(filepath):
                with open(filepath, "r") as f:
                    code = f.read()
                
                lang = "python" if selected_file.endswith(".py") else "text"
                st.code(code, language=lang, line_numbers=True)
                
                st.download_button(
                    label="📥 Download File",
                    data=code,
                    file_name=selected_file,
                    mime="text/plain"
                )
    else:
        st.markdown("""
        <div style="
            background: #1A1D24;
            border: 2px dashed #333;
            border-radius: 16px;
            padding: 4rem 2rem;
            text-align: center;
            color: #666;
        ">
            <p style="font-size: 3rem; margin: 0;">💻</p>
            <p style="margin-top: 1rem;">Code preview will appear here</p>
        </div>
        """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: #666;'>Built with LangGraph + Ollama | LocalDev v0.1</p>",
    unsafe_allow_html=True
)
