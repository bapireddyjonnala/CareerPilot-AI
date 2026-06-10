def calculate_ats_score(text, skills):
    
    score = 0

    strengths = []
    weaknesses = []

    # Skills
    if len(skills) >= 10:
        score += 30
        strengths.append("Strong technical skill set")
    else:
        weaknesses.append("Add more technical skills")

    # GitHub
    if "github" in text.lower():
        score += 15
        strengths.append("GitHub profile included")
    else:
        weaknesses.append("GitHub profile missing")

    # LinkedIn
    if "linkedin" in text.lower():
        score += 10
        strengths.append("LinkedIn profile included")
    else:
        weaknesses.append("LinkedIn profile missing")

    # Projects
    if "project" in text.lower():
        score += 25
        strengths.append("Projects section present")
    else:
        weaknesses.append("Projects section missing")

    # Internship
    if "internship" in text.lower():
        score += 20
        strengths.append("Internship experience found")
    else:
        weaknesses.append("No internship experience")

    score = min(score, 100)

    return {
        "ats_score": score,
        "strengths": strengths,
        "weaknesses": weaknesses
    }