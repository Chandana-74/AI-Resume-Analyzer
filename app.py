import streamlit as st
import PyPDF2

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Analyzer")
st.markdown("### Get instant feedback on your resume")

uploaded_file = st.file_uploader(
    "Upload your Resume (PDF)",
    type=["pdf"]
)

skills_list = [
    "python",
    "java",
    "c++",
    "sql",
    "aws",
    "flask",
    "html",
    "css",
    "javascript",
    "git",
    "docker",
    "machine learning",
    "data science",
    "power bi"
]

if uploaded_file is not None:

    pdf = PyPDF2.PdfReader(uploaded_file)

    resume_text = ""

    for page in pdf.pages:
        text = page.extract_text()
        if text:
            resume_text += text.lower()

    found_skills = []

    for skill in skills_list:
        if skill in resume_text:
            found_skills.append(skill)

    score = min(len(found_skills) * 10, 100)

    if score >= 70:
        rating = "🌟 Excellent Resume"
    elif score >= 40:
        rating = "👍 Good Resume"
    else:
        rating = "⚠️ Needs Improvement"

    st.success("✅ Resume analyzed successfully!")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Resume Score", f"{score}/100")

    with col2:
        st.metric("Skills Found", len(found_skills))

    st.progress(score)

    st.info(rating)

    st.subheader("✅ Skills Detected")

    programming = []
    cloud = []
    web = []
    ai = []

    for skill in found_skills:

        if skill in ["python", "java", "c++", "sql"]:
            programming.append(skill)

        elif skill in ["aws", "docker"]:
            cloud.append(skill)

        elif skill in ["html", "css", "javascript", "flask"]:
            web.append(skill)

        else:
            ai.append(skill)

    if programming:
        st.write("💻 Programming:", ", ".join(programming))

    if cloud:
        st.write("☁️ Cloud:", ", ".join(cloud))

    if web:
        st.write("🌐 Web:", ", ".join(web))

    if ai:
        st.write("🤖 AI/Data:", ", ".join(ai))

    missing_skills = [
        skill for skill in skills_list
        if skill not in found_skills
    ]

    st.subheader("📌 Recommended Skills")

    for skill in missing_skills[:5]:
        st.write("➡️", skill.title())

    st.subheader("📋 Resume Section Analysis")

    required_sections = [
        "education",
        "skills",
        "projects",
        "experience",
        "certification"
    ]

    missing_sections = []

    for section in required_sections:
        if section not in resume_text:
            missing_sections.append(section)

    if missing_sections:
        st.warning("Missing Sections:")

        for section in missing_sections:
            st.write("❌", section.title())

    else:
        st.success("All important sections found!")

    st.subheader("📄 Resume Preview")

    st.text_area(
        "Extracted Resume Text",
        resume_text[:2000],
        height=250
    )