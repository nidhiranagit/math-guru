import { useState, useEffect, useRef } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { fetchQuiz, submitQuiz } from '../api'
import { QUIZ_TIME_LIMIT, QUIZ_TIMER_WARNING } from '../config'

export default function Quiz() {
  const { chapterId } = useParams()
  const navigate = useNavigate()
  const [questions, setQuestions] = useState([])
  const [answers, setAnswers] = useState({})
  const [loading, setLoading] = useState(true)
  const [submitting, setSubmitting] = useState(false)
  const [timeLeft, setTimeLeft] = useState(QUIZ_TIME_LIMIT)
  const timerRef = useRef(null)
  const grade = chapterId.split('-')[0]

  useEffect(() => {
    fetchQuiz(chapterId).then(data => {
      setQuestions(data.questions)
      setTimeLeft(data.time_limit)
      setLoading(false)
    }).catch(() => setLoading(false))
  }, [chapterId])

  useEffect(() => {
    if (!loading && questions.length > 0) {
      timerRef.current = setInterval(() => {
        setTimeLeft(prev => {
          if (prev <= 1) {
            clearInterval(timerRef.current)
            handleSubmit()
            return 0
          }
          return prev - 1
        })
      }, 1000)
    }
    return () => clearInterval(timerRef.current)
  }, [loading, questions])

  const handleAnswer = (qId, optIndex) => {
    setAnswers(prev => ({ ...prev, [qId]: optIndex }))
  }

  const handleSubmit = async () => {
    clearInterval(timerRef.current)
    setSubmitting(true)
    const result = await submitQuiz(chapterId, answers)
    navigate('/results', { state: { result, chapterId } })
  }

  const formatTime = (seconds) => {
    const m = Math.floor(seconds / 60)
    const s = seconds % 60
    return `${m}:${s.toString().padStart(2, '0')}`
  }

  if (loading) return <div className="loading">Loading quiz...</div>
  if (questions.length === 0) return <div className="error">No quiz available</div>

  const answered = Object.keys(answers).length
  const total = questions.length
  const progress = (answered / total) * 100

  return (
    <div className="quiz-page">
      <div className="quiz-header">
        <div className="quiz-info">
          <h2>Quiz - {chapterId.replace('-', ' Class ')}</h2>
          <span className="quiz-progress">{answered}/{total} answered</span>
        </div>
        <div className={`quiz-timer ${timeLeft < QUIZ_TIMER_WARNING ? 'timer-warning' : ''}`}>
          ⏱ {formatTime(timeLeft)}
        </div>
      </div>

      <div className="progress-bar-container">
        <div className="progress-bar" style={{ width: `${progress}%` }} />
      </div>

      <div className="questions-list">
        {questions.map((q, idx) => (
          <div key={q.id} className={`question-card ${answers[q.id] !== undefined ? 'answered' : ''}`}>
            <div className="question-number">Q{idx + 1}</div>
            <p className="question-text">{q.question}</p>
            <div className="options-grid">
              {q.options.map((opt, oi) => (
                <button
                  key={oi}
                  className={`option-btn ${answers[q.id] === oi ? 'selected' : ''}`}
                  onClick={() => handleAnswer(q.id, oi)}
                >
                  <span className="option-letter">{String.fromCharCode(65 + oi)}</span>
                  <span className="option-text">{opt}</span>
                </button>
              ))}
            </div>
          </div>
        ))}
      </div>

      <div className="quiz-footer">
        <button
          className="btn btn-submit"
          onClick={handleSubmit}
          disabled={submitting}
        >
          {submitting ? 'Submitting...' : `Submit Quiz (${answered}/${total} answered)`}
        </button>
      </div>
    </div>
  )
}
