"""Skill database grouped by category. Add more skills to improve matching."""

SKILLS = {
    "Programming": [
        "python", "java", "c++", "c", "javascript", "sql", "r", "typescript", "bash",
    ],
    "ML / AI": [
        "machine learning", "deep learning", "nlp", "natural language processing",
        "computer vision", "neural networks", "cnn", "rnn", "lstm", "transformers",
        "bert", "llm", "generative ai", "reinforcement learning", "regression",
        "classification", "clustering", "feature engineering", "rag", "langchain",
    ],
    "Libraries / Frameworks": [
        "numpy", "pandas", "scikit-learn", "tensorflow", "keras", "pytorch", "opencv",
        "nltk", "spacy", "hugging face", "matplotlib", "seaborn", "plotly",
        "streamlit", "flask", "fastapi", "django",
    ],
    "Data / Databases": [
        "data analysis", "data visualization", "statistics", "mysql", "postgresql",
        "mongodb", "power bi", "tableau", "excel", "big data", "spark",
    ],
    "Tools / Cloud": [
        "git", "github", "docker", "linux", "aws", "azure", "gcp", "jupyter",
        "vs code", "ci/cd", "mlops", "kubernetes",
    ],
    "Soft Skills": [
        "communication", "teamwork", "leadership", "problem solving",
        "critical thinking", "time management",
    ],
}

SECTION_KEYWORDS = {
    "Education": ["education", "academic", "qualification"],
    "Skills": ["skills", "technical skills", "technologies"],
    "Projects": ["projects", "project work"],
    "Experience": ["experience", "internship", "work history"],
    "Certifications": ["certification", "certifications", "courses"],
}
