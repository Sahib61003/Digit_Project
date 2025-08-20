import google.generativeai as genai

# Setup Gemini
def setup_gemini():
    import streamlit as st
    genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
    return genai.GenerativeModel("gemini-1.5-flash")


# Resume Analyzer (Single Resume vs JD)
def analyze_resume(model, resume_text, job_description):
    prompt = f"""
You are a resume analyst. Given the resume and job description below, provide:
1. Overall match score (0–100)
2. Top matched skills (list)
3. Missing skills (list)
4. Experience alignment summary
5. Suggestions to tailor the resume

Resume:
{w}

Job Description:
{job_description}
"""
    response = model.generate_content(prompt)
    return response.text


# Resume Comparator (Two Resumes vs JD)
def compare_resumes(model, resume1_text, resume2_text, job_description):
    prompt = f"""
You are a resume comparison assistant. Given two resumes and a job description, perform the following analysis:

1. Provide **individual match scores** for Resume 1 and Resume 2 (0–100).
2. Highlight **top matched skills** of each candidate.
3. List **missing/weak skills** for each.
4. Compare **experience relevance** to the job description.
5. Conclude **which resume is a better fit** and explain why.

Job Description:
{job_description}

Resume 1:
{resume1_text}

Resume 2:
{resume2_text}
"""
    response = model.generate_content(prompt)
    return response.text
