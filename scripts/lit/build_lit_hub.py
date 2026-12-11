#!/usr/bin/env python3
"""Build the LITxx sectoral-case-studies hub from the HR02 hub shell (LIT_STREAM env)."""
import glob, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from lit_content import *
import build_lit_case as B
import lit_inspire as INS
e = html.escape
t = open(glob.glob(os.path.join(B.HR_ROOT, "sectoral-case-studies", "index.html"))[0], encoding="utf-8").read()
t = re.sub(r'<style id="sla-inspire">.*?</style>|<link[^>]*Noto\+Sans\+Devanagari[^>]*>|<script id="sla-verse-js">.*?</script>|<script id="sla-lq-js">.*?</script>', "", t, flags=re.S)
pre, post = t[: t.index('<main id="main">')], t[t.index("<footer>"):]
CODE, ST = B.CODE, B.ST
prog = ST[3]
HQ = getattr(B.X, "HUB_QUOTES", INS.HUB_QUOTES)
pre = pre.replace("</head>", B.FONT + INS.HEAD + "</head>", 1)
pre = re.sub(r'<p class="sla-hq">.*?</p>', '<p class="sla-hq">“' + e(HQ[0]) + '”</p>', pre, 1, flags=re.S)
pre = re.sub(r"<title>.*?</title>", f"<title>All sectoral case studies | {CODE} · {ST[2]} | {e(prog)} | SuccessLabs Academy</title>", pre, 1, flags=re.S)
pre = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="Hub of 11 World of Work sector case studies for {CODE} · {ST[2]}, {e(prog)}.">', pre, 1)
pre = re.sub(r'<nav class="sla-hrnav" aria-label="HR navigation">.*?</nav>', '<nav class="sla-hrnav" aria-label="Leadership navigation"><a href="../../index.html">← Leadership Hub</a></nav>', pre, count=1, flags=re.S)
pre = re.sub(r'<div class="ev">HR02\w* · [^<]*</div>', f'<div class="ev">{CODE} · {ST[2]} · {e(prog)} · Ultimate BootCamp</div>', pre, 1)
L = [("Origin Story", "Level 0 · Basics", "na", "Anyone curious", "The story behind the programme", "Read the story; notice one leader you admire", "A first spark of reflection", "Not rated", "Not available at this stage"),
     ("Pre-Foundation", "Level 1 · BaseCamp", "na", "New learners", "Orientation and the basic words", "Webinar; the five life dimensions; a glossary", "Readiness to start Foundation", "Not rated", "Not available at this stage"),
     ("Foundation", "Level 2 · Self level", "", "Anyone who leads themselves", "Knowing yourself", B.N["levels"][0], "One small daily practice", "■□□□ 1 of 4", "<b>Available</b>"),
     ("Essentials", "Level 3 · Team level", "", "Team leaders and supervisors", "Leading a team", B.N["levels"][1], "A team conversation and a 30-day experiment", "■■□□ 2 of 4", "<b>Available</b>"),
     ("Advanced", "Level 4 · Organisation level", "", "Managers of managers", "Leading across teams", B.N["levels"][2], "A cross-team leadership challenge", "■■■□ 3 of 4", "<b>Available</b>"),
     ("Ultimate", "Level 5 · Enterprise level", "", "Senior leaders and sponsors", "Leading the enterprise", B.N["levels"][3], "An enterprise programme blueprint", "■■■■ 4 of 4", "<b>Available</b>")]
rows = [("Who it is for", 3), ("Focus", 4), ("What you can practise", 5), ("What you finish with", 6), ("Complexity", 7), ("BootCamp", 8)]
lvblock = ('<!--sla-levels--><details class="sla-hublv" id="levels"><summary>Six levels, and which BootCamp fits you: Origin Story to Ultimate</summary><div class="sla-lvwrap"><table class="sla-lv" style="min-width:900px"><thead><tr><th scope="col">Level</th>'
           + "".join(f'<th scope="col">{a}<small>{b}</small></th>' for a, b, *_ in L) + '</tr></thead><tbody>'
           + "".join(f'<tr><th scope="row">{lab}</th>' + "".join(f'<td class="{x[2]}">{x[i] if i == 8 else e(x[i])}</td>' for x in L) + '</tr>' for lab, i in rows)
           + '</tbody></table></div><p class="sla-lvnote"><b>BootCamp is not available for the Origin Story or Pre-Foundation (BaseCamp).</b> It starts at Foundation, with yourself, and widens through your team, the organisation and the enterprise.</p>'
           + '<p class="sla-lvnote">Every level touches the five life dimensions: personal, professional, social, academic and spiritual (in any faith or none). ' + e(SUPPORT_NOTE) + '</p></details><!--/sla-levels-->')
cards = ""
for n, (key, S) in enumerate(SECTORS.items(), 1):
    key = B.skey(key)
    d = glob.glob(os.path.join(B.LIT_ROOT, key, "05-Ultimate", "bootcamp", "*", "index.html"))[0]
    rel = "../" + os.path.relpath(os.path.dirname(d), B.LIT_ROOT).replace(os.sep, "/") + "/"
    p_ = S["prefix"]
    co = re.search(r"<h1>(.*?)<br>", open(d, encoding="utf-8").read()).group(1)
    res = (f'<a class="lime" href="https://nbnayak88.github.io/learning-township/lime12/#{S["lime"]}" rel="noopener">LIME 12 sector</a>'
           f'<a href="{rel}#requirements">Outcomes</a><a href="{rel}leadership-outcomes.csv" download>Outcomes CSV</a>'
           f'<a href="{rel}ai-codex/{p_}-ai-coaching-prompts.md">AI coaching prompts</a><a href="{rel}ai-skills/{p_}-ai-skill-library.zip" download>AI skills</a>')
    cards += (f'<div class="card"><span class="k">{n:02d} · GICS{n:02d}</span><b>{co}</b><small>{e(S["sector"])}</small><div class="cardacts"><div class="acts">'
              f'<a class="btn b2" href="{rel}">Open case →</a> <a class="btn b1" href="{rel}{p_}-practice-workbook.xlsx" download>Workbook</a></div>'
              f'<details class="res"><summary>More resources</summary><div class="rl">{res}</div></details></div></div>')
hero = (f'<main id="main"><section class="hero"><h1>All sectoral case studies<br><em>{CODE} · {ST[2]} · {e(prog)}</em></h1>'
        '<div class="ctas"><a class="btn b2" href="https://nbnayak88.github.io/learning-township/lime12/" rel="noopener">Open the LIME 12 dashboard</a><a class="btn b1" href="https://nbnayak88.github.io/learning-township/lime12/#leadership" rel="noopener">Leadership domain</a><a class="btn b1" href="https://nbnayak88.github.io/learning-township/lime12/#business" rel="noopener">Business Architecture stream</a></div>'
        f'<details class="fold about"><summary>About this case pack</summary><p>Eleven World of Work sectors and eleven fictional enterprise cases, the same enterprises as the other series. The programme is the same in every sector; the industry setting, the leaders and their pressures change. Every case carries the same pack: 34 personas (including programme roles and AI-supported roles), 500 leadership outcomes across five life dimensions, 500 personal commitments, 506 practice checks, 12 AI coaching aids, 60 coaching prompts, an AI skill library and a practice workbook with a programme plan. Everything is an Illustrative learning design; no participant results are claimed.</p>'
        '<div class="tags"><span>11 sectors</span><span>11 cases</span><span>Five life dimensions</span><span>Mapped to LIME 12</span><span>No software product assumed</span></div></details></section>'
        + lvblock + f'<div class="grid">{cards}</div></main>')
foot = re.sub(r"<footer>.*?</footer>", lambda m: '<footer>' + INS.verse(1) + INS.soft(*getattr(B.X, "HUB_RITUAL", INS.HUB_RITUAL)) + '<p class="sla-fine">All enterprises are fictional. Illustrative leadership learning design. © SuccessLabs Academy.</p></footer>', post, 1, flags=re.S)
foot = re.sub(r'"s": \[.*?\], "t": \[.*?\]', lambda m: '"s": ' + json.dumps(HQ) + ', "t": ' + json.dumps(INS.HUB_TAILS), foot, 1, flags=re.S)
foot = foot.replace('"” — SuccessLabs Academy"', '"” — ' + INS.FN + '"').replace("</body>", INS.JS + "</body>", 1)
foot = re.sub(r'"l": "[^"]*"', '"l": "Leadership · Case studies"', foot, 1)
out = os.path.join(B.LIT_ROOT, "sectoral-case-studies")
os.makedirs(out, exist_ok=True)
page = pre + hero + foot
low = re.sub(r"<script.*?</script>|<style.*?</style>", "", page, flags=re.S).lower()
for bad in B.LEAK + ["talent acquisition"]:
    assert bad not in low, (bad, low[low.index(bad) - 80: low.index(bad) + 80])
open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(page)
print("hub built", len(page))
