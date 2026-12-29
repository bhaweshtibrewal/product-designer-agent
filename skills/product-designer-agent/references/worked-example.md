# Worked example: Company A's invite-a-teammate flow

Invented company, invented content. Company A makes a project tracker. The brief: "Let an admin invite a teammate.
Done when an invited person can join and lands in the right project."

## 1. Flow table

| # | Step | Screen | Decision or input | Error branch | Exit |
|---|---|---|---|---|---|
| 1 | Open invite | Project header | Admin only | Member sees no button | none |
| 2 | Enter email and role | Invite dialog | Role: member or viewer | Invalid email: inline error, input kept | Cancel: back to project |
| 3 | Send | Invite dialog | none | Already a member: line with a link to them | none |
| 4 | Invited person opens link | Join page | Has account or not | Link expired: page with "ask for a new link" | none |
| 5 | Joins | Project home | none | none | Project home with a one-line welcome |

Entry points: project header button, empty team list, settings > people.

## 2. State inventory (join page)

| State | When | Invited person sees | Words |
|---|---|---|---|
| Valid link, no account | First visit | Who invited them, the project, one sign-up button | `[WORDS]` |
| Valid link, signed in | Has an account | Join button | `[WORDS]` |
| Expired | Link older than 7 days | What happened and who to ask | `[WORDS]` |
| Already joined | Second click | Straight to the project | none |

## 3. Options

Two options for the invite dialog: A (dialog over the project) and B (a side panel that keeps the team list visible).
Captured at 1440 and 390 px in light and dark:

```
npx playwright screenshot --viewport-size=390,844 --color-scheme=dark http://localhost:3000/harness/invite-b shots/invite-b-390-dark.png
```

Cost line under A: reuses the existing dialog. Lost by not picking B: no view of who is already on the team. The
options go to `design-lead-agent` as a decision page. The decider picks B.

## 4. Usability test

Five users, three tasks. Two of five looked for invite under settings first. Finding: add the entry point there too
(already in the flow table). One user missed the role picker. Note only.

## Hand-back

- Flow table and chart, the join page inventory and the picked option B with pictures.
- Three `[WORDS]` gaps to `ux-writer-agent`.
- Hand-off notes to `ui-engineer-agent`; expired and already-joined states to `qa-lead-agent` for tests.
