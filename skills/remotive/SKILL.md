# Remotive — concise curated applications

Use this skill when the user pastes a URL on `https://remotive.com/`, asks to hunt on Remotive, or wants a short ATS CV for a curated tech or non-tech remote role.

Board: [https://remotive.com/](https://remotive.com/)

## Read first

- `AGENTS.md`
- `workspace/profile.md` and the user’s CV
- `templates/remotive-cv.md`
- `skills/ats-cv-reshaper/SKILL.md`
- `docs/PLATFORMS.md` (Remotive section)

## What this board rewards

Remotive listings are curated and usually specific about scope. Reviewers skim. The winning CV is short, literal, and easy for an ATS to parse.

Tech and non-tech roles both belong here. A marketing, support, or operations CV still uses the same single-column structure. Change the proof, not the format.

## Workflow

1. Fetch the posting or ask the user to paste it. Save to `workspace/jd-<company>.txt`.
2. Extract the role family (engineering, product, design, marketing, support, sales, ops, other), seniority, location limits, and must-haves.
3. Screen apply / stretch / skip against the profile. Curated does not mean automatic fit.
4. Tailor `templates/remotive-cv.md` into `workspace/`:
   - Target length: one page for most roles; two pages only if the user has 10+ years of relevant work.
   - Summary: three lines maximum.
   - Experience: reverse chronological, 3 bullets on the latest role, 2 on older relevant roles.
   - Skills: one plain line or a short list, JD-aligned, defendable only.
   - Education: degree, school, year — only if the user provided them.
5. Run the ATS reshaper, then:

   ```bash
   python3 scripts/ats_score.py workspace/<cv>.md workspace/jd-<company>.txt
   ```

6. If the posting asks for a note, draft 100–160 words. If it does not, still prepare a short note the user can paste. Mark it DRAFT.
7. Suggest a tracker row as `Saved`.
8. Ask the user to review before they apply on Remotive.

## Concision rules

- Cut objectives, hobbies, and “references available on request”.
- Cut tools that do not help this JD and are not core to the user’s identity.
- Prefer the JD’s job title wording in the summary only when it matches the user’s real level. Do not retitle a mid-level engineer as Staff.
- Keep dates in a consistent `YYYY-MM` form taken from the source CV.
- Non-tech bullets still follow XYZ when the user has a result: action, scope, result.

## Non-tech proof examples

Use the user’s facts. These are shapes, not claims to copy:

- Support: channel, volume, and what “resolved” meant in their job.
- Marketing: channel, audience, and the result they measured.
- Ops: the process they owned and what changed after they owned it.

If the user has no metric, describe the responsibility accurately and leave the number out.

## Do not

- Pad the CV to look senior.
- Use graphics, skill bars, or a sidebar.
- Submit the application.
