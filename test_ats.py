#!/usr/bin/env python3
"""Test script to verify ATS score matching with the new parsing logic"""

import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer("all-MiniLM-L6-v2")

# Your resume skills
resume_skills = "Programming, Python, Java, FastAPI, Django, React.js, Redux, SQL, Machine Learning, NLP, LangChain, Ollama, Pandas, NumPy, Scikit-learn, Git, GitHub, Docker, MySQL, SQLite, FAISS, U-Net, TensorFlow, OpenCV, Slicer, JavaScript, REST APIs, Data Analysis, Software Development, Algorithm Design, System Design, Model Building, Debugging, React Suspense, Backend Development, Cloud Computing, Computer Networking, UI/UX Design"

# Your job description
job_description = """Strong expertise in Go Lang, and React, with knowledge of clean coding practices and the SOLID principle, and familiarity with SvelteKit is desirable. ·       Experience in architecture design, with a strong emphasis on React SvelteKit ·       Knowledge of web architectures, including Server-side rendering (SSR), Client-side rendering (CSR), static site generation (SSG), and Single page applications (SPA), with practical experience in SvelteKit. ·       Proficiency in frontend technologies such as HTML, CSS, and JavaScript, with a focus on SvelteKit for frontend development. ·       Experience in REST and GraphQL API development and integration with databases, with a preference for React / Svelt Js capabilities in API development. ·       Strong problem-solving and critical thinking skills, with experience in automated testing frameworks and a focus on ensuring code quality. ·       Excellent communication skills and the ability to collaborate effectively within a team. ·       Proficient with Version Control Systems (VCS) like GitHub, to effectively manage codebase and collaborate with team members."""

def calculate_ats_score(resume_skills, job_description):
    resume_list = list(set([skill.strip() for skill in resume_skills.split(",") if skill.strip()]))
    
    # Parse job description - handle both newlines and bullet points (·)
    job_list = []
    for line in job_description.split("\n"):
        # Split by bullet point (·) if present
        if "·" in line:
            parts = [p.strip() for p in line.split("·") if p.strip()]
            job_list.extend(parts)
        else:
            cleaned = line.strip()
            if cleaned:
                job_list.append(cleaned)
    
    # Further clean up
    job_list = list(set([item for item in job_list if len(item) > 3]))

    if not resume_list or not job_list:
        return 0, [], job_list

    resume_embeddings = model.encode(resume_list)
    job_embeddings = model.encode(job_list)

    similarities = cosine_similarity(job_embeddings, resume_embeddings)
    max_similarities = np.max(similarities, axis=1)

    matched_skills = []
    missing_skills = []

    threshold = 0.4  # Lowered threshold

    for i, sim in enumerate(max_similarities):
        if sim > threshold:
            matched_skills.append(job_list[i])
        else:
            missing_skills.append(job_list[i])

    ats_score = (len(matched_skills) / len(job_list)) * 100 if job_list else 0
    return round(ats_score, 2), matched_skills, missing_skills


# Run the test
ats_score, matched, missing = calculate_ats_score(resume_skills, job_description)

print("=" * 80)
print("ATS SCORE ANALYSIS")
print("=" * 80)
print(f"\n📊 ATS Score: {ats_score}%\n")

print(f"✅ MATCHED SKILLS ({len(matched)}):")
for skill in sorted(matched):
    print(f"   • {skill}")

print(f"\n❌ MISSING SKILLS ({len(missing)}):")
for skill in sorted(missing):
    print(f"   • {skill}")

print("\n" + "=" * 80)
