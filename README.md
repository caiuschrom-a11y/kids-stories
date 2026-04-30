# kids-stories

Personalized AI bedtime story generator. Parents enter child name +
age + favorite themes; we deliver a fresh story each night. Local
Qwen + safety guardrails (no violence/scary content, no danger advice).

## Pricing

- $9/mo per family — 1 story/night via email
- $19/mo — narrated MP3 via ElevenLabs (no parent reading required)
- $49/mo — printable storybook PDF mailed quarterly

## Run

```powershell
cd C:\openclaw-products\kids-stories
python -m venv .venv
.\.venv\Scripts\activate
pip install -e .

storybot story --name "Maya" --age 6 \
                --themes "ocean,dolphins,courage" \
                --lesson "kindness to others" \
                --minutes 7 \
                --out tonights-story.md
```

## Roadmap
- [ ] ElevenLabs narration (warm voice options)
- [ ] Mobile app delivery (push notification at bedtime)
- [ ] Multi-night arc / continuing stories
- [ ] Sibling mode (multiple kids in one story)
- [ ] Print-on-demand storybook quarterly
