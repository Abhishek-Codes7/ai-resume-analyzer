import re
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from skills import SKILLS, SECTION_KEYWORDS


def extract_text(uploaded_file) -> str:
    """Read text from an uploaded PDF or TXT file."""
    if uploaded_file.name.lower().endswith(".pdf"):
        reader = PdfReader(uploaded_file)
        return "\n".join((page.extract_text() or "") for page in reader.pages)
    return uploaded_file.read().decode("utf-8", errors="ignore")


def clean_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9+#/.\s-]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def find_skills(text: str) -> dict:
    """Return {category: [skills found]} for the given text."""
    text = clean_text(text)
    found = {}
    for category, skills in SKILLS.items():
        hits = []
        for skill in skills:
            pattern = r"(?<![\w+#])" + re.escape(skill) + r"(?![\w+#])"
            if re.search(pattern, text):
                hits.append(skill)
        if hits:
            found[category] = hits
    return found


def flatten(skill_dict: dict) -> set:
    return {s for skills in skill_dict.values() for s in skills}


def tfidf_similarity(resume: str, job_desc: str) -> float:
    vec = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    matrix = vec.fit_transform([clean_text(resume), clean_text(job_desc)])
    return float(cosine_similarity(matrix[0], matrix[1])[0][0])


def check_sections(resume: str) -> dict:
    text = resume.lower()
    return {
        name: any(k in text for k in keys)
        for name, keys in SECTION_KEYWORDS.items()
    }


def analyze(resume: str, job_desc: str) -> dict:
    resume_skills = flatten(find_skills(resume))
    jd_skills = flatten(find_skills(job_desc))

    matched = sorted(resume_skills & jd_skills)
    missing = sorted(jd_skills - resume_skills)
    extra = sorted(resume_skills - jd_skills)

    skill_score = len(matched) / len(jd_skills) if jd_skills else 0.0
    text_score = min(tfidf_similarity(resume, job_desc) * 2, 1.0)  # scale up
    final = 0.6 * skill_score + 0.4 * text_score

    return {
        "score": round(final * 100),
        "skill_score": round(skill_score * 100),
        "text_score": round(text_score * 100),
        "matched": matched,
        "missing": missing,
        "extra": extra,
        "resume_skills_by_category": find_skills(resume),
        "sections": check_sections(resume),
        "word_count": len(resume.split()),
        "has_email": bool(re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", resume)),
    }


def get_tips(result: dict) -> list:
    tips = []
    if result["missing"]:
        top = ", ".join(result["missing"][:5])
        tips.append(f"Add these job-required skills if you genuinely have them: {top}.")
    for section, present in result["sections"].items():
        if not present:
            tips.append(f"Add a clear '{section}' section.")
    if result["word_count"] < 150:
        tips.append("Your resume looks very short. Add project details and achievements.")
    elif result["word_count"] > 900:
        tips.append("Your resume is long. Keep it to 1 page as a student.")
    if not result["has_email"]:
        tips.append("No email address detected. Add contact details at the top.")
    if result["score"] < 50:
        tips.append("Tailor your resume: reuse keywords from the job description.")
    if not tips:
        tips.append("Great match! Quantify achievements (e.g. 'improved accuracy by 12%').")
    return tips
