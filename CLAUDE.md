# CLAUDE.md — Claude Code instructions for AI Job Hunter OS

Read [AGENTS.md](AGENTS.md) first. Routing, safety rules, and the delivery checklist apply here without exception.

Built by [@Lionieio](https://x.com/Lionieio). Free community: [t.me/liioniieo](https://t.me/liioniieo).

## Quick workflow

1. **Check the machine.** Run `./setup/install.sh --check`. If `workspace/` is missing, run `./setup/install.sh init`.
2. **Load facts.** Read `workspace/profile.md` and the user’s CV. If either is missing, ask. Do not invent a biography.
3. **Route the request.**
   - Himalayas URL → `skills/himalayas/SKILL.md` + `templates/himalayas-cv.md`
   - We Work Remotely URL → `skills/we-work-remotely/SKILL.md` + `templates/weworkremotely-cv.md`
   - Remote OK URL → `skills/remote-ok/SKILL.md` + `templates/remoteok-cv.md`
   - Remotive URL → `skills/remotive/SKILL.md` + `templates/remotive-cv.md`
   - Wellfound URL → `skills/wellfound/SKILL.md` + `templates/wellfound-startup-cv.md`
   - Any JD or “reshape my CV” → also read `skills/ats-cv-reshaper/SKILL.md`
   - Outreach → `skills/founder-outreach/SKILL.md` + `templates/outreach-templates.md`
   - Interview → `skills/interview-prep/SKILL.md`
4. **Score, then rewrite.** Save the JD to `workspace/jd.txt`. Run:

   ```bash
   python3 scripts/ats_score.py workspace/cv.md workspace/jd.txt
   ```

   Rewrite bullets with the XYZ formula only where the source facts support the claim. Re-run the score. Show both reports.
5. **Export only when asked.** `python3 scripts/export_cv.py workspace/cv.md -o workspace/cv.html`
6. **Track as Saved.** Use `python3 scripts/tracker.py add` with status `Saved` unless the user says they already applied.
7. **Stop before submit.** Hand back the CV, the draft note, the gap list, and the questions the user still needs to answer.

## Claude Code specifics

- Prefer editing files under `workspace/`. Leave `templates/` as starters.
- Do not write personal CVs into `examples/` or the repo root.
- If a job page cannot be fetched, ask the user to paste the description. Do not guess the requirements.
- Keep cover notes short. Match the platform skill: Himalayas wants timezone and async proof; Remote OK wants specialist ROI; Wellfound wants a founder-facing 1-pager.
- Never mark an application `Applied` unless the user confirms they submitted it.
