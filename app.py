import streamlit as st
import pdfplumber
import re

st.title("📄 Resume Parser")

uploaded_file = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)

if uploaded_file is not None:

    text = ""

    with pdfplumber.open(uploaded_file) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""

    st.subheader("Extracted Information")

    email = re.findall(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )

    phone = re.findall(
        r"\+?\d[\d\s\-]{8,}\d",
        text
    )
    skills_list = [
    "Python",
    "Java",
    "C++",
    "SQL",
    "Machine Learning",
    "Data Analysis",
    "Excel",
    "Power BI",
    "HTML",
    "CSS",
    "JavaScript"
]

found_skills = []

for skill in skills_list:
    if skill.lower() in text.lower():
        found_skills.append(skill)

st.write("### Skills")
if found_skills:
    st.write(", ".join(found_skills))
else:
    st.write("No skills detected")

    st.write("### Email")
    st.write(email[0] if email else "Not Found")

    st.write("### Phone")
    st.write(phone[0] if phone else "Not Found")

    st.write("### Resume Text")
    st.text(text[:1500])