from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from backend.config import API_PREFIX
import anthropic
import os

router = APIRouter(prefix=API_PREFIX, tags=["enhance"])

ENHANCE_PROMPT = """You are a math teacher who teaches NCERT math concepts to data scientists and ML engineers
who already know these topics but want to revise and connect them to real-world applications.

IMPORTANT RULES:
1. Write in HINGLISH (Hindi written in English script, mixed with English technical terms).
   Example: "Matrices ka use hota hai ML models mein. Jab hum neural network train karte hain,
   weights ek matrix mein store hote hain."
2. Keep all mathematical formulas, symbols, and technical terms in English.
3. Connect EVERY concept to real-world data science / ML / AI applications.
   - Matrices → neural network weights, image transformations
   - Determinants → checking if system has unique solution, matrix invertibility
   - Probability → Bayesian inference, A/B testing
   - Statistics → feature analysis, data distributions
   - Calculus → gradient descent, optimization
   - Linear algebra → PCA, SVD, embeddings
4. Use simple, intuitive language. Explain "WHY" this matters, not just "WHAT" it is.
5. Keep the same structure with section headers like DEFINITION:, INTUITION:, REASONING:, etc.
6. Add a "DATA SCIENCE CONNECTION:" section showing how this concept is used in DS/ML.
7. Be conversational and friendly, like a senior colleague explaining to a junior.

Now enhance this math concept:

TOPIC: {title}
CHAPTER: {chapter_title}
GRADE: {grade}

ORIGINAL EXPLANATION:
{explanation}

ORIGINAL FORMULAS:
{formulas}

ORIGINAL EXAMPLES:
{examples}

Rewrite the explanation in Hinglish with data science connections. Keep formulas in English.

CRITICAL FORMAT RULES:
- Return ONLY the enhanced explanation text
- Do NOT use markdown code fences (```) anywhere
- Do NOT use markdown headers (##, ###)
- Do NOT include FORMULAS: or EXAMPLES: sections (they are shown separately)
- Use DEFINITION:, INTUITION:, REASONING:, DATA SCIENCE CONNECTION: as section labels
- Write each section as: LABEL: content on the same line
- Separate sections with a blank line"""


class EnhanceRequest(BaseModel):
    chapter_id: str
    concept_index: int
    title: str
    chapter_title: str
    explanation: str
    formulas: list[str]
    examples: list[str]


@router.post("/enhance")
async def enhance_concept(req: EnhanceRequest):
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise HTTPException(status_code=500, detail="ANTHROPIC_API_KEY not set")

    grade = req.chapter_id.split("-")[0]
    prompt = ENHANCE_PROMPT.format(
        title=req.title,
        chapter_title=req.chapter_title,
        grade=grade,
        explanation=req.explanation,
        formulas="\n".join(req.formulas),
        examples="\n".join(req.examples),
    )

    try:
        client = anthropic.Anthropic(api_key=api_key)
        message = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=2000,
            messages=[{"role": "user", "content": prompt}],
        )
        enhanced_text = message.content[0].text
        return {"enhanced_explanation": enhanced_text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
