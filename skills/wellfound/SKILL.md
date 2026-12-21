# Wellfound — 1-page startup CV and founder pitch

Use this skill when the user pastes a URL on `https://wellfound.com/jobs`, an old `angel.co` job link, or asks for a startup application or a note to a founder.

Board: [https://wellfound.com/jobs](https://wellfound.com/jobs)

## Read first

- `AGENTS.md`
- `workspace/profile.md` and the user’s CV
- `templates/wellfound-startup-cv.md`
- `templates/outreach-templates.md`
- `skills/ats-cv-reshaper/SKILL.md`
- `skills/founder-outreach/SKILL.md`
- `docs/PLATFORMS.md` (Wellfound section)

## What this board rewards

Wellfound hiring is often founder-led. The reader wants to know what the candidate has built, at what stage, and whether they can own a messy problem. Equity ranges are not salary. Copy salary and equity text as published, and keep them separate in the tracker notes.

## 1-page builder CV

Start from `templates/wellfound-startup-cv.md` and write `workspace/cv-<company>.md`.

Required shape:

- Name and contact links the user provided
- One-line target: the role, plus stage experience only if true (`seed`, `Series A`, `0-to-1`) 
- Summary of 2–3 lines: what they build and one real outcome
- Experience: company, title, dates, 2–4 bullets focused on shipped work
- Projects or proof links, only if the user has them
- Skills the user can defend
- Education if provided

Cut:

- Long objective statements
- Every tool the user has touched
- Equity or salary demands, unless the user asks to include them

Run:

```bash
python3 scripts/ats_score.py workspace/cv-<company>.md workspace/jd-<company>.txt
```

Startup posts still pass through ATS or a skim. Keyword alignment matters. Fabricated startup vocabulary does not.

## Founder pitch

If a founder or hiring lead is named on the post or the user supplies the name, draft a note with `skills/founder-outreach/SKILL.md`. If no name is available, write “Hi <Company> team” and do not guess.

Pitch constraints:

- 70–120 words
- First sentence: the role and one relevant proof
- Second: why this company’s problem, using only what the posting or the user said
- Third: a link to proof
- No flattery paragraph, no “I hope this finds you well”

Mark the pitch DRAFT. Do not send it.

## Workflow

1. Fetch the Wellfound posting or ask for a paste. Capture role, company, stage if stated, salary text, equity text, location, and must-haves. Save the JD to `workspace/jd-<company>.txt`.
2. Screen apply / stretch / skip. Flag roles that require on-site days, a visa the user does not have, or a stack they do not know.
3. Build the 1-page CV and score it.
4. Draft the founder note if the user wants outreach.
5. Suggest a tracker row. Put salary text in `Salary_Range`. Put equity text in `Notes`. Status `Saved`.
6. Ask the user to review the CV and the note before anything is sent on Wellfound.

## Do not

- Retitle the user as “Founding Engineer” unless that was their title or the user explicitly wants to describe founding work they did.
- Treat equity as cash compensation.
- Invent traction, users, or funding for the candidate’s past companies.
- Submit the Wellfound application or message the founder.
