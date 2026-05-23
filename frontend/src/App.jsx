import { useState } from 'react'
import './App.css'

function App() {
  const [file, setFile] = useState(null)
  const [jobDescription, setJobDescription] = useState('')
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)
  const [error, setError] = useState(null)

  const handleSubmit = async (e) => {
    e.preventDefault()

    if (!file || !jobDescription.trim() === '') {
      setError('Please upload resume (PDF) and enter job description')
      return
    }

    setLoading(true)
    setError(null)
    setResult(null)

    const formData = new FormData()
    formData.append('file', file)
    formData.append('job_description', jobDescription)

    try {
      const res = await fetch('/upload-resume/', {  // Relative URL - works with proxy/Docker
        method: 'POST',
        body: formData,
      })

      if (!res.ok) {
        const errorData = await res.json().catch(() => ({}))
        throw new Error(errorData.detail || `HTTP ${res.status}: ${res.statusText}`)
      }

      const data = await res.json()
      setResult(data)
    } catch (err) {
      console.error('Analysis error:', err)
      setError(err.message || 'Analysis failed. Check backend/Ollama.')
    } finally {
      setLoading(false)
    }
  }

  // Clean and parse suggestions better
  const parseSuggestions = (text) => {
    if (!text || text === 'Error generating suggestions') return ['AI temporarily unavailable.']
    
    // Clean markdown, bullets, numbers
    let cleaned = text
      .replace(/\*\*(.*?)\*\*/g, '$1')  // bold
      .replace(/[-*•]\s?/g, '')         // bullets
      .replace(/^\d+\.\s*/gm, '')       // numbers
      .replace(/\n\s*\n/g, '\n')        // extra newlines
      .trim()
    
    return cleaned
      .split('\n')
      .map(line => line.trim())
      .filter(line => line.length > 15 && !line.toLowerCase().includes('daneshwari') && !line.includes('---'))
      .slice(0, 5)
  }

  const CircularProgress = ({ percentage }) => {
    const strokeDash = `${percentage * 3.6}deg`
    return (
      <div style={{ textAlign: 'center' }}>
        <div
          style={{
            width: '120px',
            height: '120px',
            borderRadius: '50%',
            background: `conic-gradient(#10b981 ${strokeDash}, #e5e7eb 0deg)`,
            position: 'relative'
          }}
        >
          <div
            style={{
              width: '90px',
              height: '90px',
              background: 'white',
              borderRadius: '50%',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              margin: '15px auto',
              fontWeight: 'bold',
              color: percentage > 70 ? '#059669' : '#6b7280',
              fontSize: '20px'
            }}
          >
            {percentage}%
          </div>
        </div>
        <p style={{ marginTop: '10px', fontSize: '14px', color: '#6b7280' }}>
          {percentage > 80 ? 'Excellent' : percentage > 60 ? 'Good' : percentage > 40 ? 'Fair' : 'Needs Work'}
        </p>
      </div>
    )
  }

  return (
    <div className="app-container">
      {loading && (
        <div className="loading-overlay">
          <div>🔍 Analyzing Resume...</div>
          <div style={{ fontSize: '12px', opacity: 0.8 }}>Extracting skills → ATS score → AI suggestions</div>
        </div>
      )}

      <div className="main-card">
        <h1 className="title">AI Resume Analyzer</h1>
        <p className="subtitle">ATS-optimized instantly with semantic matching</p>

        {!result ? (
          <form onSubmit={handleSubmit}>
            <div className="section">
              <h3>📄 Upload Resume (PDF)</h3>
              <div className="upload-box">
                <input
                  type="file"
                  accept=".pdf"
                  onChange={(e) => setFile(e.target.files?.[0] || null)}
                  required
                />
                <p>{file ? file.name : 'PDF only (max 10MB)'}</p>
              </div>
            </div>

            <div className="section">
              <h3>💼 Job Description</h3>
              <textarea
                value={jobDescription}
                onChange={(e) => setJobDescription(e.target.value)}
                placeholder="Paste the full job description here..."
                rows={6}
                required
              />
            </div>

            {error && (
              <div style={{ 
                background: '#fee2e2', 
                color: '#dc2626', 
                padding: '12px', 
                borderRadius: '8px', 
                margin: '16px 0',
                borderLeft: '4px solid #dc2626'
              }}>
                ⚠️ {error}
              </div>
            )}

            <button type="submit" disabled={loading}>
              {loading ? 'Analyzing...' : '✨ Analyze My Resume'}
            </button>
          </form>
        ) : (
          <div className="results-container">
            <div className="results-header">
              <h2>📊 Analysis Complete</h2>
              <button onClick={() => {setResult(null); setError(null)}}>← New Analysis</button>
            </div>

            <div className="result-card">
              <h3>🎯 ATS Score</h3>
              <CircularProgress percentage={result.ats_score || 0} />
              <p style={{ textAlign: 'center', marginTop: '8px' }}>
                {result.skills ? `${result.skills.split(',').length} skills detected` : ''}
              </p>
            </div>

            <div className="result-card">
              <h3>✅ Matched Skills ({result.matched_skills?.length || 0}/{result.matched_skills?.length + result.missing_skills?.length || 0})</h3>
              <div className="skills-container">
                {result.matched_skills?.map((s, i) => (
                  <span key={i} className="skill green" title={s}>{s.length > 30 ? s.slice(0,27)+'...' : s}</span>
                )) || 'None'}
              </div>
            </div>

            <div className="result-card">
              <h3>❌ Missing Skills</h3>
              <div className="skills-container">
                {result.missing_skills?.map((s, i) => (
                  <span key={i} className="skill red" title={s}>{s.length > 30 ? s.slice(0,27)+'...' : s}</span>
                )) || 'None'}
              </div>
            </div>

            <div className="result-card">
              <h3>💡 AI Suggestions</h3>
              <ul className="suggestions-list">
                {parseSuggestions(result.suggestions).map((suggestion, index) => (
                  <li key={index}>{suggestion}</li>
                ))}
              </ul>
            </div>

            {result.filename && (
              <div className="result-card">
                <h4>📁 Processed: {result.filename}</h4>
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  )
}

export default App

