"""Generate personalized kids' bedtime stories.

Inputs:
  - child name(s) and age
  - favorite themes (dinosaurs, space, etc.)
  - lesson / value to weave in (optional)
  - max length (5-15 minute read)

Output: plain-text story suitable for read-aloud or TTS narration.

Safety filters:
  - No violence / scary content
  - No commercial / brand mentions
  - No content that could be confused with real-world danger advice
"""

from __future__ import annotations

import json
from dataclasses import dataclass

from openai import OpenAI
from tenacity import retry, stop_after_attempt, wait_exponential

DEFAULT_BASE_URL = "http://localhost:11434/v1"
DEFAULT_MODEL = "qwen3-30b"


@dataclass
class Story:
    title: str
    body: str
    word_count: int
    estimated_minutes: float


PROMPT = """You write personalized bedtime stories for children.

Output STRICT JSON:
{
  "title": "<= 60 chars",
  "body": "the full story, 400-1200 words depending on requested length"
}

Hard rules:
- AGE-APPROPRIATE: no violence, no scary monsters, no death (unless gentle).
- NEVER use real-world danger advice (don't tell kids to climb things,
  approach strangers, eat unknown plants, etc.)
- NO commercial brands, NO copyrighted characters.
- WARM, slow tempo. Bedtime cadence — sentences taper toward sleep.
- The child's name appears 4-8 times naturally.
- End with a calm, sleepy resolution. Last sentence is a settling-down line.
"""


@retry(stop=stop_after_attempt(2), wait=wait_exponential(min=1, max=4))
def generate(*, child_name: str, child_age: int,
              themes: list[str], lesson: str | None = None,
              target_minutes: int = 7,
              client: OpenAI | None = None) -> Story:
    c = client or OpenAI(base_url=DEFAULT_BASE_URL, api_key="lm-studio")
    target_words = target_minutes * 130
    user = f"""Child: {child_name}, age {child_age}
Themes: {', '.join(themes)}
Lesson to gently weave in: {lesson or '(none — just a calming story)'}
Target words: {target_words} (~{target_minutes} min read)"""

    resp = c.chat.completions.create(
        model=DEFAULT_MODEL,
        messages=[{"role": "system", "content": PROMPT}, {"role": "user", "content": user}],
        max_tokens=3000, temperature=0.7,
        response_format={"type": "json_object"},
    )
    text = (resp.choices[0].message.content or "").strip()
    if text.startswith("```"):
        text = text.strip("`").lstrip("json").strip()
    data = json.loads(text)
    body = str(data.get("body", ""))
    wc = len(body.split())
    return Story(
        title=str(data.get("title", "Bedtime Story"))[:80],
        body=body,
        word_count=wc,
        estimated_minutes=round(wc / 130, 1),
    )
