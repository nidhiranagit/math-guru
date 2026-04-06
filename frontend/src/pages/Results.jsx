import { useLocation, Link, Navigate } from 'react-router-dom'
import { getScoreInfo } from '../config'

export default function Results() {
  const location = useLocation()
  const { result, chapterId } = location.state || {}

  if (!result) return <Navigate to="/" />

  const grade = chapterId.split('-')[0]
  const scoreInfo = getScoreInfo(result.score)
  const emoji = scoreInfo.emoji
  const message = scoreInfo.message

  return (
    <div className="results-page">
      <div className="score-card">
        <div className="score-emoji">{emoji}</div>
        <h1>Quiz Results</h1>
        <div className="score-circle">
          <div className="score-value">{result.score}%</div>
        </div>
        <p className="score-summary">
          You got <strong>{result.correct}</strong> out of <strong>{result.total}</strong> correct
        </p>
        <p className="score-message">{message}</p>
        <div className="result-actions">
          <Link to={`/concept/${chapterId}`} className="btn btn-learn">📖 Review Concepts</Link>
          <Link to={`/quiz/${chapterId}`} className="btn btn-quiz">🔄 Retake Quiz</Link>
          <Link to={`/grade/${grade}`} className="btn btn-secondary">← Back to Chapters</Link>
        </div>
      </div>

      <h2 className="review-heading">Answer Review</h2>
      <div className="review-list">
        {result.results.map((r, idx) => (
          <div key={r.id} className={`review-card ${r.is_correct ? 'correct' : 'wrong'}`}>
            <div className="review-header">
              <span className="review-num">Q{idx + 1}</span>
              <span className={`review-badge ${r.is_correct ? 'badge-correct' : 'badge-wrong'}`}>
                {r.is_correct ? '✓ Correct' : '✗ Wrong'}
              </span>
            </div>
            <p className="review-question">{r.question}</p>
            <div className="review-options">
              {r.options.map((opt, oi) => (
                <div
                  key={oi}
                  className={`review-option ${oi === r.correct_answer ? 'correct-answer' : ''} ${oi === r.selected && !r.is_correct ? 'wrong-answer' : ''}`}
                >
                  <span className="option-letter">{String.fromCharCode(65 + oi)}</span>
                  {opt}
                  {oi === r.correct_answer && <span className="check-mark"> ✓</span>}
                  {oi === r.selected && !r.is_correct && <span className="cross-mark"> ✗</span>}
                </div>
              ))}
            </div>
            <div className="review-explanation">
              <strong>Explanation:</strong> {r.explanation}
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}
