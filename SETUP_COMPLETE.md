# 🎉 AI Resume Analyzer - Complete Setup

## ✅ What's Been Built

### 1. **React Frontend** ✨
- Modern, responsive UI with Vite
- Resume upload interface with drag-drop
- Real-time analysis results display
- Beautiful gradient design with purple theme
- Mobile responsive (works on all devices)

### 2. **Fixed Backend** 🔧
- ✅ Removed `langchain_ollama` dependency
- ✅ Removed `faiss` dependency
- Now uses direct HTTP to Ollama (simpler & faster)
- Uses scikit-learn for semantic matching

### 3. **Docker Setup** 🐳
- `Dockerfile` for backend (FastAPI)
- `Dockerfile` for frontend (React)
- `docker-compose.yml` with 3 services:
  - **Backend** (Port 8000)
  - **Frontend** (Port 3000)
  - **Ollama** (Port 11434)

---

## 🚀 How to Run

### **Option 1: Docker (Recommended)**

```bash
cd /Users/daneshwarikabade/ai-resume-agent

# Start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

**Access:**
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- Ollama: http://localhost:11434

### **Option 2: Local Development**

**Terminal 1 - Backend:**
```bash
source venv/bin/activate
ollama serve  # Start Ollama in another tab first
uvicorn backend.main:app --reload --port 8001
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

Frontend will be at: http://localhost:5173

---

## 📁 Project Structure

```
ai-resume-agent/
├── backend/
│   ├── ai_agent.py          # AI suggestions via Ollama HTTP
│   ├── ats_score.py         # ATS scoring with cosine similarity
│   ├── main.py              # FastAPI app
│   ├── resume_parser.py     # PDF parsing
│   ├── skill_extractor.py   # Skill extraction via Ollama
│   ├── Dockerfile           # Backend container
│   ├── .dockerignore
│   └── uploads/             # Uploaded PDFs stored here
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx          # Main React component
│   │   ├── App.css          # Beautiful styling
│   │   ├── main.jsx
│   │   └── index.css
│   ├── Dockerfile           # Frontend container
│   ├── .dockerignore
│   ├── package.json         # Dependencies
│   ├── vite.config.js       # Build config
│   └── dist/                # Built app (production)
│
├── docker-compose.yml       # Orchestrate all services
├── requirements.txt         # Python dependencies
└── README.md               # Full documentation
```

---

## 🛠️ Key Technologies

| Layer | Tech Stack |
|-------|-----------|
| **Frontend** | React 18 + Vite + Modern CSS |
| **Backend** | FastAPI + Python 3.12 |
| **AI/ML** | Ollama (gemma3:1b) + Sentence Transformers |
| **Deployment** | Docker + Docker Compose |
| **PDF Processing** | PyPDF2 |
| **Vector Search** | scikit-learn cosine similarity |

---

## 📊 How It Works

1. **User uploads PDF resume** → Stored in `/backend/uploads`
2. **Backend extracts text** → PyPDF2 parsing
3. **Skill extraction** → Ollama AI analyzes skills
4. **ATS Scoring** → Compares resume skills vs job description using embeddings
5. **Results displayed** → Beautiful UI shows:
   - ✅ **ATS Score** (0-100%)
   - ✅ **Matched Skills** (green tags)
   - ❌ **Missing Skills** (red tags)
   - 💡 **AI Suggestions** (from Ollama)

---

## ⚡ Performance Features

- **No database** - Stateless design (simple & scalable)
- **Direct HTTP** - Faster than LangChain wrapper
- **Semantic matching** - Understands skill synonyms
- **Async uploads** - Non-blocking file processing
- **CORS enabled** - Frontend can call backend

---

## 🐛 Troubleshooting

**Port conflicts?**
```bash
# Kill process on port 8000/3000/11434
lsof -i :8000 | grep LISTEN | awk '{print $2}' | xargs kill -9
```

**Ollama not responding?**
```bash
# Check if Ollama service is running
ollama serve

# Pull the model (first time only)
ollama pull gemma3:1b
```

**Frontend not loading?**
```bash
# Rebuild frontend
cd frontend
npm install
npm run build
```

---

## 📝 API Endpoint

### POST `/upload-resume/`

**Request:**
```
Content-Type: multipart/form-data
file: <PDF file>
```

**Response:**
```json
{
  "filename": "resume.pdf",
  "skills": "Python,JavaScript,React",
  "ats_score": 75.5,
  "matched_skills": ["Python", "React"],
  "missing_skills": ["TypeScript", "Node.js"],
  "suggestions": "Consider adding TypeScript to match the job requirements..."
}
```

---

## 🎯 Next Steps

1. **Start Ollama:** `ollama serve`
2. **Pull model:** `ollama pull gemma3:1b`
3. **Run Docker:** `docker-compose up -d`
4. **Open browser:** http://localhost:3000
5. **Upload resume:** Test with your PDF

---

## 📚 Files Modified

✅ `/backend/skill_extractor.py` - Switched from LangChain to direct HTTP
✅ `/backend/ats_score.py` - Removed FAISS, using scikit-learn
✅ `/frontend/src/App.jsx` - Built complete resume analyzer UI
✅ `/frontend/src/App.css` - Professional styling
✅ Created: `docker-compose.yml`
✅ Created: `backend/Dockerfile`
✅ Created: `frontend/Dockerfile`
✅ Created: `requirements.txt`
✅ Updated: `README.md`

---

**Your AI Resume Analyzer is ready!** 🎉
