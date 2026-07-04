import streamlit as st

from utils.file_handler import save_uploaded_file
from utils.pdf_parser import extract_text
from utils.text_splitter import split_text
from utils.embeddings import get_embedding_model
from utils.retriever import (
    create_vector_store,
    get_retriever
)
from utils.llm import (
    get_llm,
    generate_answer
)

# ----------------------------
# Page Configuration
# ----------------------------

st.set_page_config(
    page_title="Notera",
    page_icon="📚",
    layout="wide"
)

# ----------------------------
# Session State
# ----------------------------

if "retriever" not in st.session_state:
    st.session_state.retriever = None

# ----------------------------
# Header
# ----------------------------

st.title("📚 Notera")
st.caption("From notes to knowledge. 🚀")

st.divider()

# ----------------------------
# File Upload
# ----------------------------

uploaded_file = st.file_uploader(
    "Upload your course material",
    type=["pdf"]
)

# ----------------------------
# Processing Pipeline
# ----------------------------

if uploaded_file:

    with st.spinner("Processing your notes..."):

        # Save PDF
        file_path = save_uploaded_file(uploaded_file)

        # Extract Text
        extracted_text = extract_text(file_path)

        # Split into Chunks
        chunks = split_text(extracted_text)

        # Embeddings
        embedding_model = get_embedding_model()

        # Vector Store
        vector_store = create_vector_store(
            chunks,
            embedding_model
        )

        # Retriever
        retriever = get_retriever(vector_store)

        # Save retriever
        st.session_state.retriever = retriever

    st.success("🎉 Your course material is ready!")

    st.success(f"📄 Text Extracted")

    st.success(f"🧩 {len(chunks)} Chunks Created")

    st.success("🧠 Knowledge Base Created")

    st.divider()

    with st.expander("📄 View Extracted Text"):
        st.text(extracted_text[:1000])

    with st.expander("🧩 View Sample Chunks"):

        for i, chunk in enumerate(chunks[:3]):
            st.markdown(f"### Chunk {i+1}")
            st.write(chunk)
            st.divider()

# ----------------------------
# Ask Questions
# ----------------------------

if st.session_state.retriever:

    st.divider()

    st.header("💬 Ask Notera")

    question = st.text_input(
        "Ask something from your notes..."
    )

    if question:

        results = st.session_state.retriever.invoke(question)
        
        llm = get_llm()
        
        response = generate_answer(
            llm,
            results,
            question
        )
        
        st.subheader("🤖 Notera")
        st.write(response.content)