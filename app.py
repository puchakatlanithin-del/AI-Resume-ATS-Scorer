import streamlit as st
import google.generativeai as genai
import PyPDF2

st.set_page_config(page_title="AI Resume ATS Scorer - Nithin", page_icon="📄")
st.title("📄 AI Resume ATS Scorer")
st.markdown("**Built by Nithin Puchakatla | B.Tech AI & ML | Tirupati**")
st.write("Resume PDF upload chesi, Job Description tho compare chesi ATS Score chudu.")

api_key = st.text_input("Gemini API Key ivvu:", type="password")
jd = st.text_area("Job Description paste chey:")

uploaded_file = st.file_uploader("Nee Resume PDF upload chey:", type=["pdf"])
resume_text = ""
if uploaded_file:
    reader = PyPDF2.PdfReader(uploaded_file)
    for page in reader.pages:
        resume_text += page.extract_text() or ""
    st.success("PDF Read ayyindi!")

if st.button("Check ATS Score 🚀"):
    if not api_key or not jd or not resume_text:
        st.warning("API Key, JD, PDF moodu kavali ra!")
    else:
        with st.spinner("AI Analyzing chestundi..."):
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel("gemini-1.5-flash")
            prompt = f"""You are ATS Expert. Compare this Resume with Job Description.
            Resume: {resume_text}
            Job Description: {jd}
            First line lo matrame 'SCORE: 85' lanti number ivvu. Tarvata: 1. Missing Skills, 2. 5 Improvements, 3. Final Verdict in simple points."""
            result = model.generate_content(prompt)
            text = result.text
            st.success("Result Ready!")
            import re
            m = re.search(r"SCORE:\s*(\d+)", text)
            if m:
                score = int(m.group(1))
                st.progress(score/100)
                st.metric("ATS Score", f"{score}/100")
            st.write(text)
