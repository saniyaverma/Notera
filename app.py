import streamlit as st

from utils.file_handler import save_uploaded_file
from utils.pdf_parser import extract_text
from utils.text_splitter import split_text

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

    # Save the uploaded PDF
    file_path = save_uploaded_file(uploaded_file)

    st.success(f"✅ {uploaded_file.name} uploaded successfully!")

    st.info(f"📂 File stored successfully.")

    # Extract text from the PDF
    extracted_text = extract_text(file_path)
    chunks = split_text(extracted_text)

    st.divider()

    st.subheader("🧩 Text Chunks")
    st.success(f"Total Chunks Created: {len(chunks)}")
    for i, chunk in enumerate(chunks[:3]):
       with st.expander(f"Chunk {i+1}"):
          st.write(chunk)