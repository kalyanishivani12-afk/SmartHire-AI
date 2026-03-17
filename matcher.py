from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load model once
model = SentenceTransformer("all-MiniLM-L6-v2")

# -----------------------------
# Skill Database
# -----------------------------
SKILLS_DB = [
    "python","java","c++","sql","machine learning","deep learning",
    "data analysis","pandas","numpy","tensorflow","pytorch",
    "docker","aws","azure","react","node","flask","django",
    "html","css","javascript","power bi","tableau"
]


# -----------------------------
# Extract skills from text
# -----------------------------
def extract_skills(text):

    text = text.lower()
    found_skills = []

    for skill in SKILLS_DB:
        if skill in text:
            found_skills.append(skill)

    return found_skills


# -----------------------------
# Interview Question Generator
# -----------------------------
def generate_questions(skills):

    questions = []

    if "python" in skills:
        questions.append("Explain Python decorators.")

    if "machine learning" in skills:
        questions.append("What is the difference between supervised and unsupervised learning?")

    if "sql" in skills:
        questions.append("Explain the difference between JOIN and UNION.")

    if "docker" in skills:
        questions.append("What problem does Docker solve in deployment?")

    if "aws" in skills:
        questions.append("Which AWS services have you used in your projects?")

    if "react" in skills:
        questions.append("What is the difference between state and props in React?")

    return questions


# -----------------------------
# Resume Matching Function
# -----------------------------
def match_resumes(job_description, resumes):

    texts = [job_description] + resumes

    embeddings = model.encode(texts)

    job_embedding = embeddings[0]
    resume_embeddings = embeddings[1:]

    scores = cosine_similarity([job_embedding], resume_embeddings)[0]

    # Extract job skills
    jd_skills = extract_skills(job_description)

    results = []

    for i, resume in enumerate(resumes):

        resume_skills = extract_skills(resume)

        matched_skills = list(set(jd_skills) & set(resume_skills))
        missing_skills = list(set(jd_skills) - set(resume_skills))

        questions = generate_questions(resume_skills)

        results.append({
            "score": float(scores[i]),
            "matched_skills": matched_skills,
            "missing_skills": missing_skills,
            "questions": questions
        })

    return results