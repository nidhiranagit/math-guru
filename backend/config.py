# Math Guru - Backend Configuration
# All static/constant values in one place for maintainability

# --- App Settings ---
APP_TITLE = "Math Guru API"
APP_DESCRIPTION = "NCERT Math Learning & Testing API"

# --- CORS ---
CORS_ORIGINS = ["*"]
CORS_ALLOW_CREDENTIALS = True
CORS_ALLOW_METHODS = ["*"]
CORS_ALLOW_HEADERS = ["*"]

# --- API ---
API_PREFIX = "/api"

# --- Quiz Settings ---
QUIZ_TIME_LIMIT_SECONDS = 900       # 15 minutes
QUESTIONS_PER_QUIZ = 10             # MCQs per quiz session

# --- Grade Range ---
MIN_GRADE = 6
MAX_GRADE = 12

# --- Content Labels ---
SECTION_LABELS = {
    "explanation": "Explanation",
    "formulas": "Key Formulas",
    "examples": "Examples",
}

# --- Scoring ---
SCORE_THRESHOLDS = {
    "excellent": 80,    # >= 80%
    "good": 60,         # >= 60%
    "needs_work": 0,    # < 60%
}

SCORE_MESSAGES = {
    "excellent": "Excellent! You have a strong grasp of this topic!",
    "good": "Good job! Review the concepts you missed.",
    "needs_work": "Keep practicing! Review the chapter and try again.",
}
