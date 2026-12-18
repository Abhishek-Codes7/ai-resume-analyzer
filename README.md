# 📄 AI Resume Analyzer & Job Match Scorer

A web app that compares a resume with a job description and gives a match score,
matched/missing skills, section checks, and improvement tips.

## Features
- Upload resume as PDF or TXT
- Skill extraction across 6 categories (programming, ML/AI, libraries, data, tools, soft skills)
- Match score = 60% skill overlap + 40% TF-IDF cosine similarity
- Detects missing resume sections and contact info
- Personalised improvement tips and skill charts

## Tech Stack
Python, scikit-learn (TF-IDF, cosine similarity), pypdf, pandas, Streamlit

## How to Run
```bash
git clone https://github.com/YOUR-USERNAME/ai-resume-analyzer.git
cd ai-resume-analyzer
pip install -r requirements.txt
streamlit run app.py
```
Try it with the files in `sample_data/`.

## How It Works
1. Extract text from the resume (pypdf)
2. Find skills using a keyword database (`skills.py`)
3. Compute TF-IDF vectors and cosine similarity between resume and job description
4. Combine both into a final score and generate tips

## Screenshots
_Add screenshots here_

## Future Improvements
- Use sentence embeddings (BERT) for semantic matching
- Export a PDF report
- Deploy on Streamlit Cloud

## Author
Your Name | LinkedIn
