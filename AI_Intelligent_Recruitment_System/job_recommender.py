import pandas as pd
from skill_analyzer import semantic_match

def recommend_jobs(resume_text):
    jobs = pd.read_csv("jobs.csv")
    results = []

    for _, row in jobs.iterrows():
        score = semantic_match(resume_text, row["skills"])
        results.append((row["job_title"], score))

    results.sort(key=lambda x: x[1], reverse=True)
    return results
