# State inventory

Write it before drawing anything. One table per screen. Take each row from the code or the spec, not from memory.

| State | When it happens (code or spec) | What seat 1 sees | What seat 2 sees | Words needed |
|---|---|---|---|---|

## States every screen should consider

- **Empty:** first use, and after everything was removed. Give a first step, not an illustration alone.
- **Loading:** first load and refresh. Avoid layout jumps.
- **Error:** inline where it happened, with a next action.
- **Partial:** some data loaded, some failed.
- **Full and overflowing:** long names, many rows, large numbers.
- **Waiting on a person:** an action held for approval.
- **Done on its own:** an automated action that already happened, with who allowed it.
- **Limit reached:** usage limit, quota or plan cap. What keeps working and when it resets.
- **Offline or away:** a user, a device or an integration not connected.
- **Permission denied:** the user can see the screen but not the action.
- **Trial or preview:** a feature on trial, or counted but not yet enforced.

## Worked example (fictional): a team project screen

| State | When | Admin sees | Viewer sees | Words |
|---|---|---|---|---|
| Live | Normal use | Tasks and comments, edit controls | Same, read only | none |
| Empty | New project | A first-step line and "add a task" | "Nothing here yet" | `[WORDS]` |
| Approval waiting | A change is held for review | A review card above the list | A line saying it is waiting | `[WORDS]` |
| Plan limit reached | Project count at the plan cap | What keeps working, how to raise the cap | Nothing changes | `[WORDS]` |
| File statuses | Upload flow | uploading, stored, processing, ready, failed | ready files only | per status |
| Loading, error, empty | Always | Spinner, inline error, one line with a first step | same | `[WORDS]` |
