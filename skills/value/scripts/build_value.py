#!/usr/bin/env python3
"""Value staircase builder: value_model.json -> value_staircase.html (+ .xlsx).

Usage:  python3 build_value.py value_model.json [output_stem]

The HTML page needs only the standard library: inline CSS and SVG, no script,
no network. The workbook needs openpyxl; without it the page is still built and
the workbook is skipped with a message. Schema: ../references/value_model.md
"""
import html, json, math, re, sys

e = html.escape


def fail(m):
    sys.exit("value_model.json invalid: " + m)


def validate(d):
    for k in ("title", "question", "answer", "years", "discount", "cases", "steps"):
        if d.get(k) in (None, "", []):
            fail("missing '%s'" % k)
    Y = d["years"]
    if abs(sum(c["weight"] for c in d["cases"]) - 1) > 0.001:
        fail("case weights must sum to 1")
    ids = [s["id"] for s in d["steps"]]
    if len(set(ids)) != len(ids):
        fail("duplicate step id")
    for i, s in enumerate(d["steps"]):
        for k in ("revenue", "cost", "oneoff"):
            s.setdefault(k, [0] * Y)
            if len(s[k]) != Y:
                fail("step %s: '%s' needs %d yearly values" % (s["id"], k, Y))
        if not s.get("basis"):
            fail("step %s has no 'basis' (where its numbers come from)" % s["id"])
        if not 0 <= s.get("confidence", -1) <= 1:
            fail("step %s needs a confidence between 0 and 1" % s["id"])
        for r in s.get("requires", []):
            if r not in ids[:i]:
                fail("step %s requires %s, which must be an earlier step" % (s["id"], r))
    if d.get("gate_after") not in ids:
        fail("'gate_after' must name a step id")


def run(d, k, mult):
    """Cumulative case: steps 0..k at market multiplier mult."""
    Y, tax, disc = d["years"], d.get("tax", 0), d["discount"]
    own = d.get("owner_time", 0)
    rows = []
    for y in range(Y):
        rev = cost = 0.0
        for s in d["steps"][:k + 1]:
            r = s["revenue"][y] * (mult if s.get("scales_with_market", True) else 1)
            rev += r
            cost += s["cost"][y] + s["oneoff"][y] + s.get("cost_pct", 0) * r
        eb = rev - cost
        ebo = eb - own
        rows.append(dict(rev=rev, cost=cost, ebitda=eb, ebo=ebo, fcf=eb - max(eb, 0) * tax, fcfo=ebo - max(ebo, 0) * tax))
    tv = d.get("exit_multiple", 0) * max(rows[-1]["ebo"], 0)
    cf = [-d.get("entry_cost", 0)] + [r["fcf"] for r in rows]
    cfo = [-d.get("entry_cost", 0)] + [r["fcfo"] for r in rows]
    df = [1 / (1 + disc) ** t for t in range(Y + 1)]
    cum = peak = 0
    for c in cf:
        cum += c
        peak = min(peak, cum)
    disc_cf = [c * f for c, f in zip(cf, df)]
    return dict(rows=rows, tv=tv, npv_cash=sum(disc_cf) + tv * df[-1], npv_econ=sum(c * f for c, f in zip(cfo, df)) + tv * df[-1],
                peak=peak, disc=disc_cf, exit_disc=tv * df[-1])


def model(d):
    validate(d)
    R = {c["name"]: [run(d, k, c["mult"]) for k in range(len(d["steps"]))] for c in d["cases"]}
    g = [s["id"] for s in d["steps"]].index(d["gate_after"])
    n = len(d["steps"]) - 1
    strat = []
    for name, pick in (("A. Stop at the gate (%s)" % d["gate_after"], lambda rs, key: rs[g][key]),
                       ("B. Build every step", lambda rs, key: rs[n][key]),
                       ("C. Gated build: go on only where it adds value", lambda rs, key: max(r[key] for r in rs[g:]))):
        row = dict(name=name)
        for key in ("npv_cash", "npv_econ"):
            vals = [pick(R[c["name"]], key) for c in d["cases"]]
            row[key] = vals
            row[key + "_w"] = sum(v * c["weight"] for v, c in zip(vals, d["cases"]))
        strat.append(row)
    return R, strat, g


# ------------------------------------------------------------------ page
def fmt(d, v, unit=None):
    cur = d.get("currency", "$")
    a = abs(v)
    s = "%s%.2fM" % (cur, a / 1e6) if a >= 1e6 else "%s%sk" % (cur, format(round(a / 1000), ","))
    return ("−" if v < 0 else "") + s


def axis(x0, x1, yt, yb, lo, hi, n=6):
    span = max(hi - lo, 1)
    step = 10 ** math.floor(math.log10(span / n))
    for m in (1, 2, 2.5, 5, 10):
        if span / (step * m) <= n:
            step *= m
            break
    t0, t1 = math.floor(lo / step) * step, math.ceil(hi / step) * step
    Yf = lambda v: yb - (v - t0) / (t1 - t0) * (yb - yt)
    s, t = "", t0
    while t <= t1 + 1e-9:
        s += '<line x1="%d" x2="%d" y1="%.1f" y2="%.1f" class="%s"/>' % (x0, x1, Yf(t), Yf(t), "zero" if abs(t) < 1e-9 else "grid")
        s += '<text x="%d" y="%.1f" class="tick" text-anchor="end">%s%s</text>' % (x0 - 6, Yf(t) + 4, "−" if t < 0 else "", format(abs(int(round(t / 1000))), ","))
        t += step
    return Yf, s


def svg(w, h, body, label):
    return '<svg viewBox="0 0 %d %d" role="img" aria-label="%s">%s</svg>' % (w, h, e(label), body)


def steplabel(x, y, s):
    return '<text x="%.1f" y="%d" class="xl"><tspan class="b">%s</tspan><tspan x="%.1f" dy="13">%s</tspan></text>' % (x, y, e(s["id"]), x, e(s.get("short", s["name"])[:18]))


def waterfall(d, vals):
    x0, x1, yt, yb = 64, 748, 26, 280
    Yf, s = axis(x0, x1, yt, yb, min(0, min(vals)) * 1.15, max(0, max(vals)) * 1.15)
    bw, prev = (x1 - x0) / len(vals), 0
    for i, v in enumerate(vals):
        x, w, up = x0 + i * bw + 10, bw - 20, v >= prev
        top = Yf(max(prev, v))
        s += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" class="%s"/>' % (x, top, w, max(abs(Yf(prev) - Yf(v)), 1.5), "up" if up else "down")
        # direction is also carried by a glyph, never by colour alone
        s += '<text x="%.1f" y="%.1f" class="dl %s">%s %s</text>' % (x + w / 2, top - 6, "upt" if up else "downt", "▲" if up else "▼", format(abs(round((v - prev) / 1000)), ","))
        if i < len(vals) - 1:
            s += '<line x1="%.1f" x2="%.1f" y1="%.1f" y2="%.1f" class="link"/>' % (x + w, x + bw, Yf(v), Yf(v))
        s += steplabel(x + w / 2, yb + 22, d["steps"][i])
        prev = v
    return svg(760, 330, s, "Waterfall of net present value by step")


def stairs(d, R):
    x0, x1, yt, yb = 64, 660, 26, 280
    allv = [r["npv_cash"] for c in d["cases"] for r in R[c["name"]]]
    Yf, s = axis(x0, x1, yt, yb, min(0, min(allv)) * 1.1, max(allv) * 1.1)
    n = len(d["steps"])
    X = lambda i: x0 + 28 + i * (x1 - x0 - 56) / max(n - 1, 1)
    dash = ["", "7 4", "2 4", "9 3 2 3"]
    for j, c in enumerate(d["cases"]):
        vs = [r["npv_cash"] for r in R[c["name"]]]
        s += '<polyline points="%s" class="ln l%d" stroke-dasharray="%s"/>' % (" ".join("%.1f,%.1f" % (X(i), Yf(v)) for i, v in enumerate(vs)), j % 4, dash[j % 4])
        s += "".join('<circle cx="%.1f" cy="%.1f" r="3.4" class="pt l%d"/>' % (X(i), Yf(v), j % 4) for i, v in enumerate(vs))
        s += '<text x="%.1f" y="%.1f" class="sl">%s</text>' % (X(n - 1) + 9, Yf(vs[-1]) + 4, e(c["name"]))
    s += "".join(steplabel(X(i), yb + 22, st) for i, st in enumerate(d["steps"]))
    return svg(760, 330, s, "Cumulative net present value after each step, by market case")


def bars(d, strat):
    x0, x1, yt, yb = 64, 748, 26, 220
    vals = [r[k] for r in strat for k in ("npv_cash_w", "npv_econ_w")]
    Yf, s = axis(x0, x1, yt, yb, min(0, min(vals)) * 1.15, max(vals) * 1.15, 5)
    gw = (x1 - x0) / len(strat)
    for i, r in enumerate(strat):
        for j, (k, cls) in enumerate((("npv_cash_w", "cash"), ("npv_econ_w", "econ"))):
            v, x = r[k], x0 + i * gw + gw / 2 - 82 + j * 84
            s += '<rect x="%.1f" y="%.1f" width="76" height="%.1f" class="%s"/>' % (x, Yf(max(v, 0)), max(abs(Yf(v) - Yf(0)), 1.5), cls)
            s += '<text x="%.1f" y="%.1f" class="dl">%s</text>' % (x + 38, Yf(max(v, 0)) - 6, ("−" if v < 0 else "") + format(abs(round(v / 1000)), ","))
            s += '<text x="%.1f" y="%.1f" class="tick" text-anchor="middle">%s</text>' % (x + 38, yb + 15, "cash" if j == 0 else "owner paid")
        s += '<text x="%.1f" y="%d" class="xl b">%s</text>' % (x0 + i * gw + gw / 2, yb + 34, e(r["name"].split(":")[0]))
    return svg(760, 268, s, "Weighted net present value of three strategies")


def dcf(d, res):
    x0, x1, yt, yb = 64, 748, 26, 220
    cum, run_, c = [], 0, res["disc"]
    for v in c:
        run_ += v
        cum.append(run_)
    Yf, s = axis(x0, x1, yt, yb, min(min(c), min(cum)) * 1.1, max(max(c), max(cum), 1) * 1.15, 5)
    bw = (x1 - x0) / len(c)
    for i, v in enumerate(c):
        x = x0 + i * bw + 9
        s += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" class="cash"/>' % (x, Yf(max(v, 0)), bw - 18, max(abs(Yf(v) - Yf(0)), 1))
        s += '<text x="%.1f" y="%d" class="tick" text-anchor="middle">Y%d</text>' % (x + (bw - 18) / 2, yb + 16, i)
    s += '<polyline points="%s" class="ln run"/>' % " ".join("%.1f,%.1f" % (x0 + i * bw + bw / 2, Yf(v)) for i, v in enumerate(cum))
    s += '<text x="%d" y="%.1f" class="sl" text-anchor="end">running total %s</text>' % (x1, Yf(cum[-1]) - 8, fmt(d, cum[-1]))
    return svg(760, 250, s, "Discounted cash flow by year with running total"), cum


def table(head, rows, cls=""):
    return '<div class="scroll"><table class="%s"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (
        cls, "".join("<th>%s</th>" % e(h) for h in head),
        "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in r) for r in rows))


def page(d, R, strat, g):
    cases, steps = d["cases"], d["steps"]
    plan = cases[d.get("planning_case", 0)]
    num = lambda v: '<span class="%s">%s</span>' % ("neg" if v < 0 else "", fmt(d, v))
    pr = R[plan["name"]]
    best = max(strat, key=lambda r: r["npv_cash_w"])
    tiles = [(fmt(d, pr[g]["npv_cash"]), "NPV, %s market, stopping at %s (cash view)" % (plan["name"], steps[g]["id"])),
             (fmt(d, pr[-1]["npv_cash"]), "NPV, %s market, every step built" % plan["name"]),
             (fmt(d, best["npv_cash_w"]), "weighted NPV of the best strategy: %s" % best["name"].split(". ", 1)[1]),
             (fmt(d, -pr[g]["peak"]), "peak cash needed, %s market, to %s" % (plan["name"], steps[g]["id"]))]
    f4, cum = dcf(d, pr[g])
    stair_rows = [[e(s["id"] + " " + s["name"])] + [num(R[c["name"]][i][k]) for c in cases for k in ("npv_cash", "npv_econ")] for i, s in enumerate(steps)]
    add_rows = [[e(s["id"] + " " + s["name"])] + [num(R[c["name"]][i]["npv_cash"] - (R[c["name"]][i - 1]["npv_cash"] if i else 0)) for c in cases]
                + ["%d%%" % round(s["confidence"] * 100), e(s["basis"])] for i, s in enumerate(steps)]
    strat_rows = [[e(r["name"])] + [num(v) for v in r["npv_cash"]] + ["<b>%s</b>" % num(r["npv_cash_w"]), "<b>%s</b>" % num(r["npv_econ_w"])] for r in strat]
    case_rows = [[e(c["name"]), "%.2f" % c["mult"], "%d%%" % round(c["weight"] * 100), e(c.get("needs", "")), e(c.get("for", "")), e(c.get("against", ""))] for c in cases]
    sec = lambda key, head, cols: (table(head, [[e(str(r.get(c, ""))) for c in cols] for r in d.get(key, [])]) if d.get(key) else "")
    body = BODY % dict(
        title=e(d["title"]), byline=e(d.get("byline", "")), question=e(d["question"]), answer=e(d["answer"]),
        tiles="".join('<div><b>%s</b><span>%s</span></div>' % (a, e(b)) for a, b in tiles),
        plan=e(plan["name"]), f1=waterfall(d, [r["npv_cash"] for r in pr]), f2=stairs(d, R), f3=bars(d, strat), f4=f4,
        t_stair=table(["Step (includes all steps above)"] + ["%s: %s" % (c["name"], v) for c in cases for v in ("cash", "owner paid")], stair_rows),
        t_add=table(["Step"] + ["Adds in %s" % c["name"] for c in cases] + ["Chance it delivers", "Where the numbers come from"], add_rows),
        t_strat=table(["Strategy"] + [c["name"] for c in cases] + ["Weighted, cash", "Weighted, owner paid"], strat_rows),
        t_dcf=table(["Year"] + ["Y%d" % i for i in range(len(cum))], [["Discounted cash flow"] + [num(v) for v in pr[g]["disc"]], ["Running total"] + [num(v) for v in cum]]),
        exit=fmt(d, pr[g]["exit_disc"]), gate=e(steps[g]["id"]), disc="%d%%" % round(d["discount"] * 100), years=d["years"],
        t_case=table(["Market case", "Level", "Weight", "Needs to be true", "Evidence for", "Evidence against"], case_rows),
        t_evid=sec("evidence", ["Fact", "Source", "What it means here (our reading)"], ["fact", "source", "reading"]),
        t_addons=sec("addons", ["Idea", "Built on", "Who pays", "Indicative size", "Confidence", "First test", "Main risk"], ["idea", "built_on", "payer", "size", "confidence", "test", "risk"]),
        change="".join("<li>%s</li>" % e(x) for x in d.get("change", [])), limits=e(d.get("limits", "")))
    words = len(re.sub(r"<[^>]+>", " ", re.sub(r"<(svg|style)[\s\S]*?</\1>", " ", re.sub(r"<details[\s\S]*?</details>", " ", body))).split())
    mins = max(1, round(words / 200))
    return PAGE % dict(title=e(d["title"]), css=CSS, body=body.replace("{{MIN}}", str(mins))), words, mins


CSS = """
:root{color-scheme:light;--bg:#fff;--card:#f4f6f8;--bd:#d6dbe3;--fg:#161b22;--mut:#5d646e;--faint:#81878f;--acc:#d64fb1;--g1:#3f8dda;--g2:#902632;--g3:#c17501;--g5:#0da26b;--g0:#6a6f76}
@media (prefers-color-scheme:dark){:root{color-scheme:dark;--bg:#0d1014;--card:#13171e;--bd:#252c35;--fg:#e5e8ec;--mut:#a0a5ac;--faint:#767b82;--acc:#e06cc0;--g1:#5aa5ee;--g2:#d0606b;--g3:#dc9233;--g5:#31ba84;--g0:#8d9299}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.5 system-ui,-apple-system,"Segoe UI",Arial,sans-serif}
main{max-width:1060px;margin:0 auto;padding:20px 18px 70px}header h1{font-size:28px;line-height:1.2;margin:4px 0 6px}.by{font-size:13px;color:var(--mut);margin:0}
.q{color:var(--mut);margin:2px 0 10px}.answer{border-left:5px solid var(--fg);background:var(--card);padding:12px 16px;font-size:17px;margin:0}
nav{position:sticky;top:0;background:var(--bg);border-bottom:1px solid var(--bd);padding:8px 0;margin:14px 0 6px;display:flex;gap:16px;flex-wrap:wrap;font-size:14px;z-index:2}
nav a{text-decoration:none;color:var(--mut)}nav b{color:var(--fg)}nav .t{margin-left:auto;color:var(--faint)}
h2{font-size:21px;margin:34px 0 4px}h2 small{font-weight:400;font-size:13px;color:var(--faint);margin-left:8px}h3{font-size:16px;margin:20px 0 4px}.lead{color:var(--mut);margin:0 0 10px}
.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px;margin:14px 0}.tiles div{border:1px solid var(--bd);border-radius:10px;padding:10px 12px;background:var(--card)}
.tiles b{display:block;font-size:27px;line-height:1.15}.tiles span{font-size:13px;color:var(--mut)}
figure{margin:12px 0;border:1px solid var(--bd);border-radius:10px;padding:10px}figcaption{font-size:13px;color:var(--mut);margin-top:4px}svg{max-width:100%;height:auto;font-family:inherit}
.grid{stroke:var(--bd)}.zero{stroke:var(--faint);stroke-width:1.3}.tick{font-size:11px;fill:var(--mut)}.xl{font-size:11px;fill:var(--fg);text-anchor:middle}.b{font-weight:700}
.up{fill:var(--g5)}.down{fill:var(--g2)}.dl{font-size:11.5px;font-weight:700;text-anchor:middle;fill:var(--fg)}.link{stroke:var(--faint);stroke-dasharray:3 3}
.ln{fill:none;stroke-width:2.6}.l0{stroke:var(--g2);fill:var(--g2)}.l1{stroke:var(--g3);fill:var(--g3)}.l2{stroke:var(--g1);fill:var(--g1)}.l3{stroke:var(--g0);fill:var(--g0)}.ln.l0,.ln.l1,.ln.l2,.ln.l3{fill:none}
.sl{font-size:12px;font-weight:700;fill:var(--fg)}.cash{fill:var(--g1)}.econ{fill:var(--g0)}.run{stroke:var(--g3)}
.scroll{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:13.5px;margin:8px 0}th{text-align:left;color:var(--mut);font-weight:500;padding:6px 8px;border-bottom:2px solid var(--fg);vertical-align:bottom}
td{border-bottom:1px solid var(--bd);padding:6px 8px;vertical-align:top}.neg{color:var(--g2);white-space:nowrap}td span{white-space:nowrap}
details{margin:8px 0}summary{cursor:pointer;color:var(--mut);font-size:14px}.change{padding-left:20px}.note{font-size:13px;color:var(--mut);border-top:1px solid var(--bd);margin-top:30px;padding-top:10px}
@media print{nav{position:static}figure{break-inside:avoid}}
"""

BODY = """<header><p class="by">Value staircase · %(byline)s</p><h1>%(title)s</h1><p class="q">%(question)s</p><p class="answer">%(answer)s</p></header>
<nav aria-label="Sections"><a href="#glance"><b>1</b> Glance</a><a href="#steps"><b>2</b> Step by step</a><a href="#play"><b>3</b> How to play it</a><a href="#sure"><b>4</b> How sure</a><span class="t">about {{MIN}} min to read</span></nav>
<section id="glance"><h2>At a glance <small>10 seconds</small></h2><div class="tiles">%(tiles)s</div>
<figure>%(f1)s<figcaption>What each step adds to net present value in the %(plan)s market, the planning case. ▲ adds value, ▼ removes it. Thousands. Each bar starts where the last one ended.</figcaption></figure></section>
<section id="steps"><h2>Step by step <small>1 minute</small></h2>
<figure>%(f2)s<figcaption>Net present value after each step, one line per market case, cash view. Thousands. A line that turns down marks a step that costs more than it earns in that market.</figcaption></figure>
%(t_add)s<details><summary>Net present value after each step, both views</summary>%(t_stair)s</details></section>
<section id="play"><h2>How to play it</h2><p class="lead">Three strategies under the weights below. "Owner paid" charges the owner's time; "cash" does not.</p>
<figure>%(f3)s<figcaption>Weighted net present value of three strategies. Thousands.</figcaption></figure>%(t_strat)s
<h3>When the cash comes back: %(plan)s market, stopping at %(gate)s</h3>
<figure>%(f4)s<figcaption>Discounted cash flow each year (bars) and running total (line), before exit value. Thousands.</figcaption></figure>
<details><summary>Year-by-year figures</summary>%(t_dcf)s</details>
<p class="lead">Exit value adds %(exit)s after discounting. Net present value at %(disc)s over %(years)d years.</p></section>
<section id="sure"><h2>How sure are we?</h2><p class="lead">Weights and chances are judgement, written down so they can be challenged. They are not statistics.</p>%(t_case)s%(t_evid)s
<h3>Other revenue, not in the numbers above</h3>%(t_addons)s
<h3>What would change this picture</h3><ol class="change">%(change)s</ol>
<p class="note">%(limits)s Every figure is a planning assumption until its source says otherwise. Not legal, tax or investment advice.</p></section>"""

PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title><style>%(css)s</style></head><body><main>%(body)s</main></body></html>
"""


# ------------------------------------------------------------------ workbook
def workbook(d, path, R):
    try:
        import openpyxl
        from openpyxl.styles import Font, PatternFill
        from openpyxl.utils import get_column_letter as L
    except ImportError:
        print("openpyxl not installed: workbook skipped (pip install openpyxl)")
        return
    Y, steps, cases = d["years"], d["steps"], d["cases"]
    F = lambda size=10, **k: Font(name="Arial", size=size, **k)
    BLUE, HEAD = F(color="0000FF"), PatternFill("solid", fgColor="23383A")
    NUM = "#,##0;(#,##0);-"
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Inputs"
    ws["A1"], ws["A2"] = d["title"], "Blue cells are inputs. Every other number is a formula. Amounts in %s." % d.get("currency", "$")
    ws["A1"].font = F(bold=True, size=13)
    S = {}
    r = 4
    for key, label, fmt_ in (("discount", "Discount rate", "0%"), ("tax", "Tax rate on positive EBITDA", "0%"), ("exit_multiple", "Exit multiple on final-year EBITDA after owner's time", '0.0"x"'),
                             ("entry_cost", "Entry cost at year 0", NUM), ("owner_time", "Owner's time per year", NUM)):
        ws.cell(r, 1, label).font = F()
        c = ws.cell(r, 2, d.get(key, 0)); c.font, c.number_format = BLUE, fmt_
        S[key] = "Inputs!$B$%d" % r
        r += 1
    r += 1
    for j, h in enumerate(["Market case", "Level", "Weight"]):
        c = ws.cell(r, 1 + j, h); c.font, c.fill = F(bold=True, color="FFFFFF"), HEAD
    CS = {}
    for c_ in cases:
        r += 1
        ws.cell(r, 1, c_["name"]).font = F()
        a = ws.cell(r, 2, c_["mult"]); a.font, a.number_format = BLUE, "0.00"
        b = ws.cell(r, 3, c_["weight"]); b.font, b.number_format = BLUE, "0%"
        CS[c_["name"]] = ("Inputs!$B$%d" % r, "Inputs!$C$%d" % r)
    r += 2
    for j, h in enumerate(["Step and line", "Scales with market (1/0) or share"] + ["Y%d" % (i + 1) for i in range(Y)] + ["Where the numbers come from"]):
        c = ws.cell(r, 1 + j, h); c.font, c.fill = F(bold=True, color="FFFFFF"), HEAD
    SR = []
    for s in steps:
        ref = {}
        for line in ("revenue", "cost", "oneoff"):
            r += 1
            ws.cell(r, 1, "%s %s: %s" % (s["id"], s["name"], line)).font = F()
            if line == "revenue":
                c = ws.cell(r, 2, 1 if s.get("scales_with_market", True) else 0); c.font = BLUE
            if line == "cost":
                c = ws.cell(r, 2, s.get("cost_pct", 0)); c.font, c.number_format = BLUE, "0%"
            for i in range(Y):
                c = ws.cell(r, 3 + i, s[line][i]); c.font, c.number_format = BLUE, NUM
            ws.cell(r, 3 + Y, s["basis"] if line == "revenue" else "").font = F(color="555555")
            ref[line] = r
        SR.append(ref)
    ws.column_dimensions["A"].width = 46; ws.column_dimensions["B"].width = 16; ws.column_dimensions[L(3 + Y)].width = 60
    yc = [L(3 + i) for i in range(Y)]
    NP = {}
    for c_ in cases:
        cs = wb.create_sheet(c_["name"][:28])
        m = CS[c_["name"]][0]
        cs["A1"] = "%s market: one block per step, each including the steps before it" % c_["name"]; cs["A1"].font = F(bold=True, size=13)
        cs["A3"] = "Discount factor"
        for i, col in enumerate(["B"] + yc):
            x = cs[col + "3"]; x.value = "=1/(1+%s)^%d" % (S["discount"], i); x.number_format = "0.000"; x.font = F()
        r = 5
        NP[c_["name"]] = []
        for k, s in enumerate(steps):
            for j, h in enumerate(["%s %s" % (s["id"], s["name"]), "Y0"] + ["Y%d" % (i + 1) for i in range(Y)]):
                x = cs.cell(r, 1 + j, h); x.font, x.fill = F(bold=True, color="FFFFFF"), HEAD
            lab = ["Revenue", "Costs", "EBITDA", "EBITDA after owner's time", "Free cash flow (cash view)", "Free cash flow (owner paid)"]
            for j, t in enumerate(lab):
                cs.cell(r + 1 + j, 1, t).font = F()
            for col in yc:
                rev = "+".join("Inputs!%s%d*IF(Inputs!$B$%d=1,%s,1)" % (col, SR[i]["revenue"], SR[i]["revenue"], m) for i in range(k + 1))
                cost = "+".join("Inputs!%s%d+Inputs!%s%d+Inputs!$B$%d*Inputs!%s%d*IF(Inputs!$B$%d=1,%s,1)" % (
                    col, SR[i]["cost"], col, SR[i]["oneoff"], SR[i]["cost"], col, SR[i]["revenue"], SR[i]["revenue"], m) for i in range(k + 1))
                f = ["=" + rev, "=" + cost, "=%s%d-%s%d" % (col, r + 1, col, r + 2), "=%s%d-%s" % (col, r + 3, S["owner_time"]),
                     "=%s%d-MAX(%s%d,0)*%s" % (col, r + 3, col, r + 3, S["tax"]), "=%s%d-MAX(%s%d,0)*%s" % (col, r + 4, col, r + 4, S["tax"])]
                for j, v in enumerate(f):
                    x = cs[col + str(r + 1 + j)]; x.value, x.number_format, x.font = v, NUM, F()
            for j in (5, 6):
                x = cs["B%d" % (r + j)]; x.value, x.number_format, x.font = "=-" + S["entry_cost"], NUM, F()
            last = yc[-1]
            for j, (t, v) in enumerate((("Exit value", "=%s*MAX(%s%d,0)" % (S["exit_multiple"], last, r + 4)),
                                        ("NPV, cash view", "=SUMPRODUCT(B%d:%s%d,$B$3:$%s$3)+B%d*$%s$3" % (r + 5, last, r + 5, last, r + 7, last)),
                                        ("NPV, owner paid", "=SUMPRODUCT(B%d:%s%d,$B$3:$%s$3)+B%d*$%s$3" % (r + 6, last, r + 6, last, r + 7, last)))):
                cs.cell(r + 7 + j, 1, t).font = F(bold=True)
                x = cs.cell(r + 7 + j, 2, v); x.number_format, x.font = NUM, F(bold=True)
            NP[c_["name"]].append(("'%s'!B%d" % (cs.title, r + 8), "'%s'!B%d" % (cs.title, r + 9)))
            r += 12
        cs.column_dimensions["A"].width = 34
    st = wb.create_sheet("Staircase", 1)
    st["A1"] = "Value staircase: net present value after each step"; st["A1"].font = F(bold=True, size=13)
    for j, h in enumerate(["Step"] + ["%s: %s" % (c_["name"], v) for c_ in cases for v in ("cash", "owner paid")] + ["%s: step adds" % c_["name"] for c_ in cases]):
        x = st.cell(3, 1 + j, h); x.font, x.fill = F(bold=True, color="FFFFFF"), HEAD
    nc = len(cases)
    for k, s in enumerate(steps):
        rr = 4 + k
        st.cell(rr, 1, "%s %s" % (s["id"], s["name"])).font = F()
        for j, c_ in enumerate(cases):
            for q in (0, 1):
                x = st.cell(rr, 2 + 2 * j + q, "=" + NP[c_["name"]][k][q]); x.number_format, x.font = NUM, F(color="008000")
            col = L(2 + 2 * j)
            x = st.cell(rr, 2 + 2 * nc + j, ("=%s%d" % (col, rr)) if k == 0 else ("=%s%d-%s%d" % (col, rr, col, rr - 1))); x.number_format, x.font = NUM, F()
    st.column_dimensions["A"].width = 40
    wb.properties.creator = d.get("author", "")
    wb.save(path)
    print("wrote %s  (open in Excel to calculate; formulas mirror the page)" % path)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    src = sys.argv[1]
    stem = sys.argv[2] if len(sys.argv) > 2 else re.sub(r"value_model\.json$|\.json$", "", src) + ("value_staircase" if src.endswith("value_model.json") else "")
    with open(src, encoding="utf-8") as f:
        data = json.load(f)
    R, strat, g = model(data)
    pg, words, mins = page(data, R, strat, g)
    with open(stem + ".html", "w", encoding="utf-8", newline="\n") as f:
        f.write(pg)
    print("wrote %s.html  (%d steps, %d cases, %d words, about %d min)" % (stem, len(data["steps"]), len(data["cases"]), words, mins))
    if mins > 10:
        print("WARNING: over the 10-minute reading budget. Cut words or fold tables.")
    workbook(data, stem + ".xlsx", R)
