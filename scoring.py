def score_resume(resume_text, skills):

    score = 0
    strengths = []
    weaknesses = []

    # skills scoring
    if len(skills) >= 5:
        score += 2
        strengths.append("Good number of technical skills")
    else:
        weaknesses.append("Add more relevant technical skills")

    # projects
    if "project" in resume_text:
        score += 2
        strengths.append("Projects mentioned")
    else:
        weaknesses.append("No projects mentioned")

    # experience
    if "intern" in resume_text or "experience" in resume_text:
        score += 2
        strengths.append("Experience included")
    else:
        weaknesses.append("No internship or work experience")

    # education
    if "b.tech" in resume_text or "degree" in resume_text:
        score += 1

    # certifications
    if "certificate" in resume_text:
        score += 1
        strengths.append("Certifications mentioned")

    # keywords
    keywords = ["machine learning", "python", "sql", "data", "analysis"]

    keyword_count = sum(word in resume_text for word in keywords)

    if keyword_count >= 3:
        score += 2

    return score, strengths, weaknesses