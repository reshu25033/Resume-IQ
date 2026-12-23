# Resume-IQ
import streamlit as st
import fitz  # PyMuPDF

st.set_page_config(page_title="ResumeIQ", page_icon="📄")
st.title("ResumeIQ")
st.write("Upload your resume to extract its text.")

file = st.file_uploader("Upload resume (PDF)", type="pdf")

if file:
    doc = fitz.open(stream=file.read(), filetype="pdf")
    text = "".join(page.get_text() for page in doc)
    if text.strip():
        st.success("Resume read successfully!")
        st.text_area("Extracted text", text, height=300)
    else:
        st.warning("No text found. This PDF may be a scanned image.")
