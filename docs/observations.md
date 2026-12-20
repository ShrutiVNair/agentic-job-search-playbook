# Observations from three days of runs

Period: 18 to 20 December 2026. Source: the agent's own log in my private playbook, summarised with `tools/summarise_log.py`. Only aggregate counts are shown; company names, roles, links and every personal value stay private.

A log entry is one line. Most lines are one job posting; a few group several postings from the same company or skipped for the same reason, so these are counts of entries, not of exact applications. Three further lines were free-text notes and are not counted.

## Outcomes

| Outcome | Entries | Share |
|---|---:|---:|
| Submitted by the agent | 98 | 53% |
| Skipped by a written rule (experience, qualifications, exclusion list, duplicates) | 33 | 18% |
| Handed back to me (`needs human` / `held for human`) | 32 | 17% |
| Done by me directly (sign-ins, submissions the agent could not make) | 4 | 2% |
| Other: research results, no fitting roles on a board, paused on rate limits, not tried | 19 | 10% |
| **Total** | **186** | |

Entries per day: 27, 136, 23.

## Why jobs were handed back

| Reason | Entries |
|---|---:|
| Account creation or sign-in needed (applicant-tracking accounts, "continue with Google" pop-ups that only open on a human click) | 11 |
| A form question with no pre-approved answer | 7 |
| File upload, work sample or recorded intro needed | 7 |
| CAPTCHA or bot check at the final step | 4 |
| Judgement call (clear pay or level drop, eligibility restriction in the posting) | 2 |
| External form outside the application flow | 1 |
| **Total** | **32** |

Every hand-back was either a guardrail step, a missing approved answer, or a decision reserved for me.

## Patterns worth noting

- **Hand-backs train the playbook.** Four of the seven "no approved answer" hand-backs came from the same few question types (work-week length, a drug test, self-rated skills). I answered them once, they were added to the playbook as dated approved answers the same day, so later runs could handle them without me.
- **The agent stops at the last step, not the first.** For CAPTCHA hand-backs the form was already filled; the log says exactly what is left ("CAPTCHA + Submit left"), so clearing one was quick.
- **Site defaults are not neutral.** One large job site ticks "follow this company" by default at the bottom of the review page. That went into the playbook as a site quirk the agent must undo before submitting.
- **Rate limits are a stop signal.** When a job board started returning rate-limit errors, the agent logged `paused` and moved on rather than retrying.
- **Identity is a written fact, not a search result.** A similarly named person's profile exists on one network; the playbook names the correct profile URL explicitly.
- **Mistakes were logged as well.** One entry records a form tab reused by mistake and re-filled. Having the log meant it was caught.
