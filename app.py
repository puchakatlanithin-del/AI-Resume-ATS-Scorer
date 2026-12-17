import streamlit as st
import PyPDF2
import google.generativeai as genai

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
        reader = PyPDF2.PdfReader(pdf)
        resume_text = ""
        for page in reader.pages:
            resume_text += page.extract_text() or ""
        genai.configure(api_key=api_key.strip())
        model = genai.GenerativeModel("gemini-1.5-flash")
        prompt = f"Resume: {resume_text} Job: {jd} ATS Score 100 ki ivvu, Missing Skills cheppu"
        res = model.generate_content(prompt)
        st.write(res.text)
