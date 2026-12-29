# User flows

Map the flow before the state inventory. A flow shows every way in, the happy path, every error branch and where the
flow ends. Read the steps from the spec or the code, not from memory.

## Flow table

| # | Step | Screen | Decision or input | Error branch | Exit |
|---|---|---|---|---|---|
| 1 | `<what the user does>` | `<screen>` | `<choice the user or system makes>` | `<what can fail and where it goes>` | `<where the flow can end here>` |

Rules:
- List every entry point first: a link in an email, a deep link, the main menu, a notification, a search result.
- One row per step on the happy path. Each error branch gets its own row and says where the user lands.
- Every row has an exit or a next row. A row with neither is a dead end and a defect.
- Mark steps that differ by role. Draw them later, side by side.

## Mermaid template

```mermaid
flowchart TD
  E1[Entry: email link] --> S1
  E2[Entry: main menu] --> S1
  S1[Screen: form] -->|valid| S2[Screen: review]
  S1 -->|invalid field| S1e[Inline error on the field] --> S1
  S2 -->|confirm| S3[Screen: done, with next step]
  S2 -->|network fails| S2e[Error with retry, input kept] --> S2
  S2 -->|cancel| X1[Exit: back to where they came from]
  S3 --> X2[Exit: home]
```

## Checks before moving on

- [ ] Every entry point is on the chart.
- [ ] Every error branch keeps the user's input and offers a next action.
- [ ] Cancel and back go somewhere sensible.
- [ ] The end of the flow tells the user what happened and what to do next.
- [ ] Each screen in the flow has a row in the state inventory.
