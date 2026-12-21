# ATS CV reshaper — 7 steps

Use this skill whenever the user pastes a job description, asks to reshape a CV, asks for an ATS score, or any platform skill tells you to tailor a CV.

This is the universal playbook. Platform skills decide tone and template. This skill decides how the CV is rewritten.

## Inputs

- Source CV or `workspace/profile.md` — the only allowed facts
- Job description text — fetched or pasted, saved under `workspace/`
- Platform template, if the board is known

If the source CV is missing, stop and ask. Do not draft a CV from the job description.

## The 7 steps

### 1. Extract JD keywords

Read the JD and list:

- Must-have skills and tools
- Nice-to-haves
- Seniority and scope words (`own`, `mentor`, `on-call`)
- Domain nouns (`billing`, `B2B`, `marketplace`)
- Repeated phrases

Ignore fluff (`rockstar`, `ninja`, `fast-paced`) unless the user wants it mirrored, and even then do not stuff it.

### 2. Score the current CV

```bash
python3 scripts/ats_score.py <current-cv> <jd.txt>
```

Save the score and the missing high-signal keywords. This baseline is part of the delivery.

### 3. Classify every missing keyword

| Class | Meaning | Action |
| --- | --- | --- |
| Defendable | User has done this; the CV just omits the JD’s word | Add the word inside a true bullet |
| Adjacent | User did related work | Describe the related work accurately; do not upgrade it |
| Missing | User has not done this | Leave it off the CV; list it as a gap |

Ask the user when the class is unclear.

### 4. Rewrite bullets with XYZ

XYZ formula:

```text
Accomplished X, as measured by Y, by doing Z.
```

Rules:

- X is the outcome, Y is the measure, Z is the method.
- Y must come from the user. If there is no measure, write `Accomplished X by doing Z` and ask whether a real measure exists.
- Start with a plain verb: Built, Shipped, Cut, Wrote, Led, Migrated.
- One idea per bullet. 1–2 lines.
- Prefer the JD’s noun when it names the same work the user did.

### 5. Rebuild the CV in ATS order

Use this order unless the platform template says otherwise:

1. Name and contact line
2. Summary (3 lines, role-targeted, factual)
3. Skills (defendable, JD-first)
4. Experience (reverse chronological)
5. Projects, only if they help this JD
6. Education

Formatting:

- Single column Markdown
- Standard headings
- No tables, columns, text boxes, icons, or images
- No keyword list hidden in white text or repeated blocks
- Dates consistent with the source CV

Write the result to `workspace/`, never over the only copy of the user’s original CV.

### 6. Gap-check

Re-run `ats_score.py` on the tailored CV. Then read the CV as a skeptical interviewer:

- Can the user explain every tool on the Skills line?
- Does every date match the source?
- Did any metric appear that the user did not supply?
- Are must-have gaps listed honestly?
- Is the CV still true if the company asks for a reference story behind each bullet?

If a bullet fails, rewrite or delete it. A lower honest score beats a higher false one.

### 7. Export and hand back

If the user wants a file:

```bash
python3 scripts/export_cv.py workspace/<tailored>.md -o workspace/<tailored>.html
```

Tell them to open the HTML and Print → Save as PDF, with browser headers and footers off.

Hand back:

- Baseline score and new score
- Keywords added, and the source bullet that justifies each one
- Gaps left open
- The tailored CV path
- A reminder that the user submits

## Scoring notes

`ats_score.py` measures keyword overlap. It is a drafting aid, not a hiring decision and not a guarantee that a vendor ATS will return the same number. Use it to find omissions. Do not chase 100.

## Do not

- Invent Y to complete the XYZ formula.
- Copy JD sentences into the CV as if they were the user’s experience.
- Overwrite `templates/` with a personal CV.
- Submit the application.
