#!/usr/bin/env python3
"""toc_reference.py — NORMATIVE reference implementation of schema.md
§ Panorama and § Table of Contents (visual) geometry and markup.

The contract prose in schema.md and this file must agree — divergence is a
defect: fix whichever one is wrong, in the same change. The generator that
Phase 2 actually runs may be this file or a faithful re-implementation, but
"faithful" is measured against BOTH the prose and this code.

Everything is derived from atlas.json. Static SVG renders complete without
JS (every mark a plain <a>); JS adds only hover/focus relation edges, the
filter and the theme toggle. Self-contained: inline CSS, no webfont, no
network. Palette: Phos 1.0.0 (palette.md / phos-palette.css, in this
directory), slots keyed to FROZEN group_order position.
"""
import html as _html
import json
import math
import os
import re
from urllib.parse import quote

HERE = os.path.dirname(os.path.abspath(__file__))
PHOS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'phos-palette.css')

KIND_ORDER = ['input', 'output', 'artifact', 'external', 'reference', 'person']
KIND_TITLE = {'input': 'Inputs', 'output': 'Outputs', 'artifact': 'Artefacts',
              'external': 'External', 'reference': 'References', 'person': 'People'}
KIND_RX = {'output': '0', 'external': '2px', 'artifact': '5px',
           'input': '9px', 'reference': '13px', 'person': '999px'}
# the same injective ladder scaled for the Panorama's 13px marks
KIND_RX_SVG = {'output': 0, 'external': 1.5, 'artifact': 3, 'input': 5, 'reference': 6.5, 'person': 7}
ST_DASH = {'superseded': '7 4', 'draft': '2 3', 'unknown': '9 3 2 3'}
ST_OP = {'superseded': '0.45', 'unknown': '0.65'}


def e(s):
    return _html.escape(str(s if s is not None else ''), quote=True)


def href(link):
    """The documented link-base rule: nodes[].link is project-root-relative,
    this file sits in Outputs/, so relative paths lift with ../ ."""
    if re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*://', link) or link.startswith('/') or link.startswith('#'):
        return link
    return '../' + link


def phos_block():
    css = open(PHOS, encoding='utf-8').read()
    return css[css.index(':root {'):].rstrip()


def bearing_xy(cx, cy, r, deg):
    """deg measured clockwise from 12 o'clock."""
    t = math.radians(deg)
    return cx + r * math.sin(t), cy - r * math.cos(t)


def fmt(v):
    return ('%.1f' % v).rstrip('0').rstrip('.')


def thread_form(t):
    """now.open_threads entry: plain string (open) or {text, status}."""
    if isinstance(t, dict):
        return str(t.get('text', '')), (t.get('status', 'open') == 'resolved')
    return str(t), False


# ===========================================================================
# PANORAMA
# ===========================================================================
def build_panorama(d):
    meta, frame, now, m, lay, story = d['meta'], d['frame'], d['now'], d['map'], d['layout'], d['story']
    by_id = {n['id']: n for n in m['nodes']}
    glabel = {g['id']: g['label'] for g in m['groups']}
    gorder, norder = lay['group_order'], lay['node_order']
    hues = lay.get('hues', {})
    beats = list(reversed(story['beats']))          # stored newest-first; ring wants oldest-first
    threads = [thread_form(t) for t in now.get('open_threads', [])]
    guards = frame.get('guardrails', [])

    # Phos slots by FROZEN position
    def slot(gid):
        if gid in hues and hues[gid] is None:
            return 0
        pos = gorder.index(gid) + 1
        return pos if pos <= 5 else 0

    CX, CY, R = 500.0, 445.0, 310.0
    NOTCH = 28.0            # degrees reserved at 12 o'clock for the NOW sector
    svg = []
    A = svg.append

    nbeats = len(beats)
    start, sweep = NOTCH / 2 + 4, 360 - NOTCH - 8
    def beat_bearing(i):
        return 180.0 if nbeats <= 1 else start + i * sweep / (nbeats - 1)
    beat_pos = {b['id']: bearing_xy(CX, CY, R, beat_bearing(i)) for i, b in enumerate(beats)}

    # role="group", not "img": the figure is a cluster of real links, and an
    # img role would flatten them away from assistive tech. The accessible name
    # is the figcaption (aria-labelledby); each <a> keeps its own <title>.
    A('<svg viewBox="0 0 1000 886" role="group" aria-labelledby="pan-cap" '
      'preserveAspectRatio="xMidYMid meet">')
    A('<defs><marker id="par" viewBox="0 0 9 9" refX="8" refY="4.5" markerWidth="8" markerHeight="8" '
      'markerUnits="userSpaceOnUse" orient="auto-start-reverse">'
      '<path d="M0,0 L9,4.5 L0,9 z" fill="currentColor"></path></marker></defs>')

    # ---- family wedges + artefact nodes (episodic interior) ------------------
    members = {g: [by_id[i] for i in norder if i in by_id and by_id[i]['group'] == g] for g in gorder}
    total = sum(max(len(members[g]), 2) for g in gorder) or 1
    spans, acc = {}, 0.0
    for g in gorder:
        spans[g] = max(len(members[g]), 2) / total * 360.0
    A('<g class="pn-wedges">')
    node_pos = {}
    wstart = 0.0
    for gid in gorder:
        span, gut = spans[gid], 2.5
        a0, a1 = wstart + gut, wstart + span - gut
        # annular band r 140..282
        x0o, y0o = bearing_xy(CX, CY, 282, a0); x1o, y1o = bearing_xy(CX, CY, 282, a1)
        x0i, y0i = bearing_xy(CX, CY, 140, a1); x1i, y1i = bearing_xy(CX, CY, 140, a0)
        large = 1 if (a1 - a0) > 180 else 0
        A('<path class="wedge gs%s" d="M%s,%s A282,282 0 %d 1 %s,%s L%s,%s A140,140 0 %d 0 %s,%s Z"></path>'
          % (slot(gid) or 'N', fmt(x0o), fmt(y0o), large, fmt(x1o), fmt(y1o),
             fmt(x0i), fmt(y0i), large, fmt(x1i), fmt(y1i)))
        # family label near the hub, centred on the wedge's bearing — inside the
        # innermost node arc so it can never collide with a node label; the
        # swatch sits centred above the text and carries the hue
        mid = (a0 + a1) / 2
        lx, ly = bearing_xy(CX, CY, 86, mid)
        A('<g class="famlab gs%s"><rect x="%s" y="%s" width="9" height="9" rx="2" class="famsw"></rect>'
          '<text x="%s" y="%s" text-anchor="middle">%s</text></g>'
          % (slot(gid) or 'N', fmt(lx - 4.5), fmt(ly - 16), fmt(lx), fmt(ly + 4),
             e(clip(short_family(glabel.get(gid, gid)), 20))))
        # nodes on one or two concentric arcs
        mem = members[gid]
        n = len(mem)
        for i, nd in enumerate(mem):
            two = n > 4
            r = (252 if i % 2 == 0 else 203) if two else 235
            a = a0 + (i + 0.5) * (a1 - a0) / n
            x, y = bearing_xy(CX, CY, r, a)
            node_pos[nd['id']] = (x, y)
            target = href(nd['link']) if nd.get('link') else 'atlas.html#ego=%s' % quote(str(nd['id']), safe='')
            st = nd.get('status', 'active')
            dash = ST_DASH.get(st)
            op = ST_OP.get(st)
            A('<a href="%s" class="pn-node gs%s" data-node="%s">' % (e(target), slot(gid) or 'N', e(nd['id'])))
            A('<rect class="nmark" x="%s" y="%s" width="13" height="13" rx="%s"%s%s></rect>'
              % (fmt(x - 6.5), fmt(y - 6.5), KIND_RX_SVG.get(nd.get('kind', 'artifact'), 3),
                 ' stroke-dasharray="%s"' % dash if dash else '',
                 ' opacity="%s"' % op if op else ''))
            if nd.get('delta'):
                A('<circle class="ndelta" cx="%s" cy="%s" r="3"></circle>' % (fmt(x + 8), fmt(y - 8)))
            A('<text class="nlab" x="%s" y="%s" text-anchor="middle">%s</text>'
              % (fmt(x), fmt(y + (17 if (not two or i % 2 == 0) else -12)),
                 e(clip(nd.get('label', nd['id']), 14))))
            A('<title>%s — %s · %s · %s%s</title>'
              % (e(nd.get('label', nd['id'])), e(nd.get('kind', 'artifact')), e(st),
                 e(glabel.get(gid, gid)), e(' — ' + nd['desc'] if nd.get('desc') else '')))
            A('</a>')
        wstart += span
    A('</g>')

    # ---- edge layer: empty by default, filled on hover/focus by JS -----------
    A('<g id="pn-edges" aria-hidden="true"></g>')

    # ---- chronology ring ------------------------------------------------------
    rx0, ry0 = bearing_xy(CX, CY, R, start)
    rx1, ry1 = bearing_xy(CX, CY, R, start + sweep)
    A('<g class="pn-ring">')
    A('<path class="ringarc" d="M%s,%s A%s,%s 0 1 1 %s,%s"></path>' % (fmt(rx0), fmt(ry0), fmt(R), fmt(R), fmt(rx1), fmt(ry1)))
    # replaces arrows first (under the beat marks)
    for i, b in enumerate(beats):
        rep = b.get('replaces')
        if rep and rep in beat_pos:
            x1, y1 = beat_pos[rep]; x2, y2 = beat_pos[b['id']]
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            # bow the chord toward the centre so it never hugs the ring
            bx, by = CX + (mx - CX) * 0.72, CY + (my - CY) * 0.72
            A('<path class="replaces" d="M%s,%s Q%s,%s %s,%s" marker-end="url(#par)">'
              '<title>%s replaces %s</title></path>'
              % (fmt(x1), fmt(y1), fmt(bx), fmt(by), fmt(x2), fmt(y2), e(b['id']), e(rep)))
    for i, b in enumerate(beats):
        x, y = beat_pos[b['id']]
        a = beat_bearing(i)
        st = b.get('status')                      # optional, decision beats
        failure = b.get('type') == 'failure'
        cls = 'beat'
        if failure:
            cls += ' bfail'
        A('<a href="atlas.html#beat-%s" class="%s">' % (e(b['id']), cls))
        if st == 'deferred':
            # half-filled disc: ink half + hollow half
            A('<circle class="bdot hollow" cx="%s" cy="%s" r="7.5"></circle>' % (fmt(x), fmt(y)))
            A('<path class="bhalf" d="M%s,%s a7.5,7.5 0 0 1 0,15 z"></path>' % (fmt(x), fmt(y - 7.5)))
        else:
            hollow = (st == 'rejected') or failure
            A('<circle class="bdot%s" cx="%s" cy="%s" r="7.5"></circle>'
              % (' hollow' if hollow else '', fmt(x), fmt(y)))
        if b.get('branch'):
            tx1, ty1 = bearing_xy(CX, CY, R + 9, a)
            tx2, ty2 = bearing_xy(CX, CY, R + 21, a + 4)
            A('<line class="btick" x1="%s" y1="%s" x2="%s" y2="%s"></line>' % (fmt(tx1), fmt(ty1), fmt(tx2), fmt(ty2)))
        A('<title>%s · %s · %s (%s%s)</title>'
          % (e(b['id']), e(b.get('date', 'undated')), e(b.get('what', '')), e(b.get('type', 'beat')),
             e(' · ' + st if st else '')))
        A('</a>')
        if i == 0 or (i + 1) % 5 == 0:            # sparse numbering: 1, 5, 10 …
            nx, ny = bearing_xy(CX, CY, R - 22, a)
            A('<text class="bnum" x="%s" y="%s" text-anchor="middle">%d</text>' % (fmt(nx), fmt(ny + 3), i + 1))
    A('</g>')

    # ---- semantic exterior: guardrail diamonds --------------------------------
    A('<g class="pn-sem">')
    seen_bearing = {}
    orphan_i = 0
    for g in guards:
        ob = g.get('origin_beat')
        if ob and ob in beat_pos:
            i = next(i for i, b in enumerate(beats) if b['id'] == ob)
            a = beat_bearing(i)
            bump = seen_bearing.get(ob, 0)
            seen_bearing[ob] = bump + 1
            a += bump * 7                         # two guardrails on one beat fan apart
            x, y = bearing_xy(CX, CY, 352, a)
            bx, by = beat_pos[ob]
            ex, ey = bearing_xy(CX, CY, R + 9.5, a)
            dx, dy = bearing_xy(CX, CY, 343, a)
            A('<line class="gconn" x1="%s" y1="%s" x2="%s" y2="%s"></line>' % (fmt(ex), fmt(ey), fmt(dx), fmt(dy)))
        else:
            # no origin beat: ambient rule — parked beside the NOW notch, no connector
            a = -NOTCH / 2 - 8 - orphan_i * 9
            orphan_i += 1
            x, y = bearing_xy(CX, CY, 352, a)
        lx, ly = bearing_xy(CX, CY, 374, a)
        anchor = 'start' if (a % 360) < 180 else 'end'
        A('<a href="atlas.html#guard-%s" class="pn-guard">' % e(g['id']))
        A('<rect class="gdiamond" x="%s" y="%s" width="11" height="11" transform="rotate(45 %s %s)"></rect>'
          % (fmt(x - 5.5), fmt(y - 5.5), fmt(x), fmt(y)))
        A('<text class="glab" x="%s" y="%s" text-anchor="%s">%s</text>'
          % (fmt(lx), fmt(ly + 3.5), 'middle' if abs(((a + 180) % 360) - 180) < 14 else anchor, e(g['id'])))
        A('<title>%s — %s%s</title>' % (e(g['id']), e(g.get('rule', '')),
          e(' (origin: %s)' % ob if ob else ' (origin not established)')))
        A('</a>')
    # ---- semantic exterior: NOW sector ----------------------------------------
    if threads:
        tx, ty = CX, CY - R - 56
        A('<text class="nowlab" x="%s" y="%s" text-anchor="middle">NOW</text>' % (fmt(tx), fmt(ty - 16)))
        tn = len(threads)
        for i, (text, resolved) in enumerate(threads):
            x = CX + (i - (tn - 1) / 2.0) * 19
            A('<a href="atlas.html#now" class="pn-thread">'
              '<rect class="tsq%s" x="%s" y="%s" width="11" height="11"></rect>'
              '<title>%s thread — %s</title></a>'
              % (' hollow' if resolved else '', fmt(x - 5.5), fmt(ty - 5.5),
                 'resolved' if resolved else 'open', e(clip(text, 110))))
    A('</g>')
    A('</svg>')
    return '\n'.join(svg), node_pos


def short_family(label):
    return label.split(' - ')[0].split(' — ')[0]


def clip(s, n):
    s = str(s or '')
    return s if len(s) <= n else s[:n - 1] + '…'


# ===========================================================================
# PAGE
# ===========================================================================
CSS_COMPONENTS = """
*{box-sizing:border-box}
/* an author display rule would otherwise defeat the hidden attribute — and the
   filter/toggle MUST stay invisible with scripting off */
[hidden]{display:none !important}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--fg);
  font:15px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
  font-variant-numeric:tabular-nums}
.wrap{max-width:1080px;margin:0 auto;padding:30px 22px 72px}
a{color:var(--acc-ink)}
a:focus-visible,input:focus-visible,button:focus-visible{outline:2px solid var(--acc);
  outline-offset:2px;border-radius:3px}
code,.path{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,"Liberation Mono",monospace;
  font-size:.92em}
button{font:inherit;color:inherit;background:var(--card);border:1px solid var(--bd);
  border-radius:6px;padding:3px 10px;cursor:pointer}
button:hover{border-color:var(--acc)}

/* masthead */
.mast{display:flex;gap:14px;align-items:flex-start;justify-content:space-between;flex-wrap:wrap}
.eyebrow{font-size:11px;letter-spacing:.13em;text-transform:uppercase;color:var(--faint);margin:0 0 9px}
h1{font-size:clamp(27px,4.2vw,38px);line-height:1.12;letter-spacing:-.022em;font-weight:650;
  margin:0 0 10px;text-wrap:balance}
.lede{margin:0;max-width:64ch;color:var(--mut);font-size:15.5px;line-height:1.5}
.stats{margin:14px 0 0;font-size:13px;color:var(--mut);display:flex;flex-wrap:wrap;gap:4px 8px;align-items:baseline}
.stats a{color:inherit;text-decoration-color:var(--bd);text-underline-offset:2px}
.stats a:hover{color:var(--fg);text-decoration-color:var(--acc)}
.stats b{font-weight:650;color:var(--fg)}
.stats .dot{color:var(--faint)}
.evergreen{margin:8px 0 0;font-size:12px;color:var(--faint);font-style:italic}
.rule{height:1px;background:var(--bd);border:0;margin:26px 0}

/* panorama */
figure.pan{margin:0;padding:0}
figure.pan svg{display:block;width:100%;max-width:860px;height:auto;margin:0 auto;color:var(--mut)}
/* below 600px the figure pans sideways at a readable minimum width -
   phone labels are scrolled to, never microscopic */
@media (max-width:600px){figure.pan{overflow-x:auto}figure.pan svg{min-width:640px}}
figure.pan figcaption{margin:8px auto 0;font-size:12.5px;color:var(--mut);max-width:78ch;text-align:center}
figure.pan figcaption .disc{color:var(--mut);font-style:italic}
.pn-wedges .wedge{fill:var(--gf,var(--g0f));stroke:none}
.famlab text{font-size:11px;font-weight:600;fill:var(--fg)}
.famlab .famsw{fill:var(--gf);stroke:var(--gs);stroke-width:1.2}
.pn-node .nmark{fill:var(--gf);stroke:var(--gs);stroke-width:1.6}
.pn-node:hover .nmark,.pn-node:focus .nmark{stroke-width:3}
.pn-node .nlab{font-size:9.5px;fill:var(--fg)}
.pn-node .ndelta{fill:var(--acc)}
.ringarc{fill:none;stroke:var(--bd);stroke-width:2.5}
.beat .bdot{fill:var(--fg);stroke:var(--fg);stroke-width:1.6}
.beat .bdot.hollow{fill:var(--bg)}
.beat .bhalf{fill:var(--fg)}
.beat.bfail .bdot{stroke-dasharray:3 2.4}
.beat:hover .bdot,.beat:focus .bdot{stroke-width:3;stroke:var(--acc)}
.btick{stroke:var(--fg);stroke-width:1.6}
.bnum{font-size:10px;fill:var(--faint)}
/* replaces arcs are DASHED and bow through the interior; guardrail
   connectors are solid radial hairlines - never confusable */
.replaces{fill:none;stroke:var(--fg);stroke-width:1.2;opacity:.55;color:var(--fg);
  stroke-dasharray:6 4}
.gconn{stroke:var(--faint);stroke-width:1}
.gdiamond{fill:var(--bg);stroke:var(--fg);stroke-width:1.6}
.pn-guard:hover .gdiamond,.pn-guard:focus .gdiamond{stroke-width:3;stroke:var(--acc)}
.glab{font-size:10px;fill:var(--mut)}
.nowlab{font-size:10.5px;letter-spacing:.12em;fill:var(--faint)}
.tsq{fill:var(--fg);stroke:var(--fg);stroke-width:1.4}
.tsq.hollow{fill:var(--bg)}
.pn-thread:hover .tsq,.pn-thread:focus .tsq{stroke:var(--acc);stroke-width:2.6}
#pn-edges{pointer-events:none}
#pn-edges path{fill:none;stroke:var(--fg);stroke-width:1.3;marker-end:url(#par);color:var(--fg)}
#pn-edges .vbg{fill:var(--bg);stroke:var(--bd);stroke-width:.8;rx:3}
#pn-edges .vtx{font-size:10.5px;fill:var(--fg);font-style:italic}

/* quick links */
h2{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--faint);
  font-weight:650;margin:0 0 12px}
.qgroup{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:0 0 10px}
.qlab{font-size:11.5px;color:var(--faint);min-width:74px}
.chip{display:inline-flex;align-items:baseline;gap:6px;padding:5px 11px;border:1px solid var(--bd);
  border-radius:7px;background:var(--card);text-decoration:none;font-size:13px;color:var(--fg);
  box-shadow:var(--shadow)}
.chip:hover{border-color:var(--acc)}
.chip .k{color:var(--faint);font-size:11px;letter-spacing:.04em}
.chip.primary{border-color:var(--fg);font-weight:600}

/* family cards */
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(330px,1fr));gap:16px;align-items:start}
.fam{border:1px solid var(--bd);border-left:4px solid var(--gs,var(--g0));border-radius:10px;
  background:var(--card);overflow:hidden;box-shadow:var(--shadow)}
.fam>header{padding:13px 15px 11px;background:var(--gf,var(--g0f));border-bottom:1px solid var(--bd)}
.fam h3{margin:0;font-size:15.5px;font-weight:650;letter-spacing:-.01em;text-wrap:balance}
.fam .meta{margin:4px 0 0;font-size:11.5px;color:var(--mut)}
.rows{list-style:none;margin:0;padding:0}
.rows li{padding:9px 15px 10px;border-top:1px solid var(--bd)}
.rows li:first-child{border-top:0}
.rows li:target{outline:2px solid var(--acc);outline-offset:-2px}
.rname{display:flex;flex-wrap:wrap;gap:7px;align-items:baseline}
.rname a{font-weight:600;font-size:14px;color:var(--fg);text-decoration-color:var(--bd);
  text-underline-offset:2px}
.rname a:hover{text-decoration-color:var(--acc)}
.rname .nolink{font-weight:600;font-size:14px;color:var(--mut)}
.rdesc{margin:3px 0 0;font-size:12.5px;color:var(--mut);line-height:1.45}
.rpath{margin:2px 0 0;font-size:11.5px;color:var(--faint)}
.kind{font-size:10px;letter-spacing:.07em;text-transform:uppercase;color:var(--mut);
  border:1px solid var(--mut);padding:0 6px;line-height:1.7;white-space:nowrap}
.st{font-size:11px;color:var(--mut);border-bottom:2px solid var(--mut);padding-bottom:1px}
.st.unknown{border-bottom-style:dashed;font-style:italic} .st.draft{border-bottom-style:dotted}
.st.superseded{border-bottom-style:double}
.nofile{font-size:10.5px;color:var(--faint);border:1px dashed var(--faint);border-radius:3px;
  padding:0 5px;line-height:1.7;white-space:nowrap}
.delta{font-size:10px;letter-spacing:.06em;text-transform:uppercase;color:var(--fg);
  border:3px double var(--acc);border-radius:999px;padding:0 7px;line-height:1.7;background:var(--code)}

/* by-kind strip */
.kinds{border:1px solid var(--bd);border-radius:10px;background:var(--card);padding:4px 16px 14px}
.kindrow{display:flex;flex-wrap:wrap;gap:6px 10px;align-items:baseline;
  padding:11px 0 0;border-top:1px solid var(--bd)}
.kindrow:first-of-type{border-top:0}
.kindrow>.kh{flex:0 0 108px;font-size:11.5px;letter-spacing:.07em;text-transform:uppercase;
  color:var(--mut);font-weight:650}
.kindrow>.kh span{color:var(--faint);font-weight:400;letter-spacing:0;text-transform:none}
.kindrow a{font-size:12.5px;color:var(--mut);text-decoration-color:var(--bd)}
.kindrow a:hover{color:var(--fg);text-decoration-color:var(--acc)}

/* filter */
.filterbar{display:flex;gap:10px;align-items:center;margin:0 0 16px}
.filterbar input{font:inherit;font-size:13.5px;padding:6px 11px;border:1px solid var(--bd);
  border-radius:7px;background:var(--bg);color:var(--fg);width:240px}
.filterbar .hint{font-size:11.5px;color:var(--faint)}
.is-hidden{display:none}
footer{margin:44px 0 0;padding:18px 0 0;border-top:1px solid var(--bd);
  font-size:12px;color:var(--faint);display:flex;flex-wrap:wrap;gap:4px 16px}

@media (max-width:560px){ .qlab{min-width:100%} .kindrow>.kh{flex:0 0 100%} }
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}

@media print{
  :root,:root[data-theme="dark"]{--bg:#fff;--card:#fff;--code:#fff;--bd:#999;--fg:#000;
    --mut:#333;--faint:#555;--acc:#000;--acc-ink:#000;--shadow:none}
  .filterbar,#themebtn{display:none}
  .wrap{max-width:none;padding:0}
  .grid{display:block}
  .fam{break-inside:avoid;page-break-inside:avoid;margin:0 0 12px}
  a{text-decoration:none}
  .rows li{break-inside:avoid;page-break-inside:avoid}
}
"""

PAGE_JS = """
/* Progressive enhancement only — the page is complete without any of this.
   (1) theme toggle; (2) filter; (3) relation edges on hover/focus of a
   Panorama artefact node. Edges are NOT drawn by default: the 2026-Sep
   bake-off established that an always-on mesh at hub scale occludes itself.
   Panorama = navigate + glance; the atlas Map = interrogate relations. */
(function () {
  'use strict';
  /* ---- theme toggle (System → Light → Dark) ---- */
  var btn = document.getElementById('themebtn');
  var MODES = ['system', 'light', 'dark'];
  function readMode() {
    try { var v = localStorage.getItem('atlas-theme'); return MODES.indexOf(v) > 0 ? v : 'system'; }
    catch (err) { return 'system'; }
  }
  function applyMode(m) {
    if (m === 'system') document.documentElement.removeAttribute('data-theme');
    else document.documentElement.setAttribute('data-theme', m);
    if (btn) btn.textContent = 'Theme: ' + m;
  }
  if (btn) {
    btn.hidden = false;
    btn.addEventListener('click', function () {
      var next = MODES[(MODES.indexOf(readMode()) + 1) % MODES.length];
      try { localStorage.setItem('atlas-theme', next); } catch (err) {}
      applyMode(next);
    });
    applyMode(readMode());
  }

  /* ---- filter ---- */
  var q = document.getElementById('filter');
  if (q) {
    var rows = Array.prototype.slice.call(document.querySelectorAll('.rows > li'));
    var fams = Array.prototype.slice.call(document.querySelectorAll('.fam'));
    var count = document.getElementById('filtercount');
    document.getElementById('filterbar').hidden = false;
    var run = function () {
      var v = q.value.trim().toLowerCase(), on = v.length >= 2, shown = 0;
      rows.forEach(function (r) {
        var hit = !on || r.getAttribute('data-search').indexOf(v) >= 0;
        r.classList.toggle('is-hidden', !hit);
        if (hit) shown++;
      });
      fams.forEach(function (f) {
        var any = f.querySelectorAll('.rows > li:not(.is-hidden)').length > 0;
        f.classList.toggle('is-hidden', on && !any);
      });
      count.textContent = on ? shown + ' of ' + rows.length + ' shown' : '';
    };
    q.addEventListener('input', run);
    q.addEventListener('search', run);
  }

  /* ---- Panorama hover/focus edges ---- */
  var EDGES = JSON.parse(document.getElementById('pn-data').textContent);
  var layer = document.getElementById('pn-edges');
  var pos = {};
  Array.prototype.forEach.call(document.querySelectorAll('a.pn-node[data-node]'), function (a) {
    var r = a.querySelector('.nmark');
    pos[a.getAttribute('data-node')] = [
      parseFloat(r.getAttribute('x')) + 6.5, parseFloat(r.getAttribute('y')) + 6.5];
  });
  var SVGNS = 'http://www.w3.org/2000/svg';
  function sv(t, at) { var n = document.createElementNS(SVGNS, t); for (var k in at) n.setAttribute(k, at[k]); return n; }
  function clearEdges() { while (layer.firstChild) layer.removeChild(layer.firstChild); }
  function drawEdges(id) {
    clearEdges();
    EDGES.forEach(function (ed) {
      if (ed.f !== id && ed.t !== id) return;
      var a = pos[ed.f], b = pos[ed.t];
      if (!a || !b) return;
      var mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2;
      // bow toward the centre (500,445) so chords stay inside the ring
      var bx = 500 + (mx - 500) * 0.62, by = 445 + (my - 445) * 0.62;
      layer.appendChild(sv('path', { d: 'M' + a[0] + ',' + a[1] + ' Q' + bx + ',' + by + ' ' + b[0] + ',' + b[1] }));
      var lx = 0.25 * a[0] + 0.5 * bx + 0.25 * b[0], ly = 0.25 * a[1] + 0.5 * by + 0.25 * b[1];
      var w = Math.max(24, ed.v.length * 5.6 + 8);
      layer.appendChild(sv('rect', { class: 'vbg', x: lx - w / 2, y: ly - 8, width: w, height: 15, rx: 3 }));
      var t = sv('text', { class: 'vtx', x: lx, y: ly + 3.5, 'text-anchor': 'middle' });
      t.textContent = ed.v;
      layer.appendChild(t);
    });
  }
  Array.prototype.forEach.call(document.querySelectorAll('a.pn-node[data-node]'), function (a) {
    var id = a.getAttribute('data-node');
    a.addEventListener('mouseenter', function () { drawEdges(id); });
    a.addEventListener('mouseleave', function () {
      if (document.activeElement !== a) clearEdges();   // focus pins the selection
    });
    a.addEventListener('focus', function () { drawEdges(id); });
    a.addEventListener('blur', clearEdges);
  });
  document.addEventListener('keydown', function (ev) { if (ev.key === 'Escape') clearEdges(); });
})();
"""


def build_toc(d, title=None):
    meta, frame, now, m, lay = d['meta'], d['frame'], d['now'], d['map'], d['layout']
    by_id = {n['id']: n for n in m['nodes']}
    glabel = {g['id']: g['label'] for g in m['groups']}
    gorder, norder = lay['group_order'], lay['node_order']
    hues = lay.get('hues', {})
    moc_name = meta.get('moc', 'atlas_moc.md')

    def slot(gid):
        if gid in hues and hues[gid] is None:
            return 0
        pos = gorder.index(gid) + 1
        return pos if pos <= 5 else 0

    def slotcls(gid):
        return 'gs%s' % (slot(gid) or 'N')

    intra = {g: 0 for g in gorder}
    gof = {n['id']: n['group'] for n in m['nodes']}
    for ed in m['edges']:
        if gof[ed['from']] == gof[ed['to']]:
            intra[gof[ed['from']]] += 1

    panorama, _ = build_panorama(d)
    threads = [thread_form(t) for t in now.get('open_threads', [])]
    open_n = sum(1 for _, r in threads if not r)

    P = []
    A = P.append
    A('<!DOCTYPE html>')
    A('<html lang="en">')
    A('<head>')
    A('<meta charset="utf-8">')
    A('<meta name="viewport" content="width=device-width, initial-scale=1">')
    A('<title>%s</title>' % e(title or (meta['project'] + ' Atlas Contents')))
    A('<!--')
    A('  Coeus atlas visual table of contents - v1.5.0, self-contained by contract.')
    A('  Derived entirely from atlas.json; regenerated in place on every refresh.')
    A('  Palette: Phos 1.0.0 (references/palette.md). The Panorama and all content')
    A('  are static SVG/HTML: the page reads fully with scripting off; the inline')
    A('  script adds only hover relation-edges, the filter and the theme toggle.')
    A('-->')
    # applied BEFORE the stylesheet renders: a stored theme must not flash.
    # Tiny, inert without storage, and duplicated by the body toggle (idempotent).
    A('<script>try{var t=localStorage.getItem("atlas-theme");'
      'if(t==="light"||t==="dark")document.documentElement.setAttribute("data-theme",t)}'
      'catch(e){}</script>')
    A('<style>')
    A('/* ===== Phos 1.0.0 (canonical: skills/atlas/references/palette.md) ===== */')
    A(phos_block())
    A('.gs1{--gs:var(--g1);--gf:var(--g1f)} .gs2{--gs:var(--g2);--gf:var(--g2f)}')
    A('.gs3{--gs:var(--g3);--gf:var(--g3f)} .gs4{--gs:var(--g4);--gf:var(--g4f)}')
    A('.gs5{--gs:var(--g5);--gf:var(--g5f)} .gsN{--gs:var(--g0);--gf:var(--g0f)}')
    A(CSS_COMPONENTS)
    A('</style>')
    A('</head>')
    A('<body>')
    A('<div class="wrap">')

    # ---- masthead + stats strip
    A('<div class="mast"><div>')
    A('<p class="eyebrow">Project atlas &middot; contents</p>')
    A('<h1>%s</h1>' % e(meta['project']))
    A('<p class="lede">%s</p>' % e(frame['intent']))
    A('</div><button id="themebtn" type="button" hidden aria-live="polite" '
      'title="Cycle theme: System, Light, Dark">Theme: system</button></div>')
    beats_n = len(d['story']['beats'])
    A('<p class="stats">'
      '<a href="atlas.html#story"><b>%d</b> beats</a><span class="dot">·</span>'
      '<a href="atlas.html#map"><b>%d</b> artefacts</a><span class="dot">·</span>'
      '<a href="atlas.html#view=list"><b>%d</b> relations</a><span class="dot">·</span>'
      '<a href="atlas.html#frame"><b>%d</b> guardrails</a><span class="dot">·</span>'
      '<a href="atlas.html#now"><b>%d</b> open threads</a>'
      '<span class="dot">·</span><span>generated %s · atlas %s</span></p>'
      % (beats_n, len(m['nodes']), len(m['edges']), len(frame.get('guardrails', [])),
         open_n, e(meta['generated']), e(meta['atlas_version'])))
    A('<p class="evergreen">Regenerated in place by <code>/coeus:atlas refresh</code> '
      '&mdash; one copy, never versioned, never hand-edited.</p>')

    # ---- Panorama hero
    A('<hr class="rule">')
    A('<figure class="pan">')
    A(panorama)
    A('<figcaption id="pan-cap">The whole project in one look: the ring is the <b>episodic</b> '
      'record (story beats, oldest at the top, clockwise; a dashed hollow ring marks a failure, an '
      'outward tick a fork; a hollow decision mark was rejected and a half-filled one deferred — '
      'solid means accepted <i>or simply not recorded</i>), the interior holds the artefacts by '
      'family (corner radius encodes kind; a dashed or faded mark carries its printed status; a '
      'magenta dot flags what changed this refresh), and the <b>semantic</b> exterior carries '
      'guardrails (&#9671; joined to their origin beat by a solid hairline) and threads '
      '(&#9632; open, hollow once resolved, in the NOW gap where the chronology meets the '
      'present). A dashed interior arc means a later beat replaces an earlier plan. Hover or '
      'focus an artefact to see its relations; every mark is a link. '
      '<span class="disc">The semantic layer — and the beat summaries, types and statuses — '
      'are the model\u2019s interpretation of mined sources, not ground truth.</span>'
      '</figcaption>')
    A('</figure>')

    # ---- quick links
    A('<hr class="rule">')
    A('<h2>Open the atlas</h2>')
    A('<div class="qgroup"><span class="qlab">Whole page</span>')
    A('<a class="chip primary" href="atlas.html">atlas.html <span class="k">interactive</span></a>')
    A('<a class="chip" href="%s">%s <span class="k">written index</span></a>' % (e(moc_name), e(moc_name)))
    A('<a class="chip" href="atlas.json">atlas.json <span class="k">source data</span></a>')
    A('</div>')
    A('<div class="qgroup"><span class="qlab">Regions</span>')
    for frag, name, note in [('frame', 'Frame', 'intent &amp; guardrails'),
                             ('now', 'Now', 'where work stopped'),
                             ('map', 'Map', 'the artefact graph'),
                             ('story', 'Story', 'how it got here')]:
        A('<a class="chip" href="atlas.html#%s">%s <span class="k">%s</span></a>' % (frag, name, note))
    A('</div>')
    A('<div class="qgroup"><span class="qlab">Map views</span>')
    for v, name, note in [('overview', 'Overview', 'families at a glance'),
                          ('list', 'List', 'every relation'),
                          ('grid', 'Grid', 'family matrix')]:
        A('<a class="chip" href="atlas.html#view=%s">%s <span class="k">%s</span></a>' % (v, name, note))
    A('</div>')

    # ---- contents grid
    A('<hr class="rule">')
    A('<h2>Artefacts by family</h2>')
    A('<div class="filterbar" id="filterbar" hidden>')
    A('<input id="filter" type="search" placeholder="Filter artefacts (2+ characters)" '
      'aria-label="Filter artefacts">')
    A('<span class="hint" id="filtercount"></span>')
    A('</div>')
    A('<div class="grid">')
    listed = []
    for gid in gorder:
        mem = [by_id[i] for i in norder if i in by_id and by_id[i]['group'] == gid]
        if not mem:
            continue
        A('<section class="fam %s">' % slotcls(gid))
        A('<header><h3>%s</h3><p class="meta">%d artefact%s &middot; %d internal relation%s</p></header>'
          % (e(glabel.get(gid, gid)), len(mem), '' if len(mem) == 1 else 's',
             intra.get(gid, 0), '' if intra.get(gid, 0) == 1 else 's'))
        A('<ul class="rows">')
        for n in mem:
            kind = n.get('kind', 'artifact')
            status = n.get('status', 'active')
            search = ' '.join([str(n.get('label', '')), str(n.get('desc', '')),
                               kind, status, str(n.get('link', '')),
                               glabel.get(gid, gid)]).lower()
            A('<li id="n-%s" data-search="%s">' % (e(n['id']), e(search)))
            A('<div class="rname">')
            if n.get('link'):
                A('<a href="%s">%s</a>' % (e(href(n['link'])), e(n.get('label', n['id']))))
            else:
                A('<span class="nolink">%s</span><span class="nofile">no file</span>'
                  % e(n.get('label', n['id'])))
            A('<span class="kind" style="border-radius:%s">%s</span>' % (KIND_RX.get(kind, '5px'), e(kind)))
            A('<span class="st %s">%s</span>' % (e(status), e(status)))
            if n.get('delta'):
                A('<span class="delta">%s</span>' % e(n['delta']))
            A('</div>')
            if n.get('desc'):
                A('<p class="rdesc">%s</p>' % e(n['desc']))
            if n.get('link'):
                A('<p class="rpath path">%s</p>' % e(n['link']))
            A('</li>')
            listed.append(n['id'])
        A('</ul>')
        A('</section>')
    A('</div>')

    # ---- by kind
    A('<hr class="rule">')
    A('<h2>The same artefacts, by kind</h2>')
    A('<div class="kinds">')
    for k in KIND_ORDER:
        mem = [by_id[i] for i in norder if i in by_id and by_id[i].get('kind') == k]
        if not mem:
            continue
        A('<p class="kindrow"><span class="kh">%s <span>(%d)</span></span>'
          % (e(KIND_TITLE[k]), len(mem)))
        A(' '.join('<a href="#n-%s">%s</a>' % (e(n['id']), e(n.get('label', n['id']))) for n in mem))
        A('</p>')
    A('</div>')

    A('<footer><span>Derived from <code>atlas.json</code>.</span>'
      '<span>Regenerated in place &mdash; do not hand-edit.</span>'
      '<span>Single copy, never versioned.</span></footer>')
    A('</div>')
    # relation data for the hover layer — data, not markup; inert without JS
    edges_min = json.dumps([{'f': ed['from'], 't': ed['to'], 'v': ed.get('verb', '')}
                            for ed in m['edges']], separators=(',', ':'))
    assert '</script' not in edges_min.lower()
    A('<script type="application/json" id="pn-data">%s</script>' % edges_min)
    A('<script>%s</script>' % PAGE_JS)
    A('</body>')
    A('</html>')
    A('')

    assert len(listed) == len(set(listed)) == len(m['nodes']), \
        'the family grid must list every node exactly once'
    return '\n'.join(P)
