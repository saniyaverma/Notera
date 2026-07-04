import streamlit as st
from utils.file_handler import save_uploaded_file

st.set_page_config(
    page_title="Notera",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Notera")
st.caption("From notes to knowledge. 🚀")

st.divider()

uploaded_file = st.file_uploader(
    "Upload your course material",
    type=["pdf"]
)

if uploaded_file is not None:
    file_path = save_uploaded_file(uploaded_file)

    st.success(f"✅ {uploaded_file.name} uploaded successfully!")

    st.info(f"Saved at: {file_path}")