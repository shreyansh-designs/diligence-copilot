import os

import streamlit as st

from copilot.rag import TASKS, Index, invalid_citations, load, write_report

st.set_page_config(page_title="AI Due Diligence Copilot", page_icon="📊", layout="wide")
st.title("📊 AI Due Diligence Copilot")

files = st.file_uploader("Upload filings, statements or reports",
                         type=["pdf", "txt", "md", "csv"], accept_multiple_files=True)
if not files:
    st.info("Upload a document to begin. Try sample_data/demo_company.txt")
    st.stop()

key = tuple(f.file_id for f in files)
if st.session_state.get("key") != key:
    with st.spinner("Indexing (the first run downloads two small models)..."):
        try:
            st.session_state.index = Index([c for f in files for c in load(f.name, f.getvalue())])
        except ValueError as error:
            st.error(str(error))
            st.stop()
    st.session_state.key = key

task = st.selectbox("Analysis", [*TASKS, "Ask a question"])
question = st.text_input("Your question") if task == "Ask a question" else ""

if st.button("Analyze", type="primary"):
    query = question or TASKS.get(task, "")
    if not query:
        st.warning("Type a question first.")
        st.stop()
    chunks = st.session_state.index.search(query)
    if os.getenv("ANTHROPIC_API_KEY"):
        with st.spinner("Writing report..."):
            report = write_report(question or task, chunks)
        st.markdown(report.replace("$", "\\$"))
        if bad := invalid_citations(report, len(chunks)):
            st.warning(f"The report cites sources that do not exist: {bad}")
    else:
        st.info("No ANTHROPIC_API_KEY set, so only the retrieved evidence is shown.")
    st.subheader("Sources")
    for number, chunk in enumerate(chunks, 1):
        with st.expander(f"[{number}] {chunk.source}, page {chunk.page}"):
            st.text(chunk.text)
