import os
import requests

MODEL_NAME = os.getenv("MODEL_NAME", "gemma3:1b")   # ✅ corrected default
OLLAMA_API = os.getenv("OLLAMA_API", "http://localhost:11434")

def generate_suggestions(resume_text, missing_skills):
    prompt = f"""
    You are an AI resume assistant.

    Resume:
    {resume_text}

    Missing Skills:
    {missing_skills}

    Give 3-5 short suggestions to improve the resume.
    """

    try:
        response = requests.post(
            f"{OLLAMA_API}/api/generate",
            json={
                "model": MODEL_NAME,   # ✅ use env variable
                "prompt": prompt,
                "stream": False
            },
            timeout=60
        )
        data = response.json()
        return data.get("response", "No suggestions generated")

    except Exception as e:
        print("ERROR in AI:", e)
        return "AI suggestions failed"
