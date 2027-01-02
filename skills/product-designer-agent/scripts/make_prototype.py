#!/usr/bin/env python3
"""A clickable first prototype of an app, with every state, from one small file.

  make_prototype.py app.json --out prototype.html [--states states.md]

app.json says what the app is about: its name, one thing people keep in it, the fields of that thing, a few rows, the main action and
three colours. See assets/sample-app.json. The result is one HTML file: three screens (list, one thing, form) with 22 states, phone and
desktop, light and dark. It works without a server and loads nothing. A People screen comes only with "people" or "roles", a Plan screen
only with "plan" (name, price, limit, next; "grace_days" if a refused card keeps the plan working). Nothing about a team or a price is
made up: up to five screens and 31 states.

The "long" states use your own fields with very long names and big numbers, because that is where a layout breaks.
Other languages: "words" in app.json replaces any text. --print-words lists them.

It does NOT decide whether the app is useful, and it is a drawing: nothing is stored and no rule is checked.
Standard library only, no network. Exit code: 0 made, 2 the file cannot be used (it says why).
"""
import argparse
import datetime
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
KIT = HERE.parent / "assets" / "app-kit.html"
TYPES = ("text", "number", "date", "status")
STATES = {
    "list": ("List", {"normal": "The usual day", "empty": "The first visit, or everything was removed", "loading": "The data is on its way",
                      "error": "The data did not come", "partial": "Some of it came, some did not", "long": "Long names, big numbers, thousands of rows",
                      "no result": "The search finds nothing", "read only": "Somebody who may look and not change"}),
    "detail": ("One {object}", {"normal": "The usual day", "saved": "Right after the main action, with a way back", "failed": "The main action did not work",
                                "delete": "Before something is lost for good", "long": "The longest content you allow", "loading": "On its way",
                                "gone": "A link to something that was deleted", "read only": "Somebody who may look and not change"}),
    "form": ("Add and edit", {"new": "Nothing filled in", "filled": "Editing what is there", "wrong": "Something is missing or impossible",
                              "saving": "Sent, no answer yet", "failed": "No answer, and nothing typed is lost", "long": "The longest content you allow"}),
    "people": ("People", {"normal": "The usual day", "alone": "Nobody invited yet", "sent": "The invitation is out", "already in": "This person is a member",
                          "read only": "Somebody who may not invite"}),
    "plan": ("Plan", {"normal": "Below the limit", "limit": "The limit is reached", "payment failed": "The card was refused", "cancel": "Before the plan ends"}),
}
WORDS = {
    "listTitle": "{Objects}", "count": "{count} {objects}", "add": "Add {a_object}", "search": "Search {objects}", "emptyTitle": "Your first {object}",
    "emptyText": "Add one and it shows up here. It takes less than a minute.", "loading": "Loading", "loadFailed": "Your {objects} did not load. Nothing is lost.",
    "again": "Try again", "partial": "Some {objects} did not load.", "readOnly": "You can look at this. The owner can change it.", "noResult": "No {object} matches that.",
    "noResultWord": "zebra", "clear": "Clear search", "goneTitle": "This {object} is gone", "goneText": "Somebody deleted it, or the link is old.", "toList": "See all {objects}",
    "saved": "Saved.", "undo": "Undo", "actionFailed": "That did not work. Nothing was changed.", "edit": "Edit", "remove": "Delete", "keep": "Keep it",
    "deleteTitle": "Delete {one}?", "deleteText": "It is gone for everybody. You cannot bring it back.", "cancel": "Cancel", "save": "Save", "saving": "Saving",
    "saveFailed": "Not saved yet. What you typed is still here.", "optional": "optional", "needed": "{field} is missing.", "positive": "{field} must be a number above 0.",
    "people": "People", "peopleText": "Everybody here sees all {objects}.", "email": "Email of the person", "invite": "Send invitation", "sent": "Invitation sent to {mail}.",
    "already": "This person is already here.", "waiting": "Invited, not here yet", "askOwner": "Ask the owner to invite somebody.",
    "plan": "Plan", "planText": "{plan}. Next payment on {date}.", "used": "{used} of {limit} {objects} used", "limitKeeps": "At the limit you keep everything. You only cannot add more.",
    "limitText": "You have all {limit} {objects} of this plan. Everything keeps working. Upgrade or delete one to add another.", "upgrade": "Upgrade",
    "payFailed": "Your card was refused. Change the card to keep this plan.", "card": "Change card", "cancelPlan": "Cancel plan", "cancelTitle": "Cancel the plan?",
    "cancelText": "It runs until {date}. After that you can look at everything and change nothing.",
}

# sentences that promise something: the owner says if they are true
PROMISES = ["emptyText", "peopleText", "loadFailed", "deleteText", "saveFailed", "limitKeeps", "limitText", "payFailed", "cancelText"]
SCREEN_OF = {"peopleText": "people", "limitKeeps": "plan", "limitText": "plan", "payFailed": "plan", "cancelText": "plan"}


def die(message):
    print("make_prototype: " + message, file=sys.stderr)
    sys.exit(2)


def luminance(h):
    lin = [(c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4) for c in (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))]
    return .2126 * lin[0] + .7152 * lin[1] + .0722 * lin[2]


def contrast(a, b):
    x, y = sorted((luminance(a), luminance(b)), reverse=True)
    return (x + .05) / (y + .05)


def mix(a, b, share):
    return "#" + "".join(f"{round(int(a[i:i + 2], 16) * (1 - share) + int(b[i:i + 2], 16) * share):02X}" for i in (1, 3, 5))


def readable(colour, grounds, need=4.5):
    """The colour, or the nearest darker or lighter one that can be read on every ground."""
    for step in range(21):
        for end in ("#000000", "#FFFFFF"):
            c = mix(colour, end, step / 20)
            if all(contrast(c, g) >= need for g in grounds):
                return c
    return "#000000" if luminance(grounds[0]) > .18 else "#FFFFFF"


def tokens(bg, ink, accent):
    """The colours of one theme. Every pair that carries text has a contrast of 4.5:1 or more, borders of controls 3:1."""
    fill, bad = mix(bg, ink, .07), "#C62828"
    badbg, warnbg = mix(bg, bad, .12), mix(bg, "#E09B00", .2)
    t = {"bg": bg, "ink": ink, "fill": fill, "line": mix(bg, ink, .14), "line2": readable(mix(bg, ink, .45), [bg], 3), "soft": readable(mix(ink, bg, .3), [bg, fill]),
         "accent": accent if contrast(accent, bg) >= 1.5 else ink, "bad": bad, "onbad": "#FFFFFF", "badbg": badbg, "badtext": readable(bad, [bg, badbg]),
         "warnbg": warnbg, "warn": readable("#8A5A00", [warnbg])}
    t["on"] = max(("#FFFFFF", "#000000", ink, bg), key=lambda c: (contrast(c, t["accent"]) >= 4.5, c == "#FFFFFF", contrast(c, t["accent"])))
    t["focus"] = readable(t["accent"], [bg], 3)
    return t


def load(path):
    try:
        app = json.loads(Path(path).read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeDecodeError) as exc:
        die(f"cannot read {path} ({type(exc).__name__})")
    except ValueError as exc:
        die(f"{path} is not valid JSON: {exc}")
    if not isinstance(app, dict):
        die(f"{path} must hold one object. Copy assets/sample-app.json and change it")
    for key in ("name", "object", "objects", "action"):
        if not isinstance(app.get(key), str) or not app[key].strip():
            die(f"'{key}' is missing or empty")
    fields = app.get("fields")
    if not isinstance(fields, list) or not 2 <= len(fields) <= 8:
        die("'fields' needs 2 to 8 fields. More than 8 on one screen is a second screen")
    for f in fields:
        if not isinstance(f, dict) or not str(f.get("name") or "").strip():
            die("a field has no name")
        f["type"] = f.get("type", "text")
        if f["type"] not in TYPES:
            die(f"field '{f['name']}': type '{f['type']}' is not one of {', '.join(TYPES)}")
        if f["type"] == "status" and not (isinstance(f.get("values"), list) and f["values"]):
            die(f"field '{f['name']}': a status needs 'values'")
    if fields[0]["type"] != "text":
        die("the first field must be the name of the thing, a text")
    rows = app.get("rows")
    if not isinstance(rows, list) or not rows:
        die("'rows' is empty. Give at least one real-looking row, better four")
    for n, row in enumerate(rows, 1):
        if not isinstance(row, list) or len(row) != len(fields):
            die(f"row {n} needs {len(fields)} values, one for each field")
        for f, v in zip(fields, row):
            if f["type"] == "status" and v not in f["values"]:
                die(f"row {n}: '{v}' is not a value of '{f['name']}'")
            if f["type"] == "date" and v and not is_date(v):
                die(f"row {n}: '{v}' is not a date like 2026-12-31")
    roles = app.get("roles")
    if roles is not None and not (isinstance(roles, list) and roles and all(isinstance(r, str) and r.strip() for r in roles)):
        die("'roles' must be a list of names, such as [\"Owner\", \"Helper\"]")
    plan = app.get("plan")
    if plan is not None:
        if not isinstance(plan, dict) or not {"name", "price", "limit", "next"} <= set(plan):
            die("'plan' needs name, price, limit and next. Leave 'plan' out if the app has no plan yet")
        for key in ("limit", "grace_days"):
            v = plan.get(key, 1)
            if not isinstance(v, int) or isinstance(v, bool) or v < 1:
                die(f"plan: '{key}' must be a whole number above 0")
    for key in ("background", "ink", "accent"):
        v = str(app.get(key, {"background": "#FFFFFF", "ink": "#17181A", "accent": "#17181A"}[key])).strip()
        v = "#" + "".join(c * 2 for c in v[1:]) if re.fullmatch(r"#[0-9A-Fa-f]{3}", v) else v
        if not re.fullmatch(r"#[0-9A-Fa-f]{6}", v):
            die(f"'{key}' must be a colour such as #14213D, not '{v}'")
        app[key] = v.upper()
    if contrast(app["ink"], app["background"]) < 7:
        die(f"ink on background has a contrast of {contrast(app['ink'], app['background']):.1f}:1. An app needs 7:1 here, because softer text is made from it")
    extra = set(app.get("words") or {}) - set(WORDS)
    if extra:
        die(f"'words' has unknown keys: {', '.join(sorted(extra))}. --print-words lists them")
    return app


def is_date(v):
    try:
        return bool(re.fullmatch(r"\d{4}-\d\d-\d\d", str(v))) and bool(datetime.date.fromisoformat(str(v)))
    except ValueError:
        return False


def fill(text, app):
    one = app["object"]
    names = {"object": one, "objects": app["objects"], "Object": one[:1].upper() + one[1:], "Objects": app["objects"][:1].upper() + app["objects"][1:],
             "a_object": ("an " if one[:1].lower() in "aeiou" else "a ") + one}
    return re.sub(r"\{(object|objects|Object|Objects|a_object)\}", lambda m: names[m.group(1)], text)


def long_rows(app):
    """The user's own fields, stretched: a long name, a word with no space, a big number, an empty field."""
    names = [f"{app['rows'][0][0]} that somebody gave the longest name they could think of, with a note at the end", "Donaudampfschifffahrtsgesellschaft" * 2, "X"]
    out = []
    for n, name in enumerate(names):
        row = [name]
        for f in app["fields"][1:]:
            row.append({"number": ["1,234,567.50", "0", ""][n], "date": ["2026-12-31", "1999-01-01", ""][n],
                        "status": max(f.get("values", [""]), key=len) if n < 2 else f.get("values", [""])[0],
                        "text": ["A sentence that goes on for longer than the field was ever meant to hold", "supercalifragilisticexpialidocious", ""][n]}[f["type"]])
        out.append(row)
    return out


def promises(app):
    return [k for k in PROMISES if SCREEN_OF.get(k, "list") in app["states"]]


def promise(key, app):
    plan = app.get("plan") or {}
    return app["words"][key].replace("{limit}", str(plan.get("limit", ""))).replace("{date}", str(plan.get("next", "")))


def prepare(app):
    team, plan = bool(app.get("people") or app.get("roles")), app.get("plan")
    base = dict(WORDS)
    if plan and plan.get("grace_days"):
        base["payFailed"] = f"Your card was refused. Everything works for {plan['grace_days']} more days."
    app["words"] = {k: fill(v, app) for k, v in {**base, **(app.get("words") or {})}.items()}
    app["states"] = {k: {"title": fill(t, app), "states": s} for k, (t, s) in STATES.items() if (k != "people" or team) and (k != "plan" or plan)}
    app["long"] = long_rows(app)
    status = next((f for f in app["fields"] if f["type"] == "status"), None)
    app["alert"] = app.get("alert") or (status["values"][-1] if status else "")
    app["roles"] = (app.get("roles") or ["Owner", "Member"])[:4]
    if len(app["roles"]) < 2:
        app["roles"].append("Member")
    app["people"] = app.get("people") or ([] if not team else [{"name": "You", "mail": "you at example.com", "role": app["roles"][0]}, {"name": "Robin", "mail": "robin at example.com", "role": app["roles"][1]}])
    if team and len(app["people"]) < 2 or not all(isinstance(p, dict) and {"name", "mail", "role"} <= set(p) for p in app["people"]):
        die("'people' needs two or more, each with name, mail and role")
    app["invite"] = app.get("invite") or ("kim at example.com" if team else "")
    return app


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("app", nargs="?")
    ap.add_argument("--out")
    ap.add_argument("--states")
    ap.add_argument("--print-words", action="store_true")
    args = ap.parse_args(argv)
    if args.print_words:
        print(json.dumps(WORDS, indent=1, ensure_ascii=False))
        return 0
    if not args.app or not args.out:
        die("give app.json and --out prototype.html")
    for name in filter(None, (args.out, args.states)):
        if Path(name).exists():
            die(f"{name} is already there. Choose another name, so your changes stay")
    app = prepare(load(args.app))
    bg, ink, accent = app["background"], app["ink"], app["accent"]
    dark_bg = ink if luminance(ink) < .02 else "#121315"
    themes = {"light": tokens(bg, ink, accent), "dark": tokens(dark_bg, mix(bg, "#FFFFFF", .3), accent)} if luminance(bg) > .4 else {"light": tokens("#FFFFFF", "#17181A", accent), "dark": tokens(bg, ink, accent)}
    css = "".join(f".{name}{{" + "".join(f"--{k}:{v};" for k, v in t.items()) + "}\n" for name, t in themes.items())
    page = KIT.read_text(encoding="utf-8").replace("/*TOKENS*/", css).replace("/*APP*/", json.dumps(app, ensure_ascii=True).replace("<", "\\u003c"))
    Path(args.out).write_text(page, encoding="utf-8")
    total = sum(len(s["states"]) for s in app["states"].values())
    if args.states:
        lines = ["# States of " + app["name"], "", "Fill the last column from your code. A row that says \"not built\" is a row your users will find.", "", "| Screen | State | When | Built? |", "|---|---|---|---|"]
        lines += [f"| {s['title']} | {n} | {w} | |" for s in app["states"].values() for n, w in s["states"].items()]
        lines += ["", "## Is this true?", "", "The prototype promises these things. Correct each one before a user reads it.", ""] + [f"- [ ] {promise(k, app)}" for k in promises(app)]
        Path(args.states).write_text("\n".join(lines) + "\n", encoding="utf-8")
    fixed = [f"{n}: text on the accent is {t['on']} ({contrast(t['on'], t['accent']):.1f}:1)" for n, t in themes.items()]
    print(f"{args.out}: {len(app['states'])} screens, {total} states, phone and desktop, light and dark. " + "; ".join(fixed))
    print("IS THIS TRUE? The prototype promises:\n" + "\n".join("  " + promise(k, app) for k in promises(app)))
    print("Open it in a browser. Start with 'All states side by side' on Phone.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
