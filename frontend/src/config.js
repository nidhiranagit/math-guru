// Math Guru - Frontend Configuration
// All static/constant values in one place for maintainability

// --- API ---
export const API_BASE = 'http://localhost:8000/api'

// --- App Info ---
export const APP_NAME = 'Math Guru'
export const APP_TAGLINE = 'NCERT Mathematics - Grades 6 to 12'
export const APP_SUBTITLE = 'Learn concepts, practice with quizzes, master math!'

// --- Grade Range ---
export const MIN_GRADE = 6
export const MAX_GRADE = 12

// --- Quiz Settings ---
export const QUIZ_TIME_LIMIT = 900  // seconds (15 minutes)
export const QUIZ_TIMER_WARNING = 120  // seconds remaining to show warning

// --- Grade Display ---
export const GRADE_ICONS = ['📐', '📏', '📊', '🔢', '📈', '🧮', '🎓']
export const GRADE_COLORS = [
  '#6C63FF', '#FF6B6B', '#4CAF50', '#FF9800',
  '#2196F3', '#9C27B0', '#00BCD4'
]

// --- Score Messages ---
export const SCORE_CONFIG = {
  excellent: { min: 80, emoji: '🏆', message: 'Excellent! You nailed it!' },
  good: { min: 60, emoji: '👍', message: 'Good job! Review what you missed.' },
  needsWork: { min: 0, emoji: '📖', message: 'Keep practicing! Review and try again.' },
}

export function getScoreInfo(score) {
  if (score >= SCORE_CONFIG.excellent.min) return SCORE_CONFIG.excellent
  if (score >= SCORE_CONFIG.good.min) return SCORE_CONFIG.good
  return SCORE_CONFIG.needsWork
}
