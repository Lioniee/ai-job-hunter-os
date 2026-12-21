# Remote job boards

Deep-dive notes for the five boards this repo is built around, plus a short list of other boards worth checking. Hiring speed and pay ranges move. Treat the ranges below as orientation, then trust the live posting.

Direct URLs:

- Himalayas — https://himalayas.app/jobs
- We Work Remotely — https://weworkremotely.com/
- Remote OK — https://remoteok.com/
- Remotive — https://remotive.com/
- Wellfound — https://wellfound.com/jobs

## Comparison

| Board | Best for | Salary transparency | Typical hiring speed | Application style |
| --- | --- | --- | --- | --- |
| Himalayas | Async remote roles that state timezone and overlap | Often shows salary or a range on the listing | Days to a few weeks; many companies reply in writing | Profile + tailored CV; overlap hours matter |
| We Work Remotely | Remote tech, customer support, marketing, sales, ops | Mixed; some posts publish a range, many do not | Often 1–3 weeks for a first reply | CV + a short cover letter aimed at the listed duties |
| Remote OK | Specialist and senior tech, design, and growth roles | Frequently shows salary or an hourly band | Fast screens when the tags match; noisy otherwise | Tag match + a CV that proves rate-justifying outcomes |
| Remotive | Curated tech and non-tech remote roles | Mixed; curated posts are usually specific about scope | Moderate; quality of fit beats volume | Concise ATS CV; no fluff |
| Wellfound | Startup roles, early teams, founder-led hiring | Often shows salary and equity bands | Can be fast if a founder replies; otherwise uneven | 1-page CV + a direct note to the founder or hiring lead |

## Himalayas

**URL:** https://himalayas.app/jobs

**Best roles:** Engineering, product, design, marketing, and operations roles that are actually remote, often with a stated timezone window.

**Salary transparency:** Stronger than many boards. Still confirm whether the number is annual salary, contractor rate, or location-adjusted.

**Hiring speed:** Companies that hire async often reply by email. Silence after two weeks is common; one polite follow-up is enough.

**Application tips:**

- Put your timezone and the overlap you can cover near the top of the CV.
- Mirror the posting’s async habits: written updates, documentation, recorded demos.
- Do not claim “available 24/7”. State real hours.
- Use `skills/himalayas/SKILL.md` and `templates/himalayas-cv.md`.

## We Work Remotely

**URL:** https://weworkremotely.com/

**Best roles:** Remote programming, design, customer support, marketing, sales, and business roles. The board is broad, so screen hard.

**Salary transparency:** Uneven. If the post omits pay, note that in the tracker instead of guessing a number.

**Hiring speed:** Larger employers may use an ATS and take longer. Smaller teams often reply faster when the cover letter answers the actual duties.

**Application tips:**

- Read the category. A support role and a staff-engineering role need different CVs.
- Cover letters should be short and specific: the duty, your proof, the remote constraint.
- Watch for posts that are remote-in-name but require a country or a narrow timezone.
- Use `skills/we-work-remotely/SKILL.md` and `templates/weworkremotely-cv.md`.

## Remote OK

**URL:** https://remoteok.com/

**Best roles:** Specialist tech, product, design, and growth roles. Many posts are aimed at experienced contractors and senior ICs. Hourly specialist work in the rough band of $50–$250/hr shows up, and so do full-time salaries. The band is not a promise.

**Salary transparency:** Often better than general boards. Tags and pay fields are part of how candidates scan.

**Hiring speed:** A tight tag match can get a fast look. A generic CV gets lost in volume.

**Application tips:**

- Match the posting’s tags with skills you can defend.
- Lead with outcomes that justify the rate: scope, reliability, revenue, latency, retention — only if those numbers are yours.
- Skip roles whose must-have stack is not on your CV.
- Use `skills/remote-ok/SKILL.md` and `templates/remoteok-cv.md`.

## Remotive

**URL:** https://remotive.com/

**Best roles:** Curated remote jobs across tech and non-tech, including marketing, customer support, and operations alongside engineering.

**Salary transparency:** Mixed. The useful signal is usually the scope and the seniority, not a guessed market rate.

**Hiring speed:** Moderate. Remotive’s curation helps, and a concise CV still has to pass an ATS or a human skim.

**Application tips:**

- Keep the CV short. One page for most non-executive roles.
- Use the JD’s nouns in bullets you can defend.
- Non-tech roles still need ATS-clean formatting.
- Use `skills/remotive/SKILL.md` and `templates/remotive-cv.md`.

## Wellfound

**URL:** https://wellfound.com/jobs

**Best roles:** Startup engineering, product, design, growth, and founding-team roles. Equity is common and is not cash.

**Salary transparency:** Many listings show salary and equity. Read both. A wide equity range is not compensation you can spend.

**Hiring speed:** Founder-led loops can move in days. Some startups go quiet after the first note.

**Application tips:**

- One page. Show what you built, the stage you have worked in, and the proof.
- A direct note to the founder beats a generic cover letter. Keep it under ~120 words.
- Do not inflate titles to “founding” unless that was the job.
- Use `skills/wellfound/SKILL.md` and `templates/wellfound-startup-cv.md`.

## How to choose a board for a hunt

1. If the role must overlap a specific timezone, start with Himalayas and confirm the window on the post.
2. If you want volume across support, marketing, and tech, scan We Work Remotely and Remotive, then filter hard.
3. If you are a specialist pricing by outcome or rate, scan Remote OK tags before you rewrite the CV.
4. If you want early-stage ownership, scan Wellfound and prepare a founder note.
5. Run the same JD through `scripts/ats_score.py` no matter which board sourced it.

## Bonus boards

These are useful and are outside the five core skills. Apply the universal ATS reshaper, and still confirm before you submit.

| Board | URL | Notes |
| --- | --- | --- |
| Working Nomads | https://www.workingnomads.com/jobs | Remote listings across several functions |
| Remote.co | https://remote.co/remote-jobs/ | Remote job listings and company pages |
| Jobspresso | https://jobspresso.co/ | Curated remote roles |
| JustRemote | https://justremote.co/ | Remote jobs with filters |
| Working from home category pages on LinkedIn | https://www.linkedin.com/jobs/ | High volume; verify the role is truly remote |
| YC Work at a Startup | https://www.workatastartup.com/ | Startup roles; similar founder-pitch habits as Wellfound |
| EU Remote Jobs | https://euremotejobs.com/ | Europe-focused remote roles; check work-authorization limits |

## Application hygiene

- Save the JD text. Listings disappear.
- Record the board, URL, pay text as published, and ATS score in the tracker.
- Follow up once, then move on.
- Never pay to apply. Never send identity documents before a verified offer process.
- If a posting asks you to install unknown software or message someone off-platform immediately, stop and verify the company.
