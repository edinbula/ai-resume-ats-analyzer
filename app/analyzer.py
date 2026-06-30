import re
from collections import Counter


STOPWORDS = {
    "and", "or", "the", "a", "an", "to", "of", "in", "for", "with", "on",
    "as", "by", "is", "are", "be", "this", "that", "you", "we", "our",
    "will", "can", "from", "at", "it", "your", "their", "using"
}

SECTION_KEYWORDS = {
    "education": ["education", "degree", "master", "bachelor", "university"],
    "experience": ["experience", "employment", "work history", "professional experience"],
    "skills": ["skills", "technical skills", "technologies"],
    "projects": ["projects", "portfolio", "github"],
    "contact": ["email", "phone", "linkedin", "github"]
}

KNOWN_TECH_TERMS = [
    "python", "java", "javascript", "typescript", "c++", "c#", "sql",
    "machine learning", "deep learning", "pytorch", "tensorflow", "scikit-learn",
    "nlp", "llm", "rag", "langchain", "langgraph", "ollama",
    "docker", "kubernetes", "aws", "azure", "gcp",
    "mongodb", "postgresql", "mysql", "redis",
    "fastapi", "flask", "django", "streamlit", "react", "node.js",
    "recommendation system", "collaborative filtering", "computer vision",
    "opencv", "data pipeline", "etl", "mlops", "git", "api", "rest api",
    "ci/cd", "linux", "spark", "databricks"
]


def normalize(text):
    return re.sub(r"[^a-zA-Z0-9+#./ -]", " ", text.lower())


def extract_known_terms(text):
    text = normalize(text)
    return sorted({term for term in KNOWN_TECH_TERMS if term in text})


def extract_candidate_phrases(text):
    text = normalize(text)
    words = [w for w in text.split() if len(w) > 2 and w not in STOPWORDS]

    phrases = []

    for i in range(len(words)):
        phrases.append(words[i])
        if i + 1 < len(words):
            phrases.append(words[i] + " " + words[i + 1])
        if i + 2 < len(words):
            phrases.append(words[i] + " " + words[i + 1] + " " + words[i + 2])

    counts = Counter(phrases)

    candidates = [
        phrase for phrase, count in counts.items()
        if count >= 1 and len(phrase) > 3
    ]

    return candidates


def extract_job_requirements(job_description):
    known_terms = extract_known_terms(job_description)
    candidate_phrases = extract_candidate_phrases(job_description)

    requirement_words = [
        "required", "requirements", "qualifications", "experience",
        "skills", "knowledge", "proficiency", "familiarity",
        "responsibilities", "preferred"
    ]

    job_lower = normalize(job_description)

    dynamic_terms = []

    for phrase in candidate_phrases:
        if phrase in known_terms:
            continue

        if any(req_word in job_lower for req_word in requirement_words):
            if len(phrase.split()) <= 3:
                dynamic_terms.append(phrase)

    all_terms = list(dict.fromkeys(known_terms + dynamic_terms))

    filtered = []
    for term in all_terms:
        if len(term) < 3:
            continue
        if term in STOPWORDS:
            continue
        if len(term.split()) == 1 and term not in KNOWN_TECH_TERMS:
            continue
        filtered.append(term)

    return filtered[:40]


def match_terms(resume_text, requirements):
    resume = normalize(resume_text)

    matched = []
    missing = []

    for term in requirements:
        if term in resume:
            matched.append(term)
        else:
            missing.append(term)

    return matched, missing


def check_resume_sections(resume_text):
    resume = normalize(resume_text)
    results = {}

    for section, keywords in SECTION_KEYWORDS.items():
        results[section] = any(keyword in resume for keyword in keywords)

    return results


def calculate_score(matched, missing, section_results, resume_text):
    total = len(matched) + len(missing)

    if total == 0:
        keyword_score = 50
    else:
        keyword_score = (len(matched) / total) * 70

    section_score = 0
    for exists in section_results.values():
        if exists:
            section_score += 6

    length_score = 0
    if len(resume_text) >= 1500:
        length_score = 10

    final_score = int(keyword_score + section_score + length_score)

    return min(final_score, 100)


def get_match_level(score):
    if score >= 85:
        return "Excellent Match"
    if score >= 70:
        return "Strong Match"
    if score >= 50:
        return "Medium Match"
    return "Weak Match"


def generate_ats_issues(missing, section_results, resume_text):
    issues = []

    if missing:
        issues.append("Several important job-description keywords are missing from the resume.")

    for section, exists in section_results.items():
        if not exists:
            issues.append(f"The resume may be missing a clear {section} section.")

    if len(resume_text) < 1500:
        issues.append("The resume text appears short, which may reduce ATS ranking quality.")

    if not re.search(r"\d+%|\d+\+|\d+ years|\d+ projects", resume_text.lower()):
        issues.append("The resume could benefit from more measurable achievements.")

    return issues


def generate_suggestions(missing, section_results):
    suggestions = []

    for skill in missing[:10]:
        suggestions.append(f"Add or strengthen evidence for: {skill}")

    for section, exists in section_results.items():
        if not exists:
            suggestions.append(f"Add a clear {section} section.")

    suggestions.append("Use achievement-based bullet points with numbers, metrics, and project impact.")
    suggestions.append("Mirror important wording from the job description where it truthfully matches your experience.")

    return suggestions[:12]


def generate_interview_questions(matched, missing):
    questions = []

    for skill in matched[:5]:
        questions.append(f"Can you explain your practical experience with {skill}?")

    for skill in missing[:3]:
        questions.append(f"The role mentions {skill}. How would you approach learning or applying it?")

    questions.append("Can you describe one project where you solved a real business or technical problem?")
    questions.append("How do you validate the quality and reliability of your work?")

    return questions[:8]


def analyze_resume(resume_text, job_description):
    print("Starting professional ATS analysis...")

    requirements = extract_job_requirements(job_description)
    matched, missing = match_terms(resume_text, requirements)
    section_results = check_resume_sections(resume_text)

    score = calculate_score(matched, missing, section_results, resume_text)
    match_level = get_match_level(score)

    return {
        "match_score": score,
        "match_level": match_level,
        "matched_skills_count": len(matched),
        "missing_skills_count": len(missing),
        "total_required_skills": len(requirements),
        "summary": (
            f"The resume is a {match_level.lower()} for this role. "
            f"It matches {len(matched)} out of {len(requirements)} detected job requirements."
        ),
        "strong_points": matched[:12],
        "missing_skills": missing[:12],
        "ats_issues": generate_ats_issues(missing, section_results, resume_text),
        "improvement_suggestions": generate_suggestions(missing, section_results),
        "interview_questions": generate_interview_questions(matched, missing),
        "section_check": section_results
    }