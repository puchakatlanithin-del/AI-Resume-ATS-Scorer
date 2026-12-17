import streamlit as st
import fitz
from google import genai

st.title("ATS Resume Scorer")

api_key = st.text_input("Gemini API Key", type="password")
jd = st.text_area("Job Description")
pdf = st.file_uploader("Resume PDF", type="pdf")

if st.button("Check ATS Score"):
    if not api_key:
        st.error("API Key pettu ra")
    elif not jd:
        st.error("JD pettu ra")
    elif not pdf:
        st.error("PDF pettu ra")
    else:
        doc = fitz.open(stream=pdf.read(), filetype="pdf")
        resume_text = ""
        for p in doc:
            resume_text += p.get_text()
        client = genai.Client(api_key=api_key.strip())
        prompt = f"Resume: {resume_text} Job: {jd} ATS Score 100 ki ivvu, Missing Skills cheppu"
        res = client.models.generate_content(model="gemini-2.0-flash", contents=prompt)
        st.write(res.text)
