"""Plain-assert tests for make_prototype.py. No browser and no network."""
import contextlib
import copy
import importlib.util
import io
import json
import pathlib
import re
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1] / "skills/product-designer-agent"
spec = importlib.util.spec_from_file_location("make_prototype", ROOT / "scripts/make_prototype.py")
mp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mp)
SAMPLE = json.loads((ROOT / "assets/sample-app.json").read_text(encoding="utf-8"))


def run(app, *extra):
    d = pathlib.Path(tempfile.mkdtemp())
    (d / "app.json").write_text(app if isinstance(app, str) else json.dumps(app), encoding="utf-8")
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            code = mp.main([str(d / "app.json"), "--out", str(d / "p.html"), "--states", str(d / "s.md"), *extra])
        except SystemExit as exc:
            code = exc.code
    return code, out.getvalue() + err.getvalue(), d


def changed(**kw):
    return {**copy.deepcopy(SAMPLE), **kw}


def test_sample():
    code, out, d = run(SAMPLE)
    page = (d / "p.html").read_text(encoding="utf-8")
    assert code == 0 and "5 screens, 31 states" in out and "7 more days" in out
    assert "/*APP*/" not in page and "/*TOKENS*/" not in page and "Fern by the till" in page
    assert len(re.findall(r"(?m)^\| (?!Screen|---)", (d / "s.md").read_text(encoding="utf-8"))) == 31
    assert not re.search(r"https?://", page)


def test_every_state_and_word_is_drawn():
    kit = mp.KIT.read_text(encoding="utf-8")
    for screen, (_, states) in mp.STATES.items():
        assert re.search(rf"(?m)^{screen}\(s\)", kit), screen
        for s in states:
            assert s in ("normal", "filled") or f'"{s}"' in kit, (screen, s)
    for word in mp.WORDS:
        assert f'"{word}"' in kit, word
    assert set(mp.PROMISES) <= set(mp.WORDS)


def test_smallest_app_works():
    code, out, d = run({"name": "Tab", "object": "invoice", "objects": "invoices", "action": "Paid", "fields": [{"name": "Client"}, {"name": "Sum", "type": "number"}], "rows": [["A, B & \"C\"", "1,234.50"]]})
    assert code == 0 and "Add an invoice" in (d / "p.html").read_text(encoding="utf-8")


def test_markup_in_data_stays_text():
    d = run(changed(name="</script><script>alert(1)</script>"))[2]
    assert "<script>alert" not in (d / "p.html").read_text(encoding="utf-8")


def test_bad_files_say_why():
    for bad, word in (("", "JSON"), ("[]", "one object"), (changed(rows=[]), "rows"), (changed(rows=[["a"]]), "row 1"), (changed(fields=SAMPLE["fields"][:1]), "2 to 8"),
                      (changed(accent="green"), "colour"), (changed(ink="#999999"), "contrast"), (changed(words={"nope": "x"}), "unknown"), (changed(object=" "), "object"),
                      (changed(rows=[["a", "b", 3, "29.12.2026", "Fine"]]), "date"), (changed(rows=[["a", "b", 3, "", "Dead"]]), "Dead"), (changed(plan={"limit": 0}), "limit")):
        code, out, _ = run(bad)
        assert code == 2 and word in out, (word, out)


def test_nothing_is_overwritten():
    d = run(SAMPLE)[2]
    before = (d / "p.html").read_text(encoding="utf-8")
    with contextlib.redirect_stderr(io.StringIO()):
        try:
            code = mp.main([str(d / "app.json"), "--out", str(d / "p.html")])
        except SystemExit as exc:
            code = exc.code
    assert code == 2 and (d / "p.html").read_text(encoding="utf-8") == before


def test_every_theme_can_be_read():
    for bg, ink in (("#FFFFFF", "#17231C"), ("#FAF3E0", "#3B1F0B"), ("#101418", "#F2F2F2")):
        for accent in ("#1F7A4D", "#FFE14D", "#FF6B00", "#777777", "#FFFFFF", "#000000"):
            t = mp.tokens(bg, ink, accent)
            for a, b, need in (("ink", "bg", 7), ("soft", "bg", 4.5), ("soft", "fill", 4.5), ("on", "accent", 4.5), ("badtext", "badbg", 4.5), ("onbad", "bad", 4.5),
                               ("warn", "warnbg", 4.5), ("line2", "bg", 3), ("focus", "bg", 3)):
                assert mp.contrast(t[a], t[b]) >= need, (bg, accent, a, b, t[a], t[b])


def test_other_language():
    d = run(changed(words={"add": "Pflanze anlegen"}))[2]
    page = (d / "p.html").read_text(encoding="utf-8")
    assert "Pflanze anlegen" in page and "Add a plant" not in page


def test_no_invented_plan_or_people():
    """Without 'plan' or 'people' in app.json there is no price, limit, grace period or team to promise."""
    code, out, d = run({"name": "Tab", "object": "invoice", "objects": "invoices", "action": "Paid", "fields": [{"name": "Client"}, {"name": "Sum", "type": "number"}], "rows": [["Ada", "10"]]})
    text = out + (d / "p.html").read_text(encoding="utf-8") + (d / "s.md").read_text(encoding="utf-8")
    assert code == 0 and "3 screens" in out, out
    for invented in ("Small plan", "9 a month", "7 more days", "Robin", "kim at example.com"):
        assert invented not in text, invented
    code, out, _ = run(changed(plan={"name": "Shop plan", "price": "12 euros a month", "limit": 50, "next": "1 February"}))
    assert code == 0 and "5 screens" in out and "more days" not in out, out


def test_impossible_dates_and_string_roles_say_why():
    for bad, word in ((changed(rows=[["a", "b", 3, "2026-99-99", "Fine"]]), "date"), (changed(roles="Owner"), "roles"), (changed(roles=["Owner", ""]), "roles")):
        code, out, _ = run(bad)
        assert code == 2 and word in out, (word, out)
