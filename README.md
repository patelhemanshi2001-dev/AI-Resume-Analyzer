# AI Resume Analyzer

A Python-based web application that compares resumes with job descriptions using Natural Language Processing techniques.

## Features

- Upload PDF resumes
- Extract text from PDF documents
- Compare resumes with job descriptions
- Calculate text similarity scores
- Identify matching technical skills
- Identify skills not found in the resume
- Provide resume improvement suggestions

## Technologies Used

- Python
- Streamlit
- pypdf
- Scikit-learn
- TF-IDF
- Cosine Similarity

## How It Works

1. Upload a PDF resume.
2. Paste a job description.
3. Click Analyze Resume.
4. View the resume similarity score.
5. Review matching and missing skills.
6. Read suggestions for improving your resume.

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/AI-Resume-Analyzer.git
```

Navigate into the project:

```bash
cd AI-Resume-Analyzer
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the application:

```bash
python -m streamlit run app.py
```

## Limitations

The application uses TF-IDF and cosine similarity to compare text.

The similarity score is not an official ATS score.

Skills are detected through keyword matching and may not recognize every variation of a technical skill.

## Future Improvements

- Support DOCX resumes
- Improve skill recognition
- Add resume analysis charts
- Generate downloadable reports
- Improve the user interface

## Author

Your Name

Python Developer | Software Development Enthusiast