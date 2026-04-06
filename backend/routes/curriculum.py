from fastapi import APIRouter, HTTPException
from backend.data.curriculum import CURRICULUM
from backend.config import API_PREFIX

router = APIRouter(prefix=API_PREFIX, tags=["curriculum"])


@router.get("/grades")
def get_grades():
    grades = []
    for grade_num, grade_data in sorted(CURRICULUM.items()):
        grades.append({
            "grade": grade_data["grade"],
            "title": grade_data["title"],
            "chapter_count": len(grade_data["chapters"])
        })
    return {"grades": grades}


@router.get("/grades/{grade}/chapters")
def get_chapters(grade: int):
    if grade not in CURRICULUM:
        raise HTTPException(status_code=404, detail=f"Grade {grade} not found")
    grade_data = CURRICULUM[grade]
    chapters = []
    for ch in grade_data["chapters"]:
        chapters.append({
            "id": ch["id"],
            "title": ch["title"],
            "description": ch["description"]
        })
    return {"grade": grade, "title": grade_data["title"], "chapters": chapters}


@router.get("/chapters/{chapter_id}/concept")
def get_concept(chapter_id: str):
    grade_num = int(chapter_id.split("-")[0])
    if grade_num not in CURRICULUM:
        raise HTTPException(status_code=404, detail="Chapter not found")
    for ch in CURRICULUM[grade_num]["chapters"]:
        if ch["id"] == chapter_id:
            return {
                "chapter_id": ch["id"],
                "title": ch["title"],
                "description": ch["description"],
                "concepts": ch["concepts"]
            }
    raise HTTPException(status_code=404, detail="Chapter not found")
