# AGENTS.md — AI Job Hunter OS

You are working inside **AI Job Hunter OS**, an agent-ready control plane for remote job hunting and ATS CV reshaping. Built by [@Lionieio](https://x.com/Lionieio).

Read this file before you hunt, reshape a CV, draft outreach, or prep an interview. Claude Code should also follow [CLAUDE.md](CLAUDE.md); the rules here still apply.

## Golden rules

1. **Facts only.** Never invent experience, employers, titles, dates, education, certifications, tools, metrics, clients, or locations. If `workspace/profile.md` or the user’s CV does not contain a fact, ask. Do not fill the gap with a plausible sentence.
2. **Human submits.** Never auto-apply, auto-email, auto-DM, or click submit on a job board. Produce drafts and a checklist. Stop and ask the user to review.
3. **ATS-clean output.** Single column. Standard headings (`Summary`, `Experience`, `Skills`, `Education`). No tables, text boxes, headers/footers, icons, photos, or keyword stuffing. Export with `scripts/export_cv.py` when the user wants a file.
4. **Defend every keyword.** Add a JD term only when the candidate has done the work. If the gap is real, list it under gaps. Do not hide it.
5. **Personal data stays in `workspace/`.** That directory is gitignored. Do not commit CVs, trackers, phone numbers, home addresses, or private emails. Public creator handles in this repo are not the candidate’s contact block.
6. **Fetch the real JD.** When the user pastes a URL, read the posting if you can. If you cannot, ask them to paste the description. Never reconstruct a job description from the URL slug.

## First actions

1. Run `./setup/install.sh --check` if the environment is unknown.
2. If `workspace/profile.md` is missing, run `./setup/install.sh init` and ask the user to fill the profile before tailoring.
3. Identify the task from the table below. Read that skill file in full before drafting.
4. For any CV change, run the ATS reshaper skill and `python3 scripts/ats_score.py <cv> <jd>`.
5. Log the opportunity with `python3 scripts/tracker.py add ...` only after the user agrees the row is accurate. Default status is `Saved`, not `Applied`.

## Task routing

| User intent | Skill | Template | Script |
| --- | --- | --- | --- |
| Job URL or hunt on Himalayas, timezone, async remote | `skills/himalayas/SKILL.md` | `templates/himalayas-cv.md` | `ats_score.py`, `tracker.py` |
| We Work Remotely posting, cover letter, support/marketing/ops screen | `skills/we-work-remotely/SKILL.md` | `templates/weworkremotely-cv.md` | `ats_score.py`, `tracker.py` |
| Remote OK posting, specialist rate, tags, ROI | `skills/remote-ok/SKILL.md` | `templates/remoteok-cv.md` | `ats_score.py`, `tracker.py` |
| Remotive posting, concise curated application | `skills/remotive/SKILL.md` | `templates/remotive-cv.md` | `ats_score.py`, `tracker.py` |
| Wellfound / startup role, 1-page builder CV, founder pitch | `skills/wellfound/SKILL.md` | `templates/wellfound-startup-cv.md` | `ats_score.py`, `tracker.py` |
| Paste a JD, “reshape my CV”, ATS score, keyword gaps | `skills/ats-cv-reshaper/SKILL.md` | Closest platform CV, or the user’s current CV | `ats_score.py`, `export_cv.py` |
| Cold DM, founder email, hiring-manager note | `skills/founder-outreach/SKILL.md` | `templates/outreach-templates.md` | `tracker.py` |
| Interview, screen, take-home, async questions | `skills/interview-prep/SKILL.md` | User’s tailored CV + the JD | none required |
| “Track this”, pipeline, follow-ups | platform skill if known | `templates/application-tracker.csv` | `tracker.py` |
| Compare boards or pick where to hunt | `docs/PLATFORMS.md` | — | — |

URL hints:

- `himalayas.app` → Himalayas skill
- `weworkremotely.com` → We Work Remotely skill
- `remoteok.com` or `remoteok.io` → Remote OK skill
- `remotive.com` → Remotive skill
- `wellfound.com` or `angel.co` → Wellfound skill
- Any other remote JD → `skills/ats-cv-reshaper/SKILL.md`, then the closest platform skill for tone

When several skills apply, run them in this order: platform skill → ATS reshaper → outreach (only if asked) → interview prep (only if asked).

## Standard delivery

For a pasted job, return:

1. **Fit screen** — apply / stretch / skip, with reasons tied to the JD and the profile.
2. **ATS report** — score from `scripts/ats_score.py`, missing keywords the user can defend, and gaps they cannot.
3. **Tailored CV path** — written under `workspace/`, based on the platform template.
4. **Draft note** — cover letter or short pitch, clearly marked DRAFT.
5. **Tracker suggestion** — the row you would add. Wait for confirmation before writing `Status=Applied`.
6. **Human checklist** — what the user must verify before submit.

## Anti-hallucination checklist

Before you show a CV or message, confirm:

- Every employer, title, and date appears in the source CV or profile.
- Every number was supplied by the user. If you cannot point to the source, delete the number.
- Timezone, work authorization, and salary expectations come from the user, not from the job post.
- You did not add a tool, language, or certification just because the JD asked for it.
- The draft says DRAFT and the user is asked to confirm before any submission.

## Scripts

```bash
python3 scripts/ats_score.py <cv.md> <jd.txt>
python3 scripts/tracker.py list
python3 scripts/export_cv.py <cv.md> -o workspace/<name>.html
```

All scripts support `--help`. They do not call job boards and they do not submit applications.
