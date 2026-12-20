# Guardrails

The agent acted inside my real browser session, on real job sites, under my name. The guardrails below were written into the playbook the agent read on every run. They split every action into three groups.

## 1. Never, under any instruction

| Action | Why it is a hard stop |
|---|---|
| Create an account or accept a site's terms | Creates a legal relationship in my name; terms can include data and biometric consent. |
| Set or type a password | Credentials stay with me or my password manager. |
| Enter an OTP, verification code or CAPTCHA | These exist to prove a human is present. Getting around them is not the agent's job. |
| Pay anything | No exceptions, including "application fees". |
| Message, email or connect with anyone | Anything that reaches another person goes out in my words, after I read it. Outreach drafts were kept unsent. |

When a job needs one of these, the agent fills in everything it safely can, stops at the exact step, and logs `needs human: <the step that is left>` with the link. The hand-back is specific ("CAPTCHA + Submit left", "upload resume and submit") so that clearing it takes me under a minute.

## 2. Only with a written, pre-approved answer

- Any form question. If the playbook has no approved answer for that question type, the job is handed back, even if the site has prefilled a value.
- Free-text answers are built only from resume facts. No invented numbers, no claims that are not on the resume.
- Compensation, notice period and authorisation questions use the exact approved values.

## 3. Always

- Log every job handled, including skips, with the reason.
- Re-read the tracker header before writing (columns move).
- Decline optional marketing and messaging consent; untick default "follow this company" boxes.
- Check identity details, such as which profile URL is mine, against the playbook rather than search results.
- Stop and log `paused` on rate limits instead of retrying aggressively.

## Judgement calls are hand-backs too

Some jobs pass every rule but still need a decision only I can make: a role that would be a clear step down in pay or level, or a posting with an eligibility restriction. These are logged `held for human: <reason>`, not skipped and not applied to.

## Research sessions

Separate research sessions (finding leads, checking which companies use which applicant-tracking systems, drafting LinkedIn updates and outreach) worked under a stricter rule, stated at the top of each: research only, nothing sent.
