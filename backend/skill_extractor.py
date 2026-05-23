import os
import requests

MODEL_NAME = os.getenv("MODEL_NAME", "gemma3:1b")
OLLAMA_API = os.getenv("OLLAMA_API", "http://localhost:11434")

def extract_skills(resume_text):
    prompt = f"""
    Extract only technical skills from this resume.

    Resume:
    {resume_text}

    Return skills as a comma separated list.
    """

    try:
        response = requests.post(
            f"{OLLAMA_API}/api/generate",   # ✅ use env variable
            json={
                "model": MODEL_NAME,         # ✅ use env variable
                "prompt": prompt,
                "stream": False
            },
            timeout=60
        )

        data = response.json()
        return data.get("response", "").strip()
    except Exception as e:
        print(f"ERROR extracting skills: {e}")
        return ""
