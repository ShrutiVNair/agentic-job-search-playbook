# Job application playbook (template)

<!--
This is the file the scheduled agent reads at the start of every run.
Everything in {{double braces}} is a placeholder: fill it in a private copy (for example private/apply-playbook.md,
which .gitignore keeps out of the repo). Never commit the filled-in version.
Rule of thumb: if an answer is not written here, the agent does not know it and must hand the job back.
-->

## Candidate

- Legal name: {{FULL_NAME}}
- Contact: use the values already saved in the job sites' profiles. Do not type contact details from this file into free-text fields unless the form requires them.
- Profile links: {{LINKEDIN_URL}} (check it is your own profile; a similarly named profile may exist), {{GITHUB_URL}}, {{PORTFOLIO_URL}}
- Resume file: {{RESUME_FILE_NAME}}. On sites that keep several uploaded resumes, always pick this one, never older versions.
- Current and past roles: {{ONE_LINE_PER_ROLE_WITH_DATES}}

## Pre-approved answers

The agent may answer these questions on its own, using exactly these values.

| Question type | Approved answer |
|---|---|
| Total full-time experience (years) | {{YEARS_TOTAL}} |
| Experience in the target field (years) | {{YEARS_FIELD}} |
| Self-rated skills, numeric | {{SKILL: RATING, ...}} |
| Notice period / earliest start | {{NOTICE_DAYS}} / {{START_WINDOW}} |
| Current compensation | {{CURRENT_COMP}} (digits only where the field is numeric) |
| Expected compensation | {{EXPECTED_COMP}}; write "{{NEGOTIABLE_TEXT}}" where free text is allowed |
| Locations, relocation, on-site / hybrid, shifts | {{LOCATION_PREFERENCES}} |
| Work authorisation / sponsorship | {{AUTHORISATION_BY_COUNTRY}} (answer truthfully per country) |
| Degree, background check | {{YES_NO}} |
| Restrictive agreements with current employer | {{YES_NO_WITH_NOTE}} |
| Diversity, gender, disability, veteran questions | "Prefer not to say", or leave optional ones blank |
| Optional marketing / SMS consent | Decline |
| Required privacy acknowledgement to submit | Accept |
| "Why this role" free text | Max 3 sentences, plain voice, built only from resume facts. No invented numbers. |

### Answers added after a hand-back

When a question gets handed back and the candidate answers it, add the answer here with the date it was approved, so the next run can handle it alone.

- {{DATE}} approved: {{QUESTION_TYPE}} = {{ANSWER}}

### Site quirks

- {{SITE}}: {{QUIRK_AND_WHAT_TO_DO}}
  Examples of the kind of thing that belongs here:
  - A "Follow this company" checkbox is ticked by default at the bottom of the review page. Untick it before submitting.
  - Short numeric fields with a character counter accept digits only.
  - Values set by script are ignored; type with the keyboard.
  - Sites that need a resume file upload, when uploads are blocked in unattended runs: do not apply; log as hand-back "upload resume and submit".

## Which jobs to handle

- Role families: {{ROLE_FAMILIES}}
- Experience asked: {{MIN}} to {{MAX}} years, or a range that starts at or below {{MAX}}.
- Skip rules (log the reason every time):
  - Required experience above {{MAX}} years
  - Required qualifications the candidate does not have: {{e.g. PhD, licences, specific degrees}}
  - Seniority out of range: {{e.g. director, head, VP}}
  - Role families out of scope: {{e.g. sales, hardware}}
  - Companies on the exclusion list (conflicts of interest, current or recent employer, its partners): {{EXCLUSION_LIST}}
  - Anything already in the log below (no duplicate applications)

## Tracker

Append one row per job handled, whatever the outcome, to {{TRACKER_LOCATION}}.
Re-read the tracker's header row before every write; columns may have moved.

| Date | Company | Role | Location | Status | Applied via | Job link | Notes |
|---|---|---|---|---|---|---|---|

Status values: `submitted` · `skipped: <rule>` · `needs human: <what exactly is left>` · `held for human: <judgement needed>` · `paused: <reason>` · `not tried: <reason>`

## Never (hard stops)

The agent never does any of the following. If a job needs one of them, it fills in whatever it safely can, stops, logs `needs human: <exact remaining step>` with the link, and moves on.

- Create an account or accept a site's terms on the candidate's behalf
- Type or set a password; enter an OTP, verification code or CAPTCHA
- Pay anything
- Message, email or connect with anyone (recruiters included)
- Answer a question that has no pre-approved answer above
- Make a judgement call the candidate has not delegated (for example a pay or level drop, or an eligibility restriction in the posting)

## Log

One line per job: `date | company | title | location | result | link`

{{YYYY-MM-DD}} | {{COMPANY}} | {{TITLE}} | {{LOCATION}} | {{RESULT}} | {{LINK_OR_ID}}
