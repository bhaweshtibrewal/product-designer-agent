# Worked example 1: from one sentence to a prototype

Invented app. The input is `assets/sample-app.json`, so you can run it.

Ines runs a plant shop and builds apps in the evening. She says: "An app that tells my helper which plant needs water." From that sentence:
the thing is a plant. It has a name, a place, a number of days between waterings, the last date and a status. The main action is
"Watered today". Two roles: owner and helper.

```text
$ python3 scripts/make_prototype.py assets/sample-app.json --out prototype.html --states states.md
prototype.html: 5 screens, 31 states, phone and desktop, light and dark. light: text on the accent is #FFFFFF (5.3:1); dark: text on the accent is #FFFFFF (5.3:1)
IS THIS TRUE? The prototype promises:
  Everybody here sees all plants.
  It is gone for everybody. You cannot bring it back.
  Your card was refused. Everything works for 7 more days.
```

Shortened: it lists nine promises. Ines looks at "All states side by side" on Phone and decides in ten minutes what would have come up in week
three:

| What she saw | Decision |
|---|---|
| The helper opens a plant and has no button (read only) | Wrong: the helper must be able to press "Watered today". Only edit and delete are for the owner |
| Delete: "You cannot bring it back" | She wants 30 days to undo. So a deleted plant needs a date in the database |
| The status "Due today" is not marked, only "Thirsty" is | Right. Yellow for everything means yellow for nothing |
| Long: a name fills two lines and the rest is cut | Fine. The full name stands on the plant's own page |
| The limit of 50 | The shop has 80 plants. The plan needs another limit before anybody pays |

Then she tests with two helpers before she builds: "It is Monday. Show me what you do first." `references/usability-test.md`.

# Worked example 2: Company A's invite-a-teammate flow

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
