#!/usr/bin/env python3
"""Perspective map builder: perspective_map.json -> one self-contained HTML page.

Usage:  python3 build_map.py perspective_map.json [perspective_map.html]

Standard library only. The page has inline CSS and inline SVG, no script, no
network, no font or image fetch. Schema: ../references/visual_map.md
"""
import html, json, math, re, sys

VERDICTS = ("holds", "holds_if", "falls")
VLABEL = {"holds": "Holds", "holds_if": "Holds if", "falls": "Falls"}
EVIDENCE = ("verified", "assumption", "unknown", "mixed")
READ_WPM = 200
BUDGET_MIN = 10
e = html.escape


def fail(msg):
    sys.exit("perspective_map.json invalid: " + msg)


def validate(d):
    for k in ("title", "subject", "question", "lenses", "angles"):
        if not d.get(k):
            fail("missing '%s'" % k)
    lens_ids = [l["id"] for l in d["lenses"]]
    if len(set(lens_ids)) != len(lens_ids):
        fail("duplicate lens id")
    seen = set()
    for a in d["angles"]:
        for k in ("id", "lens", "angle", "attack", "verdict"):
            if not a.get(k):
                fail("angle %s missing '%s'" % (a.get("id", "?"), k))
        if a["id"] in seen:
            fail("duplicate angle id " + a["id"])
        seen.add(a["id"])
        if a["lens"] not in lens_ids:
            fail("angle %s uses unknown lens %s" % (a["id"], a["lens"]))
        if a["verdict"] not in VERDICTS:
            fail("angle %s verdict must be one of %s" % (a["id"], VERDICTS))
        if a.get("evidence", "unknown") not in EVIDENCE:
            fail("angle %s evidence must be one of %s" % (a["id"], EVIDENCE))
        if a["verdict"] == "holds_if" and not a.get("condition"):
            fail("angle %s is holds_if but has no condition" % a["id"])
    for w in d.get("weight", []):
        if w["id"] not in seen:
            fail("weight refers to unknown angle " + w["id"])
    for c in d.get("conflicts", []):
        for k in ("gain", "cost"):
            if c.get(k) and c[k] not in seen:
                fail("conflict refers to unknown angle " + c[k])
    if not any(a["verdict"] == "falls" for a in d["angles"]):
        fail("no angle falls: the red team has not bitten (SKILL.md Phase 3)")
    if not d.get("losers"):
        fail("no losers named (Hard Rule: losers are named, or say why none)")


def mark(x, y, verdict, cls, r=7, weight=False, cost=False):
    """Verdict is carried by SHAPE: disc = holds, ring = holds if, cross = falls."""
    s = ""
    if weight:
        s += '<circle cx="%.1f" cy="%.1f" r="%d" class="halo"/>' % (x, y, r + 6)
    if verdict == "holds":
        s += '<circle cx="%.1f" cy="%.1f" r="%d" class="m-holds %s"/>' % (x, y, r, cls)
    elif verdict == "holds_if":
        s += '<circle cx="%.1f" cy="%.1f" r="%.1f" class="m-if %s"/>' % (x, y, r - 1.2, cls)
    else:
        k = r - 1.5
        s += '<path d="M%.1f %.1fL%.1f %.1fM%.1f %.1fL%.1f %.1f" class="m-falls"/>' % (
            x - k, y - k, x + k, y + k, x - k, y + k, x + k, y - k)
    if cost:
        s += '<path d="M%.1f %.1fh%dl%.1f %dz" class="m-cost"/>' % (x - 4, y + r + 3, 8, -4, 6)
    return s


def hero(d, lenses, by_lens, weight_ids):
    """Target figure: core lenses as concentric bands, first lens at the centre."""
    core = [l for l in lenses if l.get("core", True)]
    added = [l for l in lenses if not l.get("core", True)]
    W, cx, cy = 760, 380, 372
    n = len(core)
    r_out = 262 if added else 322
    step = r_out / (n + 0.25)
    out = []
    bands = []
    for i, l in enumerate(core):
        r0 = 0 if i == 0 else step * (i + 0.25)
        r1 = step * (i + 1.25)
        bands.append((l, r0, r1))
    for l, r0, r1 in reversed(bands):
        out.append('<circle cx="%d" cy="%d" r="%.1f" class="band b%d"/>' % (cx, cy, r1, l["_slot"]))
    if added:
        out.append('<circle cx="%d" cy="%d" r="%d" class="band-added"/>' % (cx, cy, 334))
        out.insert(0, out.pop())
    def place(items, rm, a0, a1, cls, lab_out=False):
        s = ""
        k = len(items)
        for j, a in enumerate(items):
            t = math.radians(a0 + (a1 - a0) * ((j + 0.5) / k))
            x, y = cx + rm * math.cos(t), cy + rm * math.sin(t)
            s += '<a href="#a-%s"><title>%s: %s (%s)</title>' % (e(a["id"]), e(a["id"]), e(a["angle"]), VLABEL[a["verdict"]])
            s += mark(x, y, a["verdict"], cls, weight=a["id"] in weight_ids, cost=a.get("kind") == "cost")
            lx, ly = cx + (rm - 19) * math.cos(t), cy + (rm - 19) * math.sin(t)
            s += '<text x="%.1f" y="%.1f" class="mid">%s</text></a>' % (lx, ly + 3.5, e(a["id"]))
        return s
    for l, r0, r1 in bands:
        items = by_lens[l["id"]]
        rm = (r0 + r1) / 2 + (14 if r0 == 0 else 6)
        gap = 26 if r0 else 0
        if items:
            out.append(place(items, rm, -90 + gap, 270 - gap, "c%d" % l["_slot"]))
        ty = cy - r1 + 17 if r0 else cy - 4
        out.append('<text x="%d" y="%.1f" class="bandname c%dt">%s</text>' % (cx, ty, l["_slot"], e(l["name"].upper())))
        if r0 == 0:
            out.append('<text x="%d" y="%.1f" class="bandsub">ranked first</text>' % (cx, cy + 11))
    if added:
        tot = sum(len(by_lens[l["id"]]) for l in added) or 1
        a = -90.0
        for l in added:
            items = by_lens[l["id"]]
            span = 360.0 * max(len(items), 1) / max(tot, len(added))
            t = math.radians(a)
            out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" class="spoke"/>' % (
                cx + (r_out + 2) * math.cos(t), cy + (r_out + 2) * math.sin(t), cx + 334 * math.cos(t), cy + 334 * math.sin(t)))
            if items:
                out.append(place(items, 303, a + 2, a + span - 2, "c0"))
            tm = math.radians(a + span / 2)
            tx, ty = cx + 350 * math.cos(tm), cy + 350 * math.sin(tm)
            anchor = "middle" if abs(math.cos(tm)) < 0.35 else ("start" if math.cos(tm) > 0 else "end")
            out.append('<text x="%.1f" y="%.1f" text-anchor="%s" class="addname">%s</text>' % (tx, ty + 4, anchor, e(l["name"])))
            a += span
    H = 760 if added else 720
    return ('<svg viewBox="-60 0 %d %d" role="img" aria-label="Every angle placed in its lens. Shape shows the verdict.">%s</svg>'
            % (W + 120, H, "".join(out)))


def tally(lenses, by_lens):
    rows = ""
    for l in lenses:
        items = by_lens[l["id"]]
        if not items:
            continue
        cells = ""
        for v in VERDICTS:
            k = sum(1 for a in items if a["verdict"] == v)
            marks = "".join(mark(7 + 13 * i, 8, v, "c%d" % l["_slot"], r=5) for i in range(k))
            cells += '<td><b>%d</b><svg viewBox="0 0 %d 16" width="%d" height="16" aria-hidden="true">%s</svg></td>' % (k, max(13 * k + 2, 2), max(13 * k + 2, 2), marks)
        rows += '<tr><th scope="row" class="c%dt">%s</th>%s</tr>' % (l["_slot"], e(l["name"]), cells)
    return ('<table class="tally"><thead><tr><td></td><th>Holds</th><th>Holds if</th><th>Falls</th></tr></thead><tbody>%s</tbody></table>' % rows)


def chip(a):
    v = a["verdict"]
    txt = VLABEL[v] + ((" " + a["condition"]) if v == "holds_if" else "")
    return '<span class="chip v-%s">%s</span>' % (v, e(txt))


def card(a, slot, weight=False):
    svg = '<svg viewBox="0 0 26 30" width="26" height="30" aria-hidden="true">%s</svg>' % mark(13, 12, a["verdict"], "c%d" % slot, cost=a.get("kind") == "cost")
    more = []
    for k, lab in (("mechanism", "How"), ("beneficiary", "Who"), ("evidence", "Evidence")):
        if a.get(k):
            more.append("<span><b>%s</b> %s</span>" % (lab, e(a[k])))
    attack = '<p class="attack"><b>Strongest attack</b> %s</p>' % e(a["attack"])
    # Budget rule: a conditional angle shows its condition; the attack behind it is one tap away.
    fold = a["verdict"] == "holds_if" and not weight
    detail = ""
    if not weight and (more or fold):
        detail = '<details class="more"><summary>%s</summary>%s<p>%s</p></details>' % (
            "the attack, how, who, evidence" if fold else "how, who, evidence", attack if fold else "", " · ".join(more))
    return ('<article class="angle v-%s%s" id="a-%s">%s<div><h4><span class="id">%s</span> %s%s</h4>%s%s%s</div></article>'
            % (a["verdict"], " weight" if weight else "", e(a["id"]), svg, e(a["id"]), e(a["angle"]),
               ' <span class="risk">cost or risk</span>' if a.get("kind") == "cost" else "",
               "" if fold else attack, chip(a), detail))


def build(d):
    validate(d)
    lenses = sorted(d["lenses"], key=lambda l: l.get("order", 99))
    slot = 0
    for l in lenses:
        if l.get("core", True):
            slot += 1
            l["_slot"] = min(slot, 5)
        else:
            l["_slot"] = 0
    by_lens = {l["id"]: [a for a in d["angles"] if a["lens"] == l["id"]] for l in lenses}
    A = {a["id"]: a for a in d["angles"]}
    L = {l["id"]: l for l in lenses}
    weight_ids = [w["id"] for w in d.get("weight", [])][:3]
    cnt = {v: sum(1 for a in d["angles"] if a["verdict"] == v) for v in VERDICTS}

    weight_html = "".join(
        '<article class="wcard"><p class="rank">%d</p>%s<p class="why">%s</p></article>'
        % (i + 1, card(A[w["id"]], L[A[w["id"]]["lens"]]["_slot"], True), e(w.get("why", "")))
        for i, w in enumerate(d.get("weight", [])[:3]))

    conf_parts = []
    for c in d.get("conflicts", []):
        g, k = A.get(c.get("gain")), A.get(c.get("cost"))
        box = lambda a, lab: ('<div class="cbox"><span class="lab">%s</span><b>%s · %s</b><span>%s</span></div>'
                              % (lab, e(a["id"]), e(L[a["lens"]]["name"]), e(a["angle"]))) if a else ""
        conf_parts.append('<div class="conflict">%s<div class="arrow"><span>is paid for by</span>'
                      '<svg viewBox="0 0 120 14" aria-hidden="true"><path d="M0 7h108M100 1l10 6-10 6" fill="none"/></svg></div>%s'
                      '<p>%s</p></div>' % (box(g, "Gain"), box(k, "Cost at a higher lens"), e(c.get("label", ""))))
    conf_html = "".join(conf_parts[:2])
    if len(conf_parts) > 2:
        conf_html += '<details class="fell"><summary>%d more conflicts</summary>%s</details>' % (len(conf_parts) - 2, "".join(conf_parts[2:]))
    if not conf_parts:
        conf_html = '<p class="lead">No lens-order conflict was found.</p>'
    np = d.get("non_payer")
    np_html = ""
    if np:
        ok = np.get("answered", True)
        np_html = ('<h3>The person who never pays</h3><div class="np%s"><p class="lab">%s</p><p><b>%s</b></p><p>%s</p>%s</div>'
                   % ("" if ok else " open", "Answered" if ok else "No answer yet — a gap in the plan", e(np.get("who", "")), e(np.get("can_now", "")),
                      '<p><a class="idchip" href="#a-%s">%s</a></p>' % (e(np["angle"]), e(np["angle"])) if np.get("angle") in A else ""))
    losers = "".join('<li><b>%s</b> %s</li>' % (e(x["who"]), e(x["how"])) for x in d.get("losers", []))

    map_html = ""
    for l in lenses:
        items = by_lens[l["id"]]
        if not items:
            continue
        c = {v: sum(1 for a in items if a["verdict"] == v) for v in VERDICTS}
        map_html += ('<section class="lens"><h3 class="c%dt">%s <small>%d hold · %d hold if · %d fall</small></h3>'
                     '<p class="lq">%s</p>%s</section>'
                     % (l["_slot"], e(l["name"]), c["holds"], c["holds_if"], c["falls"], e(l.get("question", "")),
                        "".join(card(a, l["_slot"]) for a in items if a["verdict"] != "falls")
                        + ('<details class="fell"><summary>%d fell under attack: %s. Show why</summary>%s</details>' % (
                            c["falls"], ", ".join(e(a["id"]) for a in items if a["verdict"] == "falls"),
                            "".join(card(a, l["_slot"]) for a in items if a["verdict"] == "falls")) if c["falls"] else "")))

    ids = lambda xs: "".join('<a class="idchip" href="#a-%s">%s</a>' % (e(x), e(x)) for x in xs if x in A)
    use = "".join('<tr><th scope="row">%s</th><td>%s</td><td>%s</td><td>%s</td></tr>'
                  % (e(u["audience"]), ids(u.get("use", [])), ids(u.get("avoid", [])), e(u.get("note", "")))
                  for u in d.get("use", []))
    change = "".join("<li>%s</li>" % e(x) for x in d.get("change", [])[:3])
    inv = "".join('<div class="inv"><b>%s</b><p><span>If the opposite were true</span> %s</p><p><span>How we would get there</span> %s</p></div>'
                  % (e(x["id"]), e(x["opposite"]), e(x["path"])) for x in d.get("inversions", [])[:3])

    pal = d.get("palette", {})
    pal_css = ":root{%s}" % "".join("--%s:%s;" % (k, v) for k, v in pal.items()
                                    if re.fullmatch(r"[a-z0-9-]+", k) and re.fullmatch(r"#[0-9A-Fa-f]{3,8}", v)) if pal else ""
    body = BODY % dict(
        title=e(d["title"]), byline=e(d.get("byline", "")), subject=e(d["subject"]), question=e(d["question"]),
        n=len(d["angles"]), holds=cnt["holds"], ifs=cnt["holds_if"], falls=cnt["falls"],
        hero=hero(d, lenses, by_lens, weight_ids), tally=tally(lenses, by_lens),
        weight=weight_html, nonpayer=np_html, conflicts=conf_html, losers=losers, map=map_html, use=use, change=change, inv=inv,
        frame=e(d.get("frame_critique", "")), source=e(d.get("source_limit", "")), status=e(d.get("status_note", "")))
    visible = re.sub(r"<details[\s\S]*?</details>", " ", re.sub(r"<details class=\"more\"[\s\S]*?</details>", " ", body))
    words = len(re.sub(r"<[^>]+>", " ", re.sub(r"<(svg|style)[\s\S]*?</\1>", " ", visible)).split())
    minutes = max(1, round(words / READ_WPM))
    page = PAGE % dict(title=e(d["title"]), css=CSS + pal_css, body=body.replace("{{MIN}}", str(minutes)))
    return page, words, minutes


CSS = """
:root{color-scheme:light;--bg:#fff;--card:#f4f6f8;--bd:#d6dbe3;--fg:#161b22;--mut:#5d646e;--faint:#81878f;--acc:#d64fb1;--acc-ink:#aa2b8a;
--g1:#3f8dda;--g2:#902632;--g3:#c17501;--g4:#623a91;--g5:#0da26b;--g0:#6a6f76}
@media (prefers-color-scheme:dark){:root{color-scheme:dark;--bg:#0d1014;--card:#13171e;--bd:#252c35;--fg:#e5e8ec;--mut:#a0a5ac;--faint:#767b82;--acc:#e06cc0;--acc-ink:#ee8fd3;
--g1:#5aa5ee;--g2:#d0606b;--g3:#dc9233;--g4:#9a78cc;--g5:#31ba84;--g0:#8d9299}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.5 system-ui,-apple-system,"Segoe UI",Arial,sans-serif}
main{max-width:1060px;margin:0 auto;padding:20px 18px 70px}a{color:inherit}
header h1{font-size:28px;line-height:1.2;margin:4px 0 6px}header p{margin:2px 0;color:var(--mut)}.by{font-size:13px}
.q{font-size:18px;color:var(--fg)!important;margin-top:10px!important}
nav{position:sticky;top:0;background:var(--bg);border-bottom:1px solid var(--bd);padding:8px 0;margin:14px 0 6px;display:flex;gap:16px;flex-wrap:wrap;font-size:14px;z-index:2}
nav a{text-decoration:none;color:var(--mut)}nav b{color:var(--fg)}nav .t{margin-left:auto;color:var(--faint)}
h2{font-size:21px;margin:34px 0 4px}h2 small{font-weight:400;font-size:13px;color:var(--faint);margin-left:8px}
.lead{color:var(--mut);margin:0 0 12px}
.glance{display:grid;grid-template-columns:minmax(0,1.55fr) minmax(0,1fr);gap:18px;align-items:start}
@media (max-width:820px){.glance{grid-template-columns:1fr}}
figure{margin:0;border:1px solid var(--bd);border-radius:10px;padding:10px;background:var(--bg)}figcaption{font-size:13px;color:var(--mut);margin-top:4px}
svg{max-width:100%;height:auto}.band{fill:var(--card);stroke:var(--bd)}.b1{fill:color-mix(in srgb,var(--g1) 9%,var(--bg))}.b2{fill:color-mix(in srgb,var(--g2) 7%,var(--bg))}.b3{fill:color-mix(in srgb,var(--g3) 8%,var(--bg))}.b4{fill:color-mix(in srgb,var(--g4) 8%,var(--bg))}.b5{fill:color-mix(in srgb,var(--g5) 8%,var(--bg))}
.band-added{fill:none;stroke:var(--bd);stroke-dasharray:3 4}.spoke{stroke:var(--bd)}
.c0{--c:var(--g0)}.c1{--c:var(--g1)}.c2{--c:var(--g2)}.c3{--c:var(--g3)}.c4{--c:var(--g4)}.c5{--c:var(--g5)}
.m-holds{fill:var(--c)}.m-if{fill:var(--bg);stroke:var(--c);stroke-width:2.6}.m-falls{stroke:var(--faint);stroke-width:2.4;stroke-linecap:round;fill:none}
.m-cost{fill:var(--fg)}.halo{fill:none;stroke:var(--acc);stroke-width:2.5}
.mid{font-size:10.5px;fill:var(--mut);text-anchor:middle}.bandname{font-size:12px;font-weight:700;letter-spacing:.08em;text-anchor:middle;fill:var(--fg)}
.bandsub{font-size:10px;fill:var(--faint);text-anchor:middle}.addname{font-size:12px;fill:var(--mut)}
.c0t{color:var(--fg)}.c1t,.c2t,.c3t,.c4t,.c5t{color:var(--fg)}
.key{display:flex;gap:14px;flex-wrap:wrap;font-size:13px;color:var(--mut);margin:6px 2px 0}.key span{display:inline-flex;align-items:center;gap:5px}
.count{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-bottom:12px}.count div{border:1px solid var(--bd);border-radius:10px;padding:10px 12px;background:var(--card)}
.count b{display:block;font-size:30px;line-height:1.1}.count span{font-size:13px;color:var(--mut)}
.tally{border-collapse:collapse;width:100%;font-size:13px}.tally th{text-align:left;font-weight:600;padding:5px 6px}.tally thead th{color:var(--mut);font-weight:500}
.tally td{padding:5px 6px;border-top:1px solid var(--bd);white-space:nowrap}.tally td b{display:inline-block;min-width:16px;vertical-align:3px}
.wgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:12px}.wcard{border:2px solid var(--acc);border-radius:10px;padding:10px 12px;position:relative}
.wcard .rank{position:absolute;top:-13px;left:12px;margin:0;background:var(--acc);color:#fff;border-radius:99px;width:26px;height:26px;text-align:center;font-weight:700;line-height:26px}
.wcard .angle{border:0;padding:6px 0 0;background:none}.wcard .why{margin:6px 0 0;font-size:14px;color:var(--mut)}
.angle{display:grid;grid-template-columns:26px 1fr;gap:10px;border:1px solid var(--bd);border-radius:8px;padding:9px 11px;margin:7px 0;background:var(--bg)}
.angle h4{margin:0;font-size:15.5px;font-weight:600}.angle .id{font-weight:700;color:var(--mut);margin-right:4px}.angle p{margin:4px 0 0;font-size:14px}
.angle .attack b,.angle .more b{font-weight:600;color:var(--mut);font-size:12px;text-transform:uppercase;letter-spacing:.04em;margin-right:4px}
.more{color:var(--mut);font-size:13px;margin-top:5px}.more summary{cursor:pointer;font-size:12px}.more p{font-size:13px}
.fell{margin:8px 0}.fell>summary{cursor:pointer;font-size:14px;color:var(--mut);padding:6px 0}.angle.v-falls{background:var(--card)}.angle.v-falls h4{color:var(--mut);text-decoration:line-through;text-decoration-thickness:1px}
.angle.weight{border-color:var(--acc)}.risk{font-size:11px;border:1px solid var(--fg);border-radius:4px;padding:0 5px;margin-left:6px;white-space:nowrap;font-weight:500}
.chip{display:inline-block;margin-top:6px;font-size:13px;padding:2px 9px;border-radius:6px;border:1.5px solid var(--fg)}
.chip.v-holds{background:var(--fg);color:var(--bg);font-weight:600}.chip.v-holds_if{border-style:dashed}.chip.v-falls{border-color:var(--faint);color:var(--mut)}
.conflict{display:grid;grid-template-columns:1fr 130px 1fr;gap:8px;align-items:center;margin:10px 0}.conflict p{grid-column:1/-1;margin:0;font-size:14px;color:var(--mut)}
@media (max-width:700px){.conflict{grid-template-columns:1fr}.arrow svg{transform:rotate(90deg);width:60px}}
.cbox{border:1px solid var(--bd);border-radius:8px;padding:8px 10px;background:var(--card);font-size:14px;display:flex;flex-direction:column}.cbox .lab{font-size:11px;text-transform:uppercase;letter-spacing:.05em;color:var(--mut)}
.arrow{text-align:center;font-size:12.5px;color:var(--acc-ink);font-weight:600}.arrow svg{display:block;width:120px;margin:2px auto 0;stroke:var(--acc);stroke-width:2}
.np{border:2px solid var(--fg);border-radius:10px;padding:8px 14px;max-width:720px}.np.open{border-style:dashed}.np p{margin:3px 0}.np .lab{font-size:11px;text-transform:uppercase;letter-spacing:.05em;color:var(--mut)}
.losers{margin:6px 0 0;padding-left:18px}.losers li{margin:3px 0}
.lens h3{font-size:18px;margin:26px 0 0;border-bottom:2px solid var(--fg);padding-bottom:3px}.lens h3 small{font-weight:400;font-size:13px;color:var(--mut);margin-left:8px}.lq{margin:4px 0 8px;color:var(--mut);font-style:italic}
.use{border-collapse:collapse;width:100%;font-size:14px}.use th,.use td{border-top:1px solid var(--bd);padding:7px 8px;text-align:left;vertical-align:top}.use thead th{color:var(--mut);font-weight:500;border-top:0}
.idchip{display:inline-block;border:1px solid var(--bd);border-radius:5px;padding:0 6px;margin:1px 3px 1px 0;font-size:12.5px;text-decoration:none;background:var(--card)}
.two{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px}.change{padding-left:20px;margin:6px 0}.change li{margin:5px 0}
.inv{border-left:3px solid var(--bd);padding:2px 0 2px 12px;margin:10px 0}.inv p{margin:3px 0;font-size:14px}.inv span{display:block;font-size:11px;text-transform:uppercase;letter-spacing:.05em;color:var(--mut)}
.note{font-size:13px;color:var(--mut);border-top:1px solid var(--bd);margin-top:34px;padding-top:10px}
@media print{nav{position:static}.angle,.wcard,figure{break-inside:avoid}}
"""

BODY = """<header><p class="by">Perspective map · %(byline)s</p><h1>%(title)s</h1><p>%(subject)s</p><p class="q">%(question)s</p></header>
<nav aria-label="Sections"><a href="#glance"><b>1</b> Glance</a><a href="#weight"><b>2</b> What carries weight</a><a href="#map"><b>3</b> The map</a><a href="#use"><b>4</b> Use it</a><span class="t">about {{MIN}} min to read</span></nav>
<section id="glance"><h2>At a glance <small>10 seconds</small></h2>
<div class="glance"><figure>%(hero)s
<div class="key"><span><svg width="16" height="16"><circle cx="8" cy="8" r="6" fill="currentColor"/></svg>holds</span><span><svg width="16" height="16"><circle cx="8" cy="8" r="5" fill="none" stroke="currentColor" stroke-width="2.4"/></svg>holds if a condition is met</span><span><svg width="16" height="16"><path d="M3 3l10 10M3 13L13 3" stroke="currentColor" stroke-width="2.2"/></svg>falls</span><span><svg width="16" height="16"><path d="M4 5h8l-4 6z" fill="currentColor"/></svg>a cost or risk</span><span><svg width="18" height="18"><circle cx="9" cy="9" r="7" fill="none" stroke="var(--acc)" stroke-width="2.4"/></svg>carries real weight</span></div>
<figcaption>Every angle sits in its lens. The first-ranked lens is the centre; added lenses form the outer ring. Shape shows the verdict. Select a mark to jump to the angle.</figcaption></figure>
<div><div class="count"><div><b>%(holds)d</b><span>hold</span></div><div><b>%(ifs)d</b><span>hold if</span></div><div><b>%(falls)d</b><span>fall</span></div></div>
<p class="lead">%(n)d angles were listed and every one was attacked. A surviving angle is a claim worth testing, not a finding.</p>%(tally)s</div></div></section>
<section id="weight"><h2>What carries weight <small>1 minute</small></h2>
<div class="wgrid">%(weight)s</div>%(nonpayer)s
<h3>Where a gain is paid for at a higher lens</h3>%(conflicts)s
<h3>Who is worse off</h3><ul class="losers">%(losers)s</ul></section>
<section id="map"><h2>The map <small>every angle, its strongest attack, its verdict</small></h2>%(map)s</section>
<section id="use"><h2>Use it</h2><div class="two"><div><h3>Where each angle may be used</h3>
<table class="use"><thead><tr><th>Audience</th><th>Use</th><th>Do not use</th><th>Note</th></tr></thead><tbody>%(use)s</tbody></table></div>
<div><h3>Three facts that would change this map</h3><ol class="change">%(change)s</ol></div></div>
<div class="two"><div><h3>If the strongest angles were wrong</h3>%(inv)s</div><div><h3>What this frame flatters and hides</h3><p>%(frame)s</p></div></div>
<p class="note">%(source)s %(status)s This map gives no recommendation on the underlying decision.</p></section>"""

PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title><style>%(css)s</style></head><body><main>%(body)s</main></body></html>
"""

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    src = sys.argv[1]
    dst = sys.argv[2] if len(sys.argv) > 2 else re.sub(r"\.json$", "", src) + ".html"
    with open(src, encoding="utf-8") as f:
        data = json.load(f)
    page, words, minutes = build(data)
    with open(dst, "w", encoding="utf-8", newline="\n") as f:
        f.write(page)
    print("wrote %s  (%d angles, %d words, about %d min)" % (dst, len(data["angles"]), words, minutes))
    if not data.get("non_payer"):
        print("NOTE: no 'non_payer' block. With the default lens set, name the person who never pays (lenses.md section 1).")
    if minutes > BUDGET_MIN:
        print("WARNING: over the %d-minute reading budget. Shorten angle, attack and condition text." % BUDGET_MIN)
