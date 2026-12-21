# Himalayas — timezone overlap and async remote

Use this skill when the user pastes a URL on `https://himalayas.app/jobs`, asks to hunt on Himalayas, or wants a CV positioned for async remote work.

Board: [https://himalayas.app/jobs](https://himalayas.app/jobs)

## Read first

- `AGENTS.md` — facts only, human submits, ATS-clean
- `workspace/profile.md` and the user’s CV
- `templates/himalayas-cv.md`
- `skills/ats-cv-reshaper/SKILL.md`
- `docs/PLATFORMS.md` (Himalayas section)

## What this board rewards

Himalayas listings often state whether a role is remote, which countries are eligible, and which timezone overlap the team expects. Hiring managers on this board look for people who can work without a standing meeting for every decision.

Position the candidate on three facts they actually have:

1. **Timezone** — city or UTC offset from the profile.
2. **Overlap** — the hours they can reliably share with the team. Never promise 24/7 coverage.
3. **Async proof** — written updates, design docs, recorded walkthroughs, tickets, or handoffs they have really done.

## Workflow

1. Confirm the URL is a Himalayas job. Fetch the posting. If the page is blocked, ask the user to paste the full description, salary text, location limits, and timezone notes.
2. Extract: title, company, seniority, must-have skills, nice-to-haves, timezone or overlap requirement, country restrictions, employment type, and published pay.
3. Screen fit against the profile:
   - **Apply** if must-haves and overlap are real.
   - **Stretch** if one must-have is adjacent and the user agrees to say so honestly.
   - **Skip** if the country, timezone, or core stack does not match. Say why.
4. Save the JD to `workspace/jd-<company>.txt`.
5. Draft the CV from `templates/himalayas-cv.md` into `workspace/`. Keep the timezone line. Replace every placeholder with profile facts. Delete sections the user cannot fill.
6. Run the ATS reshaper and:

   ```bash
   python3 scripts/ats_score.py workspace/<cv>.md workspace/jd-<company>.txt
   ```

7. Draft a short application note (120–180 words): overlap hours, one proof of async delivery, one proof of the core skill. Mark it DRAFT.
8. Suggest a tracker row with status `Saved`. Do not set `Applied` until the user confirms they submitted.
9. Stop. Ask the user to review timezone claims, pay expectations, and the CV before they apply on Himalayas.

## CV positioning

- Header line: `Remote · UTC±X · overlap with <team timezone> · <hours>`
- Summary: role + years that the CV supports + async working style + one real outcome.
- Experience bullets: outcome, how, and the remote constraint when it is true (“handed off across US and EU timezones”).
- Skills: only tools on the source CV, ordered toward the JD.
- Do not add a photo, a two-column layout, or a “remote-ready” graphic.

## Application note shape

```text
I am in <timezone> and can overlap <N> hours with <team window>.
At <company>, I <one real outcome> and kept the team unblocked with <written artifact they actually produced>.
The <must-have skill> work in this role matches <specific past project>.
Happy to share <portfolio link from the profile>.
```

If any bracket is unknown, ask. Do not invent the overlap or the artifact.

## Do not

- Invent timezone flexibility the user did not state.
- Hide a country restriction the posting lists.
- Submit the application or message the company.
- Raise the ATS score by adding tools the user has not used.
