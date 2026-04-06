import { useState, useEffect } from 'react'
import { useParams, Link } from 'react-router-dom'
import { fetchChapters } from '../api'

export default function Chapters() {
  const { grade } = useParams()
  const [data, setData] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchChapters(grade).then(d => {
      setData(d)
      setLoading(false)
    }).catch(() => setLoading(false))
  }, [grade])

  if (loading) return <div className="loading">Loading...</div>
  if (!data) return <div className="error">Grade not found</div>

  return (
    <div className="chapters-page">
      <div className="page-header">
        <Link to="/" className="back-btn">← Back to Classes</Link>
        <h1>{data.title}</h1>
        <p>Select a chapter to learn concepts or take a quiz</p>
      </div>
      <div className="chapters-list">
        {data.chapters.map((ch, i) => (
          <div key={ch.id} className="chapter-card">
            <div className="chapter-num">Chapter {i + 1}</div>
            <h3 className="chapter-title">{ch.title}</h3>
            <p className="chapter-desc">{ch.description}</p>
            <div className="chapter-actions">
              <Link to={`/concept/${ch.id}`} className="btn btn-learn">
                📖 Learn Concept
              </Link>
              <Link to={`/quiz/${ch.id}`} className="btn btn-quiz">
                ✏️ Take Quiz
              </Link>
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}
