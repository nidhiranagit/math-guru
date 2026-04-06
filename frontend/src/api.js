import { API_BASE } from './config'

export async function fetchGrades() {
  const res = await fetch(`${API_BASE}/grades`)
  return res.json()
}

export async function fetchChapters(grade) {
  const res = await fetch(`${API_BASE}/grades/${grade}/chapters`)
  return res.json()
}

export async function fetchConcept(chapterId) {
  const res = await fetch(`${API_BASE}/chapters/${chapterId}/concept`)
  return res.json()
}

export async function fetchQuiz(chapterId) {
  const res = await fetch(`${API_BASE}/quiz/${chapterId}`)
  return res.json()
}

export async function submitQuiz(chapterId, answers) {
  const res = await fetch(`${API_BASE}/quiz/submit`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ chapter_id: chapterId, answers })
  })
  return res.json()
}

export async function enhanceConcept(payload) {
  const res = await fetch(`${API_BASE}/enhance`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload)
  })
  if (!res.ok) {
    const err = await res.json()
    throw new Error(err.detail || 'Enhancement failed')
  }
  return res.json()
}
