# Resume-IQ

import streamlit as st
import fitz  # PyMuPDF
from sentence_transformers import SentenceTransformer, util

st.set_page_config(page_title="ResumeIQ", page_icon="📄")
st.title("ResumeIQ")
st.write("See how closely your resume matches a job.")

@st.cache_resource
def load_model():
    return SentenceTransformer("all-MiniLM-L6-v2")

def embed(text):
    words = text.split()
    chunks = [" ".join(words[i:i+150]) for i in range(0, len(words), 150)]
    return load_model().encode(chunks).mean(axis=0)

file = st.file_uploader("Upload resume (PDF)", type="pdf")
job = st.text_area("Paste the job description")

if st.button("Check match"):
    if not file or not job.strip():
        st.warning("Add both a resume and a job description.")
    else:
        doc = fitz.open(stream=file.getvalue(), filetype="pdf")
        resume = "".join(page.get_text() for page in doc)
        if not resume.strip():
            st.warning("No text found in this PDF.")
        else:
            score = util.cos_sim(embed(resume), embed(job)).item()
            score = max(0, min(100, score * 100))
            st.metric("Similarity score", f"{score:.0f}%")
