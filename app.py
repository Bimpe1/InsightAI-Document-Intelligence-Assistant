import streamlit as st
from pypdf import PdfReader
from utils.chunker import chunk_text
#from utils.embeddings import create_embeddings
from utils.search import search_chunks

st.set_page_config(
    page_title="InsightAI",
    page_icon="📄",
    layout="wide"
)

st.title("InsightAI")
st.subheader("Document Intelligence Assistant")

uploaded_file = st.file_uploader(
    "Upload a PDF document",
    type=["pdf"]
)

if uploaded_file is not None:

    reader = PdfReader(uploaded_file)

    text = ""

    for page in reader.pages:
        extracted = page.extract_text()

        if extracted:
            text += extracted + "\n"

    word_count = len(text.split())
    char_count = len(text)
    page_count = len(reader.pages)

    st.success("PDF uploaded successfully!")

    col1, col2, col3 = st.columns(3)

    col1.metric("Pages", page_count)
    col2.metric("Words", word_count)
    col3.metric("Characters", char_count)

    chunks = chunk_text(text)
    #embeddings = create_embeddings(chunks)
    #st.subheader("Embedding Statistics")
    #st.metric(
    #   "Embedding Vectors",
    #   len(embeddings)
#)
    st.subheader("Chunk Statistics")
    st.metric("Number of Chunks", len(chunks))

    with st.expander("View Chunks"):

        for i, chunk in enumerate(chunks):
            st.write(f"### Chunk {i+1}")
            st.write(chunk)

    st.subheader("Ask Questions About Your Document")

    query = st.text_input(
        "Enter your question"
    )

    if query:
        result = search_chunks(query, chunks)
        st.subheader("Most Relevant Section")
        st.info(result)

    st.subheader("Document Content")

    st.text_area(
        "Extracted Text",
        text,
        height=400
    )

    st.download_button(
        label="Download Extracted Text",
        data=text,
        file_name="document_text.txt",
        mime="text/plain"
    )