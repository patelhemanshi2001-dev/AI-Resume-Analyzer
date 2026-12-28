import re
import streamlit as st

from pypdf import PdfReader

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ----------------------------------
# Page Configuration
# ----------------------------------

st.set_page_config(
    page_title="HireSync AI",
    page_icon="🚀",
    layout="centered"
)


# ----------------------------------
# Technical Skills List
# ----------------------------------

SKILLS = [
    "Python",
    "SQL",
    "Java",
    "JavaScript",
    "HTML",
    "CSS",
    "Django",
    "Flask",
    "Git",
    "GitHub",
    "REST API",
    "Pandas",
    "NumPy",
    "Machine Learning",
    "Data Analysis",
    "Power BI",
    "Tableau",
    "AWS",
    "Docker",
    "FastAPI",
    "Streamlit"
]


# ----------------------------------
# Function to Extract Skills
# ----------------------------------

def extract_skills(text):

    found_skills = []

    for skill in SKILLS:

        pattern = r"\b" + re.escape(skill) + r"\b"

        if re.search(pattern, text, re.IGNORECASE):
            found_skills.append(skill)

    return found_skills


# ----------------------------------
# Application Title
# ----------------------------------

st.title("🚀 HireSync AI")

st.markdown(
    "### Connecting Your Skills to Opportunities."
)

st.write(
    "Upload your resume, compare it with job descriptions, "
    "and discover matching and missing skills."
)


# ----------------------------------
# STEP 1: Upload Resume
# ----------------------------------

st.subheader("📄 Upload Your Resume")

uploaded_file = st.file_uploader(
    "Upload Your Resume (PDF)",
    type=["pdf"]
)

resume_text = ""


# ----------------------------------
# STEP 2: Extract Resume Text
# ----------------------------------

if uploaded_file is not None:

    try:

        pdf_reader = PdfReader(uploaded_file)

        for page in pdf_reader.pages:
            resume_text += page.extract_text() or ""

        if resume_text.strip():

            st.success("Resume uploaded successfully!")

            st.subheader("📋 Extracted Resume Text")

            st.text_area(
                "Your Resume Content",
                value=resume_text,
                height=250
            )

        else:

            st.warning(
                "No readable text found in this PDF."
            )

    except Exception as error:

        st.error(f"Error reading PDF: {error}")


# ----------------------------------
# STEP 3: Job Description Input
# ----------------------------------

st.subheader("💼 Job Description")

job_description = st.text_area(
    "Paste the job description here",
    height=200,
    placeholder="Paste a Python Developer job description..."
)


# ----------------------------------
# STEP 4: Analyze Resume
# ----------------------------------

if st.button("🔍 Analyze Resume"):

    if uploaded_file is None:

        st.warning("Please upload your resume first.")

    elif not resume_text.strip():

        st.warning(
            "Unable to read your resume. Please upload a valid PDF."
        )

    elif not job_description.strip():

        st.warning("Please enter a job description.")

    else:

        st.success("Resume analysis completed!")

        # Convert text into numerical features
        vectorizer = TfidfVectorizer(
            stop_words="english"
        )

        vectors = vectorizer.fit_transform(
            [resume_text, job_description]
        )

        # Calculate similarity
        similarity = cosine_similarity(
            vectors[0:1],
            vectors[1:2]
        )[0][0]

        # Convert similarity to percentage
        match_score = round(
            float(similarity) * 100,
            2
        )

        # ----------------------------------
        # STEP 5: Display Matching Score
        # ----------------------------------

        st.subheader("📊 Resume Analysis Results")

        st.metric(
            label="Resume Similarity Score",
            value=f"{match_score}%"
        )

        st.progress(float(similarity))

        # Display interpretation
        if match_score >= 75:

            st.success(
                "High text similarity with the job description."
            )

        elif match_score >= 50:

            st.info(
                "Moderate text similarity. Review the job requirements."
            )

        else:

            st.warning(
                "Low text similarity. Review relevant skills and experience."
            )

        # ----------------------------------
        # STEP 6: Skills Analysis
        # ----------------------------------

        st.subheader("🧠 Skills Analysis")

        resume_skills = set(
            extract_skills(resume_text)
        )

        job_skills = set(
            extract_skills(job_description)
        )

        # Matching Skills
        matching_skills = sorted(
            resume_skills.intersection(job_skills)
        )

        # Missing Skills
        missing_skills = sorted(
            job_skills.difference(resume_skills)
        )

        # ----------------------------------
        # Display Matching Skills
        # ----------------------------------

        st.write("### ✅ Matching Skills")

        if matching_skills:

            for skill in matching_skills:
                st.success(skill)

        else:

            st.info("No matching skills detected.")

        # ----------------------------------
        # Display Missing Skills
        # ----------------------------------

        st.write("### ❌ Skills Not Found in Resume")

        if missing_skills:

            for skill in missing_skills:
                st.warning(skill)

        else:

            st.success(
                "All detected job skills were found in your resume."
            )

        # ----------------------------------
        # Resume Improvement Suggestions
        # ----------------------------------

        st.write("### 💡 Resume Improvement Suggestions")

        if missing_skills:

            st.info(
                "Review these job requirements: "
                + ", ".join(missing_skills)
            )

            st.write(
                "If you have experience with these skills, "
                "consider adding relevant examples to your resume."
            )

        else:

            st.success(
                "Your resume mentions all the technical skills "
                "detected in the job description!"
            )


# ----------------------------------
# Footer
# ----------------------------------

st.divider()

st.caption(
    "HireSync AI | Built with Python, Streamlit & Scikit-learn"
)