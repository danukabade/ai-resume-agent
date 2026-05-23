# ATS Score & AI Suggestions Fix

## Plan Steps:
- [ ] 1. Update docker-compose.yml: ollama command to pull gemma3:1b model
- [ ] 2. docker-compose up -d --build
- [ ] 3. Wait for model download (~2GB)
- [ ] 4. Test app: upload PDF + job desc → skills extracted, ATS >0, suggestions
- [ ] 5. Verify ollama list has gemma3:1b

Current: Fixed ollama command syntax. Running `docker-compose down && up -d --build`. Model pull will start after ollama serve.
