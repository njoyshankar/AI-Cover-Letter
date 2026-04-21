import streamlit as st
import os
from openai import OpenAI
from dotenv import load_dotenv
import PyPDF2

# Load API key
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Function to read PDF
def extract_text_from_pdf(file):
    pdf_reader = PyPDF2.PdfReader(file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text()
    return text

# UI
st.title("📄 AI Cover Letter Generator")

# 🎨 Button Styling
st.markdown("""
    <style>
    div.stButton > button {
        background-color: #4470F3;
        color: white;
        font-size: 16px;
        border-radius: 14px;
    }
    </style>
""", unsafe_allow_html=True)

st.write("Upload your resume and enter details below:")

# Upload file
uploaded_file = st.file_uploader("Upload your Resume (PDF)", type=["pdf"])

job_title = st.text_input("Job Title:")
company = st.text_input("Company Name:")

if st.button("Generate Cover Letter"):

    if uploaded_file and job_title and company:

        # Extract text from PDF
        resume_text = extract_text_from_pdf(uploaded_file)

        prompt = f"""
        You are an expert career coach.

        Write a professional and personalized cover letter.

        Resume:
        {resume_text}

        Job Title:
        {job_title}

        Company:
        {company}

        Keep it concise and impactful.
        """

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )

        cover_letter = response.choices[0].message.content

        st.subheader("📄 Generated Cover Letter:")
        st.write(cover_letter)

    else:
        st.warning("Please upload resume and fill all fields!")