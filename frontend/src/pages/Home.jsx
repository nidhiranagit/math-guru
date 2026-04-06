import { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'
import { fetchGrades } from '../api'

const gradeColors = {
  6: '#4CAF50', 7: '#2196F3', 8: '#FF9800',
  9: '#9C27B0', 10: '#E91E63', 11: '#00BCD4', 12: '#F44336',
  13: '#1A237E', 14: '#004D40', 15: '#BF360C'
}

const gradeIcons = {
  6: '🔢', 7: '📏', 8: '📊', 9: '📐', 10: '🎯', 11: '🧮', 12: '∫',
  13: '🎓', 14: '🎓', 15: '🎓'
}

const gradeLabels = {
  13: 'B.Tech M1',
  14: 'B.Tech M2',
  15: 'B.Tech M3'
}

export default function Home() {
  const [grades, setGrades] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchGrades().then(data => {
      setGrades(data.grades)
      setLoading(false)
    }).catch(() => setLoading(false))
  }, [])

  if (loading) return <div className="loading">Loading...</div>

  return (
    <div className="home">
      <div className="hero">
        <h1>Master Mathematics</h1>
        <p>Learn concepts and test your knowledge based on NCERT curriculum</p>
        <p className="hero-sub">Select your class to begin</p>
      </div>
      <div className="grade-grid">
        {grades.map(g => (
          <Link
            key={g.grade}
            to={`/grade/${g.grade}`}
            className="grade-card"
            style={{ '--card-color': gradeColors[g.grade] }}
          >
            <div className="grade-icon">{gradeIcons[g.grade]}</div>
            <div className="grade-number">{gradeLabels[g.grade] || `Class ${g.grade}`}</div>
            <div className="grade-chapters">{g.chapter_count} Chapters</div>
          </Link>
        ))}
      </div>
    </div>
  )
}
