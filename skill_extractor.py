import pandas as pd

skills_db = pd.read_csv("skills_dataset.csv")

skills_list = skills_db['skill_name'].tolist()

def extract_skills(resume_text):

    found_skills = []

    for skill in skills_list:
        if skill.lower() in resume_text:
            found_skills.append(skill)

    return list(set(found_skills))