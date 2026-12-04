import re

STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from", "has", "have",
    "in", "is", "it", "of", "on", "or", "our", "that", "the", "to", "we", "will",
    "with", "you", "your", "this", "their", "they", "who", "can", "must", "should",
    "about", "into", "such", "than", "also", "using", "use", "work", "working",
    "experience", "ability", "strong", "good", "team", "role", "years", "year",
}


def extract_keywords(text):
    """Return the set of meaningful lowercase words found in the text."""
    words = re.findall(r"[a-zA-Z][a-zA-Z+#.\-]{1,}", text.lower())
    return {w.strip(".-") for w in words if w.strip(".-") not in STOPWORDS and len(w.strip(".-")) > 1}


def match_resume(resume, job_description):
    """Compare a resume to a job description.

    Returns a dict with the match score (0-100), matched keywords and missing keywords.
    """
    resume_words = extract_keywords(resume)
    job_words = extract_keywords(job_description)
    if not job_words:
        return {"score": 0, "matched": [], "missing": []}
    matched = sorted(job_words & resume_words)
    missing = sorted(job_words - resume_words)
    score = round(100 * len(matched) / len(job_words))
    return {"score": score, "matched": matched, "missing": missing}
