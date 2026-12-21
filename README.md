# agentic-job-search-playbook

An experiment in letting a Claude Code agent apply for jobs on my behalf from a written playbook, with hard rules for when it must stop and hand the job back to me.

> This repo publishes the design: a generalised playbook template, the guardrails, the evidence-mapped resume method, aggregate results and a small log-summary script. My filled-in playbook, log, tracker, contact details, compensation and company lists are private and are not included.

## Context

December 2026, while I was looking for my next role. I work on evaluating AI agents for a living (coding-agent benchmarks and training data), so I wanted to see what happens when an agent acts for me on real websites, under my name, for three days.

## Problem

Applying for jobs is repetitive: the same twenty questions on every form, the same filters on every board. That makes it a good fit for an agent. It is also exactly the kind of work where an agent can do real damage: accept terms in your name, invent an answer, message a recruiter, or apply to a company you have a conflict with. The question was not "can it fill forms?" but "can it be trusted to know when to stop?"

## What I built / my role

I designed the playbook, the rules and the tracker; Claude Code agents did the browsing and form-filling (AI-assisted). Specifically:

- **A playbook the agent reads on every run** ([template](templates/apply-playbook.template.md)): candidate facts, a table of pre-approved answers, role and experience filters, skip rules, an exclusion list, site quirks, the tracker schema and an append-only log.
- **Guardrails** ([docs/guardrails.md](docs/guardrails.md)): the agent never creates accounts, enters passwords, OTPs or CAPTCHAs, pays, or messages anyone. Any job that needs one of these, or a question without an approved answer, is logged as a hand-back with the exact remaining step.
- **A scheduled run**: an hourly scheduled task worked through job boards and logged every posting it handled (including skips, with the reason) to the playbook log and a tracker sheet.
- **Side workstreams, research only**: lead research, an [evidence-mapped resume](docs/evidence-mapped-resume.md) rewrite in which every new claim is tied to a dated source, LinkedIn update drafts and outreach drafts held unsent.
- **A log summariser** ([tools/summarise_log.py](tools/summarise_log.py)): turns the log into aggregate counts without printing any company, role or link.

## Architecture

```mermaid
flowchart TD
  PB[Playbook<br/>approved answers, filters,<br/>skip rules, guardrails] --> A[Scheduled Claude Code run]
  A --> J{For each posting}
  J -->|fails a filter or on exclusion list| S[Log: skipped + rule]
  J -->|every question has an approved answer<br/>and no guardrail step| F[Fill and submit]
  J -->|account, password, OTP, CAPTCHA,<br/>payment, message, unapproved question,<br/>judgement call| H[Fill what is safe, stop,<br/>log: needs human + exact step]
  F --> L[(Log + tracker sheet)]
  S --> L
  H --> L
  L --> ME[Me: clear hand-backs]
  ME -->|new answer approved| PB
```

The loop back from me to the playbook is the important part: a question answered once becomes a dated, pre-approved answer, and the next run handles it alone.

## Stack

Claude Code (scheduled and interactive sessions, browser control), Markdown playbook, Google Sheets tracker, Python 3 standard library for the summary script.

## Results

Three days of runs, 18 to 20 December 2026; 186 log entries (aggregate only, details in [docs/observations.md](docs/observations.md)):

| Outcome | Entries |
|---|---:|
| Submitted by the agent | 98 |
| Skipped by a written rule | 33 |
| Handed back to me | 32 |
| Done by me directly | 4 |
| Other (research, no fit, paused, not tried) | 19 |

Of the 32 hand-backs: 11 needed an account or sign-in, 7 a question with no approved answer, 7 a file upload or work sample, 4 a CAPTCHA, 2 a judgement call, 1 an external form.

## What it taught me about agent autonomy

- **Autonomy is a property of the instructions, not the model.** The agent was as autonomous as the playbook was complete. Every gap in the written answers showed up as a hand-back, which is the behaviour I wanted.
- **The stop rules matter more than the skills.** Filling forms was easy. What made the run safe to leave unattended was a short, absolute list of things it must never do, and a log format that made each stop cheap for me to clear.
- **A good hand-back is specific.** "Needs human" is useless; "form filled, CAPTCHA + Submit left, link" takes seconds. Designing the hand-back message is as much work as designing the happy path.
- **Hand-backs are training data for the playbook.** Repeated questions became approved answers within the day. Over time, the hand-back rate measures how complete the instructions are.
- **The web is built to need a human at the points that matter**: account creation, sign-in pop-ups, CAPTCHAs, terms. An agent that respects those points ends up doing the boring 80% and leaving the 20% that carries consequences. That is a reasonable division of labour.
- **Logs make agents auditable.** Logging every posting, including skips and mistakes, is what let me trust the counts above, and catch the one time a form tab was reused by mistake.

## Repo layout

```
README.md
templates/apply-playbook.template.md   playbook template with placeholders
docs/guardrails.md                     never / only-if-approved / always rules
docs/evidence-mapped-resume.md         method + empty evidence-table template
docs/observations.md                   aggregate results and patterns
tools/summarise_log.py                 aggregate counts from a playbook log
examples/sample-log.md                 SYNTHETIC log to try the script on
```

## How to run

```bash
python3 tools/summarise_log.py examples/sample-log.md
# against your own private copy (kept out of git by .gitignore):
python3 tools/summarise_log.py private/apply-playbook.md --human-label "human"
```

To use the playbook: copy `templates/apply-playbook.template.md` to `private/apply-playbook.md`, fill in the placeholders, and point your agent at it at the start of every run. Keep the filled-in copy out of version control.

## License

MIT (code and templates). See `LICENSE`.

---

By [Shruti Vinod Nair](https://github.com/ShrutiVNair) · Portfolio: [shrutivnair.vercel.app](https://shrutivnair.vercel.app) · [LinkedIn](https://www.linkedin.com/in/shrutivnair/)
