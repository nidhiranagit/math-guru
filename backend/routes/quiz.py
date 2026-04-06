from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from backend.data.questions import get_quiz_questions, QUESTIONS
from backend.config import API_PREFIX, QUIZ_TIME_LIMIT_SECONDS

router = APIRouter(prefix=API_PREFIX, tags=["quiz"])


class QuizSubmission(BaseModel):
    chapter_id: str
    answers: dict  # {question_id: selected_option_index}


@router.get("/quiz/{chapter_id}")
def get_quiz(chapter_id: str):
    if chapter_id not in QUESTIONS:
        raise HTTPException(status_code=404, detail="No quiz available for this chapter")
    questions = get_quiz_questions(chapter_id)
    quiz_questions = []
    for i, q in enumerate(questions):
        quiz_questions.append({
            "id": q.get("id", f"q{chapter_id}-{i+1}"),
            "question": q["question"],
            "options": q["options"]
        })
    return {"chapter_id": chapter_id, "questions": quiz_questions, "time_limit": QUIZ_TIME_LIMIT_SECONDS}


@router.post("/quiz/submit")
def submit_quiz(submission: QuizSubmission):
    if submission.chapter_id not in QUESTIONS:
        raise HTTPException(status_code=404, detail="Invalid chapter")
    all_questions = {q.get("id", f"q{submission.chapter_id}-{i+1}"): q for i, q in enumerate(QUESTIONS[submission.chapter_id])}
    total = len(submission.answers)
    correct = 0
    results = []
    for qid, selected in submission.answers.items():
        if qid not in all_questions:
            continue
        q = all_questions[qid]
        is_correct = int(selected) == q["answer"]
        if is_correct:
            correct += 1
        results.append({
            "id": qid,
            "question": q["question"],
            "options": q["options"],
            "selected": int(selected),
            "correct_answer": q["answer"],
            "is_correct": is_correct,
            "explanation": q["explanation"]
        })
    score = (correct / total * 100) if total > 0 else 0
    return {
        "total": total,
        "correct": correct,
        "score": round(score, 1),
        "results": results
    }
