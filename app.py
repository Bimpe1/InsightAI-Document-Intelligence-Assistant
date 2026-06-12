import streamlit as st
from pypdf import PdfReader

from utils.chunker import chunk_text
from utils.search import search_chunks
from utils.summarizer import generate_summary
from utils.answer_generator import generate_answer

st.set_page_config(
    page_title="InsightAI",
    page_icon="📄",
    layout="wide"
)

st.title("📄 InsightAI")
st.subheader("Multi-Document Intelligence Assistant")

uploaded_files = st.file_uploader(
    "Upload PDF documents",
    type=["pdf"],
    accept_multiple_files=True
)

if uploaded_files:

    all_chunks = []
    combined_text = ""
    document_store = []

    total_pages = 0
    total_words = 0
    total_characters = 0

    for uploaded_file in uploaded_files:

        reader = PdfReader(uploaded_file)

        text = ""

        for page in reader.pages:

            extracted = page.extract_text()

            if extracted:
                text += extracted + "\n"

        document_store.append({
            "name": uploaded_file.name,
            "text": text
        })

        combined_text += text + "\n"

        total_pages += len(reader.pages)
        total_words += len(text.split())
        total_characters += len(text)

        document_chunks = chunk_text(text)

        for chunk in document_chunks:

            all_chunks.append({
                "source": uploaded_file.name,
                "content": chunk
            })

    st.success(f"{len(uploaded_files)} document(s) uploaded successfully!")

    col1, col2, col3 = st.columns(3)

    col1.metric("Pages", total_pages)
    col2.metric("Words", total_words)
    col3.metric("Characters", total_characters)

    st.subheader("Chunk Statistics")
    st.metric("Total Chunks", len(all_chunks))

    # PER-DOCUMENT SUMMARIES

    st.subheader("Document Summaries")

    for document in document_store:

        with st.expander(
            f"Summary: {document['name']}"
        ):

            summary = generate_summary(
                document["text"]
            )

            st.write(summary)
        
    # QUESTION ANSWERING

    st.subheader("Ask Questions About Your Documents")

    document_names = [
        document["name"]
        for document in document_store
    ]

    selected_document = st.selectbox(
        "Search Scope",
        ["All Documents"] + document_names
    )
    
    query = st.text_input(
        "Enter your question"
    )

    if query:
        if selected_document == "All Documents":
            search_space = all_chunks

        else:

            search_space = [
                chunk
                for chunk in all_chunks
                if chunk["source"] == selected_document
            ]

        results = search_chunks(
            query,
            search_space
        )
        answer = generate_answer(
            query,
            results
        )
        st.subheader("Answer")
        st.success(answer)
        st.subheader("Sources")

        sources = set()

        for result in results:
            sources.add(result["source"])

        for source in sources:
            st.write(f"📄 {source}")

        st.subheader("Most Relevant Results")

        for i, result in enumerate(results):

            st.markdown(
                f"### Result {i+1}"
            )

            st.write(
                f"**Source:** {result['source']}"
            )

            st.info(
                result["content"]
            )

    # VIEW CHUNKS

    with st.expander(
        "View All Chunks"
    ):

        for i, chunk_record in enumerate(all_chunks):

            st.markdown(
                f"### Chunk {i+1}"
            )

            st.write(
                f"**Source:** {chunk_record['source']}"
            )

            st.write(
                chunk_record["content"]
            )

    # RAW TEXT

    st.subheader(
        "Combined Document Content"
    )

    st.text_area(
        "Extracted Text",
        combined_text,
        height=400
    )

    st.download_button(
        label="Download Extracted Text",
        data=combined_text,
        file_name="combined_document_text.txt",
        mime="text/plain"
    )