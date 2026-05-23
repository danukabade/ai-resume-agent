# AI Resume Analyzer 🚀

An intelligent resume analyzer that uses AI to provide ATS scoring, skill matching, and improvement suggestions.

## Features

- 📄 **PDF Resume Upload** - Upload your resume for analysis
- 📊 **ATS Score** - Get a score based on job description matching
- ✅ **Skill Matching** - See which skills match the job description
- ❌ **Missing Skills** - Identify missing skills to add
- 💡 **AI Suggestions** - Get AI-powered improvement recommendations

## Tech Stack

**Backend:**
- FastAPI (Python)
- Ollama (Local LLM)
- Sentence Transformers (Embeddings)
- PyPDF2 (PDF parsing)

**Frontend:**
- React 18
- Vite
- Modern CSS

**Infrastructure:**
- Docker & Docker Compose
- Multi-container deployment

## Quick Start with Docker

### Prerequisites
- Docker & Docker Compose installed
- 4GB+ RAM recommended

### Run with Docker Compose

```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

Services will be available at:
- **Frontend:** http://localhost:3000
- **Backend API:** http://localhost:8000
- **Ollama:** http://localhost:11434

## Local Development Setup

### Backend Setup

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Start Ollama (separate terminal)
ollama serve

# In another terminal, pull the model
ollama pull gemma3:1b

# Run backend
uvicorn backend.main:app --reload --port 8001
```

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Start dev server
npm run dev
```

The app will be available at http://localhost:5173

## API Endpoints

### POST /upload-resume/
Upload a PDF resume and get analysis.

**Request:**
```
Content-Type: multipart/form-data
file: <PDF file>
```

**Response:**
```json
{
  "filename": "resume.pdf",
  "skills": "Python, JavaScript, React, ...",
  "ats_score": 75.5,
  "matched_skills": ["Python", "React"],
  "missing_skills": ["TypeScript", "Node.js"],
  "suggestions": "Consider adding TypeScript skills..."
}
```

### GET /
Health check endpoint.

## Environment Variables

Create a `.env` file in the root:

```
MODEL_NAME=gemma3:1b
```

## Directory Structure

```
ai-resume-agent/
├── backend/
│   ├── ai_agent.py          # AI suggestion generation
│   ├── ats_score.py         # ATS scoring logic
│   ├── main.py              # FastAPI app
│   ├── resume_parser.py     # PDF parsing
│   ├── skill_extractor.py   # Skill extraction
│   ├── Dockerfile
│   └── uploads/             # Uploaded resumes
├── frontend/
│   ├── src/
│   │   ├── App.jsx          # Main component
│   │   ├── App.css          # Styling
│   │   └── main.jsx
│   ├── Dockerfile
│   ├── package.json
│   └── vite.config.js
├── docker-compose.yml
└── requirements.txt
```

## Performance Tips

1. **First Run:** Initial model download takes time (~3-5 minutes)
2. **GPU Support:** For faster inference, set up NVIDIA CUDA with Ollama
3. **Caching:** Results are computed on-demand; consider adding Redis cache

## Troubleshooting

**Port Already in Use:**
```bash
# macOS/Linux
lsof -i :8000
kill -9 <PID>

# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

**Ollama Connection Issues:**
- Ensure Ollama is running: `ollama serve`
- Check it's pulling the model: `ollama pull gemma3:1b`
- Verify connectivity: `curl http://localhost:11434/api/tags`

**CORS Issues:**
- Backend CORS is configured to accept all origins
- Adjust in `backend/main.py` if needed

## Future Enhancements

- [ ] User authentication
- [ ] Resume history/storage
- [ ] Multiple language support
- [ ] Advanced analytics dashboard
- [ ] Resume template recommendations
- [ ] Integration with job boards

## License

MIT License - feel free to use and modify!

## Contributing

Contributions are welcome! Please feel free to submit pull requests.
