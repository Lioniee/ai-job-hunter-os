# AI Job Hunter OS

> Turn Claude Code, Cursor, Codex, or Grok Bot into a remote job-hunting and ATS CV-reshaping studio — built by **[@Lionieio](https://x.com/Lionieio)**.

[![Built by @Lionieio](https://img.shields.io/badge/built%20by-%40Lionieio-000000?style=flat&logo=x)](https://x.com/Lionieio)
[![5 remote job boards](https://img.shields.io/badge/remote%20job%20boards-5-blue)](#the-5-boards)
[![Modular agent skills](https://img.shields.io/badge/modular%20agent%20skills-8-6f42c1)](#skills)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

Point an AI coding agent at this repo and it gets a clean control plane for remote work: which board you are on, which CV template to use, how to score keyword overlap, and when to stop and wait for you.

- **Agent routing** (`AGENTS.md` + `CLAUDE.md`) so Cursor, Codex, Claude Code, and Grok Bot pick the right skill, template, and script.
- **8 modular skills** for Himalayas, We Work Remotely, Remote OK, Remotive, Wellfound, ATS reshaping, founder outreach, and interview prep.
- **ATS-friendly templates** — single-column Markdown CVs, outreach drafts, and an application tracker.
- **Zero-dependency Python 3 scripts** to score a CV, track applications, and export print-ready HTML.
- **A gitignored `workspace/`** so your real CV never gets committed.

This is a drafting system. You review every CV, every message, and every submit.

---

## Quickstart

```bash
git clone https://github.com/Lioniee/ai-job-hunter-os.git
cd ai-job-hunter-os
./setup/install.sh --check
./setup/install.sh init
```

1. Clone the repo.
2. Run `./setup/install.sh --check`, then `./setup/install.sh init` and fill in `workspace/profile.md` with facts only.
3. Point Claude Code, Cursor, Codex, or Grok Bot at the folder. Paste a job URL or say “reshape my CV for this JD”.

The agent reads `AGENTS.md` (or `CLAUDE.md`), opens the matching skill, and drafts inside `workspace/`.

---

## Architecture

```text
ai-job-hunter-os/
├── AGENTS.md                      # Routing for Cursor, Codex, Grok Bot
├── CLAUDE.md                      # Routing for Claude Code
├── skills/                        # 8 modular playbooks
│   ├── himalayas/SKILL.md
│   ├── we-work-remotely/SKILL.md
│   ├── remote-ok/SKILL.md
│   ├── remotive/SKILL.md
│   ├── wellfound/SKILL.md
│   ├── ats-cv-reshaper/SKILL.md
│   ├── founder-outreach/SKILL.md
│   └── interview-prep/SKILL.md
├── templates/                     # ATS CVs, outreach, tracker, profile starter
├── scripts/                       # ats_score.py, tracker.py, export_cv.py
├── setup/install.sh               # --check and init
├── docs/PLATFORMS.md              # Board comparison + bonus boards
├── examples/                      # Sample CV and JD for the scripts
├── workspace/                     # Your CV and tracker (gitignored)
├── LICENSE
└── README.md
```

---

## The 5 boards

| Platform | Hunt here | Skill | CV template | Script to run |
| --- | --- | --- | --- | --- |
| [Himalayas](https://himalayas.app/jobs) | Timezone overlap, async remote | [`skills/himalayas`](skills/himalayas/SKILL.md) | [`templates/himalayas-cv.md`](templates/himalayas-cv.md) | `ats_score.py` |
| [We Work Remotely](https://weworkremotely.com/) | Tech, support, marketing, ops | [`skills/we-work-remotely`](skills/we-work-remotely/SKILL.md) | [`templates/weworkremotely-cv.md`](templates/weworkremotely-cv.md) | `ats_score.py` |
| [Remote OK](https://remoteok.com/) | Specialist roles, rate and ROI | [`skills/remote-ok`](skills/remote-ok/SKILL.md) | [`templates/remoteok-cv.md`](templates/remoteok-cv.md) | `ats_score.py` |
| [Remotive](https://remotive.com/) | Curated tech and non-tech | [`skills/remotive`](skills/remotive/SKILL.md) | [`templates/remotive-cv.md`](templates/remotive-cv.md) | `ats_score.py` |
| [Wellfound](https://wellfound.com/jobs) | Startup roles, founder pitch | [`skills/wellfound`](skills/wellfound/SKILL.md) | [`templates/wellfound-startup-cv.md`](templates/wellfound-startup-cv.md) | `ats_score.py` |

Universal skills, used on every board:

| Skill | Use when |
| --- | --- |
| [`ats-cv-reshaper`](skills/ats-cv-reshaper/SKILL.md) | Any JD needs keyword extraction, ATS scoring, XYZ bullets, and a gap check |
| [`founder-outreach`](skills/founder-outreach/SKILL.md) | You want a short DM or email to a founder or hiring manager |
| [`interview-prep`](skills/interview-prep/SKILL.md) | You have a screen, a take-home, or an async interview |

Board notes, hiring speed, and bonus boards live in [`docs/PLATFORMS.md`](docs/PLATFORMS.md).

---

## Scripts

All three scripts use the Python 3 standard library only.

```bash
# Keyword overlap between a CV and a job description
python3 scripts/ats_score.py examples/sample-cv.md examples/sample-jd.txt

# Application tracker (writes to workspace/my-applications.csv after init)
python3 scripts/tracker.py add --company "Northwind" --role "Senior Backend Engineer" \
  --platform Himalayas --url "https://himalayas.app/jobs/example" --status Saved
python3 scripts/tracker.py list
python3 scripts/tracker.py filter --platform Himalayas --status Saved
python3 scripts/tracker.py summarize

# Markdown CV → single-column HTML. Open it and Print → Save as PDF.
python3 scripts/export_cv.py examples/sample-cv.md -o /tmp/sample-cv.html
```

| Script | What it does |
| --- | --- |
| `scripts/ats_score.py` | Scores keyword overlap, lists matched terms, and flags missing high-signal keywords |
| `scripts/tracker.py` | Adds, lists, filters, and summarizes rows in the tracker CSV |
| `scripts/export_cv.py` | Exports an ATS-safe HTML CV with no external assets |

---

## Safety and ethics

These rules are binding for every agent that uses this repo:

1. **Never fabricate experience.** No invented employers, titles, dates, degrees, tools, metrics, or clients. If a fact is missing from `workspace/profile.md` or the user’s CV, ask.
2. **Never auto-submit.** Draft the CV, cover note, and form answers. The human reviews and clicks submit.
3. **Keep CVs ATS-clean.** Single column, standard headings, real text, no tables, no text boxes, no icons, no keyword stuffing.
4. **Only claim keywords you can defend** in an interview. A higher overlap score is worthless if the bullet is false.
5. **Keep personal data local.** Real CVs, emails, and trackers belong in `workspace/`, which is gitignored.

---

## What to say to the agent

- “Here is a Himalayas job: `<url>`. Screen it against my profile and draft a CV.”
- “Reshape my CV for this JD. Show the ATS score before and after.”
- “Write a 90-word founder note for this Wellfound role. Do not send it.”
- “Prep me for the interview. List likely questions and gaps I should not bluff.”

---

## Built by

**Lio** — [@Lionieio](https://x.com/Lionieio) on X · [github.com/Lioniee](https://github.com/Lioniee)

Free Telegram community: [t.me/liioniieo](https://t.me/liioniieo)

If this repo saves you a messy application, star it and share it with someone hunting remote work.

MIT License. See [LICENSE](LICENSE).
