import re
import base64
from pathlib import Path

import streamlit as st
from pypdf import PdfReader

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="HireSync AI",
    page_icon="🚀",
    layout="wide"
)


# ==========================================
# FULL-SCREEN BACKGROUND IMAGE
# ==========================================

def set_background():

    image_path = (
        Path(__file__).resolve().parent
        / "images"
        / "background.png"
    )

    if image_path.is_file():

        encoded_image = base64.b64encode(
            image_path.read_bytes()
        ).decode()

        st.markdown(
            f"""
            <style>

            .stApp {{
                background-image:
                    linear-gradient(
                        rgba(5, 8, 30, 0.68),
                        rgba(5, 8, 30, 0.68)
                    ),
                    url("data:image/png;base64,{encoded_image}");

                background-size: cover;
                background-position: center;
                background-repeat: no-repeat;
                background-attachment: fixed;
            }}

            .block-container {{
                max-width: 1100px;
                padding-top: 2rem;
                padding-bottom: 3rem;
            }}

            .stApp h1,
            .stApp h2,
            .stApp h3,
            .stApp p,
            .stApp label {{
                color: white;
            }}

            div[data-testid="stFileUploader"],
            div[data-testid="stTextArea"] {{
                background-color: rgba(15, 20, 50, 0.35);
                border-radius: 12px;
                padding: 10px;
            }}

            div.stButton > button {{
                background: linear-gradient(
                    90deg,
                    #6C3BFF,
                    #3B82F6
                );

                color: white;
                border: none;
                border-radius: 10px;
                padding: 0.6rem 1.5rem;
                font-weight: bold;
            }}

            div.stButton > button:hover {{
                background: #7C5CFF;
                color: white;
            }}

            </style>
            """,
            unsafe_allow_html=True
        )

    else:

        st.warning(
            "Background image not found. "
            "Check images/background.png."
        )


set_background()


# ==========================================
# TECHNICAL SKILLS
# ==========================================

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


# ==========================================
# SKILL EXTRACTION FUNCTION
# ==========================================

def extract_skills(text):

    found_skills = []

    for skill in SKILLS:

        pattern = r"\b" + re.escape(skill) + r"\b"

        if re.search(pattern, text, re.IGNORECASE):

            found_skills.append(skill)

    return found_skills


# ==========================================
# APPLICATION HEADER
# ==========================================

st.title("🚀 HireSync AI")

st.markdown(
    "### Connecting Your Skills to Opportunities."
)

st.write(
    "Upload your resume, compare it with job descriptions, "
    "and discover matching and missing technical skills."
)

st.divider()


# ==========================================
# RESUME UPLOAD
# ==========================================

st.subheader("📄 Upload Your Resume")

uploaded_file = st.file_uploader(
    "Upload Your Resume (PDF)",
    type=["pdf"]
)

resume_text = ""


# ==========================================
# EXTRACT PDF TEXT
# ==========================================

if uploaded_file is not None:

    try:

        reader = PdfReader(uploaded_file)

        for page in reader.pages:

            resume_text += page.extract_text() or ""

        if resume_text.strip():

            st.success("Resume uploaded successfully!")

            with st.expander("📋 View Extracted Resume Text"):

                st.text_area(
                    "Resume Content",
                    value=resume_text,
                    height=250
                )

        else:

            st.warning(
                "No readable text found in this PDF."
            )

    except Exception as error:

        st.error(
            f"Unable to read the PDF: {error}"
        )


# ==========================================
# JOB DESCRIPTION
# ==========================================

st.subheader("💼 Job Description")

job_description = st.text_area(
    "Paste the job description here",
    height=200,
    placeholder="Paste a Python Developer job description..."
)


# ==========================================
# ANALYZE RESUME
# ==========================================

if st.button("🔍 Analyze Resume"):

    if uploaded_file is None:

        st.warning(
            "Please upload your resume first."
        )

    elif not resume_text.strip():

        st.warning(
            "Please upload a readable PDF resume."
        )

    elif not job_description.strip():

        st.warning(
            "Please enter a job description."
        )

    else:

        try:

            # Convert text into numerical features

            vectorizer = TfidfVectorizer(
                stop_words="english"
            )

            vectors = vectorizer.fit_transform(
                [resume_text, job_description]
            )

            # Calculate cosine similarity

            similarity = cosine_similarity(
                vectors[0:1],
                vectors[1:2]
            )[0][0]

            match_score = round(
                float(similarity) * 100,
                2
            )

            st.success(
                "Resume analysis completed successfully!"
            )

            # ==================================
            # RESUME MATCHING SCORE
            # ==================================

            st.subheader(
                "📊 Resume Analysis Results"
            )

            st.metric(
                label="Resume Similarity Score",
                value=f"{match_score}%"
            )

            st.progress(float(similarity))

            st.caption(
                "This percentage measures text similarity, "
                "not an official ATS score."
            )

            if match_score >= 75:

                st.success(
                    "High text similarity with the job description."
                )

            elif match_score >= 50:

                st.info(
                    "Moderate text similarity. "
                    "Review the job requirements."
                )

            else:

                st.warning(
                    "Low text similarity. "
                    "Review relevant skills and experience."
                )

            # ==================================
            # SKILLS ANALYSIS
            # ==================================

            st.subheader("🧠 Skills Analysis")

            resume_skills = set(
                extract_skills(resume_text)
            )

            job_skills = set(
                extract_skills(job_description)
            )

            matching_skills = sorted(
                resume_skills.intersection(job_skills)
            )

            missing_skills = sorted(
                job_skills.difference(resume_skills)
            )

            col1, col2 = st.columns(2)

            # Matching Skills

            with col1:

                st.markdown("### ✅ Matching Skills")

                if matching_skills:

                    for skill in matching_skills:

                        st.success(skill)

                else:

                    st.info(
                        "No matching skills detected."
                    )

            # Missing Skills

            with col2:

                st.markdown(
                    "### ❌ Skills Not Found"
                )

                if missing_skills:

                    for skill in missing_skills:

                        st.warning(skill)

                else:

                    st.success(
                        "All detected job skills were found."
                    )

            # ==================================
            # IMPROVEMENT SUGGESTIONS
            # ==================================

            st.subheader(
                "💡 Resume Improvement Suggestions"
            )

            if missing_skills:

                st.info(
                    "Review these job requirements: "
                    + ", ".join(missing_skills)
                )

                st.write(
                    "If you have experience with these skills, "
                    "consider adding relevant examples "
                    "to your resume."
                )

            else:

                st.success(
                    "Your resume mentions all the technical "
                    "skills detected in the job description!"
                )

        except ValueError:

            st.error(
                "Unable to calculate similarity. "
                "Please provide more readable resume "
                "and job description text."
            )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "🚀 HireSync AI | Built with Python, "
    "Streamlit & Scikit-learn"
)

st.caption(
    "Connecting Your Skills to Opportunities."
)