# We Work Remotely — screening and cover letters

Use this skill when the user pastes a URL on `https://weworkremotely.com/`, asks to hunt on We Work Remotely, or needs a cover letter for a remote tech, support, marketing, sales, or operations role.

Board: [https://weworkremotely.com/](https://weworkremotely.com/)

## Read first

- `AGENTS.md`
- `workspace/profile.md` and the user’s CV
- `templates/weworkremotely-cv.md`
- `skills/ats-cv-reshaper/SKILL.md`
- `docs/PLATFORMS.md` (We Work Remotely section)

## Screen before you write

We Work Remotely mixes senior engineering with support, marketing, sales, and operations. The category on the post decides the CV emphasis.

Check and record:

- Category and seniority
- Whether “remote” is worldwide or limited to listed countries
- Required timezone or working hours
- Employment type: full-time, contract, or freelance
- Published pay, copied as written — do not estimate a missing salary
- Must-have duties, not just the title

Fit call:

- **Apply** when the duties match work the user has done and the location rules fit.
- **Stretch** when the user has most duties and agrees the cover letter will name the gap.
- **Skip** when the post requires a country, license, language, or stack the profile does not have.

## Workflow

1. Fetch the posting or ask the user to paste it. Save the text to `workspace/jd-<company>.txt`.
2. Write a 5-line screen: category, location rule, must-haves, gaps, apply/stretch/skip.
3. Tailor `templates/weworkremotely-cv.md` into `workspace/`. Match the category:
   - **Tech:** systems, reliability, shipping cadence, stack the user has used.
   - **Support:** channels, volume, CSAT or resolution facts the user can defend, writing quality.
   - **Marketing:** campaigns, channels, and results the user owns.
   - **Sales:** pipeline, quota, or deal facts the user owns.
   - **Ops:** process, vendors, documentation, and coordination the user owns.
4. Run:

   ```bash
   python3 scripts/ats_score.py workspace/<cv>.md workspace/jd-<company>.txt
   ```

5. Draft a cover letter of 150–220 words. Structure:
   - Why this role, in one sentence tied to a listed duty.
   - Two proofs from the CV, each mapped to a duty.
   - Remote constraint: timezone, hours, or async habit the user stated.
   - Close with a portfolio or profile link the user provided.
6. Mark the letter DRAFT. Suggest a tracker row as `Saved`.
7. Ask the user to confirm before they apply on We Work Remotely.

## Cover letter rules

- Address the hiring team if no name is published. Do not guess a founder’s name.
- Quote the duty in plain language. Do not paste the whole JD.
- One page maximum. No “I am writing to express my interest” opener.
- If pay is unpublished, do not invent a number in the letter. Ask the user what they want to state, or leave pay out.

## CV rules

- Single column, standard headings.
- Put the category-relevant proof in the top third.
- Keep support and ops CVs concrete: tools, queues, SLAs, and volumes only when the user supplied them.
- Drop unrelated side projects that push the CV past two pages.

## Do not

- Apply a software-engineering CV unchanged to a support or marketing post.
- Claim metrics the user cannot source.
- Submit the form or email the company.
