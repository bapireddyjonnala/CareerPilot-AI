SKILLS_DB = [
    "Python",
    "Java",
    "JavaScript",
    "SQL",
    "HTML",
    "CSS",
    "React",
    "Node.js",
    "FastAPI",
    "MongoDB",
    "MySQL",
    "Git",
    "GitHub",
    "Machine Learning",
    "Deep Learning",
    "Artificial Intelligence",
    "Docker",
    "AWS",
    "TensorFlow",
    "PyTorch",
    "Pandas",
    "NumPy",
    "Postman"
]

def extract_skills(text):
    found_skills = []

    text = text.lower()

    for skill in SKILLS_DB:
        if skill.lower() in text:
            found_skills.append(skill)

    return list(set(found_skills))