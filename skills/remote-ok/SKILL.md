# Remote OK — specialist ROI and tag matching

Use this skill when the user pastes a URL on `https://remoteok.com/`, asks to hunt on Remote OK, or wants a CV aimed at a specialist remote role.

Board: [https://remoteok.com/](https://remoteok.com/)

## Read first

- `AGENTS.md`
- `workspace/profile.md` and the user’s CV
- `templates/remoteok-cv.md`
- `skills/ats-cv-reshaper/SKILL.md`
- `docs/PLATFORMS.md` (Remote OK section)

## What this board rewards

Remote OK is tag-driven. Candidates and companies scan stack, seniority, and pay. Specialist contractor posts sometimes sit in a rough hourly band of $50–$250/hr, and full-time posts use annual ranges. Those figures are market context, not a rate you assign to the user.

Your job is to show **return on the hire** using outcomes the user can defend:

- Scope they owned
- Reliability, latency, revenue, conversion, retention, or cost — only with user-supplied numbers
- Speed of delivery
- The specialist skill named in the tags

If the user has no number for a claim, write the outcome in plain language without a fabricated metric.

## Tag matching

1. List the posting’s tags and must-have skills.
2. Split them into: **defendable** (on the CV or profile), **adjacent** (related work the user agrees to describe accurately), and **missing**.
3. Reorder the Skills line so defendable tags appear first, using the JD’s spelling when it matches the user’s real skill (`PostgreSQL`, not a renamed synonym they do not use).
4. Do not add a missing tag to the CV. Put missing tags in the gap list.
5. If more than the core tags are missing, recommend skip.

## Workflow

1. Fetch the posting or ask for a paste. Capture title, company, tags, pay text, location limits, and contract vs full-time. Save to `workspace/jd-<company>.txt`.
2. Screen rate fit only against the user’s stated target in the profile. If the post’s published pay is below that target, flag it. Do not talk the user into a rate they did not set.
3. Tailor `templates/remoteok-cv.md` into `workspace/`.
   - Summary: specialist identity + years supported by the CV + one real outcome.
   - Each recent role: 3–5 bullets in XYZ form where the facts exist.
   - A short “Selected proof” line is allowed only for links the user provided.
4. Score:

   ```bash
   python3 scripts/ats_score.py workspace/<cv>.md workspace/jd-<company>.txt
   ```

5. Draft a short note (80–140 words): the specialist problem in the JD, the closest proof, and availability. Mark it DRAFT.
6. Suggest a tracker row. Copy published pay into `Salary_Range` exactly. Status `Saved`.
7. Stop for human review before any Remote OK application.

## ROI bullet pattern

Use this only when every part is sourced:

```text
<Action verb> <what you owned>, <measured result the user supplied>, by <method the user used>.
```

Example of a sourced bullet (sample data, not a user fact):

```text
Cut p95 API latency from 420ms to 180ms by adding Redis caching and PostgreSQL indexes.
```

If the user only said “I improved latency”, write “Improved API latency” and ask for the measurement. Do not supply 420ms yourself.

## Do not

- Promise a $50–$250/hr rate the user did not ask to target.
- Stuff tags into a skills cloud or a table.
- Inflate a generalist CV into a specialist one.
- Submit or bid on the user’s behalf.
