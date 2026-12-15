#!/usr/bin/env python3
"""Build the Leadership and Identity Transformation (LITxx) Ultimate case packs for the 11 sectors.

Usage: LIT_STREAM=LIT01 HR_REPO=/path/to/learning-township python3 scripts/lit/build_lit_case.py [--only 01-LIT01-ENE-energy]
Reads: HR02 case pages in learning-township (company context, 16 case-study personas, page shell), lit_content.py and litxx_content.py.
Writes per sector: index.html, leadership-outcomes.csv, practice workbook (.xlsx), AI coaching prompt library (.md/.csv),
AI skill library (.zip), case.spec.json. Plain-language leadership design; no software product assumed. Illustrative only.
"""
import argparse, csv, glob, html, importlib, json, os, re, sys, zipfile
sys.path.insert(0, os.path.dirname(__file__))
from lit_content import *
import lit_inspire as INS

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
HR_REPO = os.environ.get("HR_REPO", "/home/claude/learning-township")
HR_ROOT = os.path.join(HR_REPO, "01-HR-Human-Capital-Capability-Academy-Workforce-Monday", "HR02-ATA2-Architecting-Autonomous-Talent-Acquisition")
CODE = os.environ.get("LIT_STREAM", "LIT01")
ST = next(x for x in STREAMS if x[0] == CODE)
X = importlib.import_module(CODE.lower() + "_content")
STAGES, TEMPLATES, VIEWS, STAGE_ACTION, ROLES, USECASES = X.STAGES, X.TEMPLATES, X.VIEWS, X.STAGE_ACTION, X.ROLES, X.USECASES
CR, SLUG, RG, BENEFIT, N = X.CR, X.SLUG, X.RG, X.BENEFIT, X.NARR
skey = lambda k: k.replace("LIT01", CODE)
LIT_ROOT = os.path.join(REPO, ST[1])
LT = "https://nbnayak88.github.io/learning-township/"
LIME = LT + "lime12/"
e = html.escape
FONT = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Comfortaa:wght@400;700&display=swap"><style id="sla-comfortaa">body,button,input,select,textarea,table{font-family:Comfortaa,system-ui,"Segoe UI",Arial,sans-serif}</style>'
STREAM_ANCHOR = {"Enterprise Architect": "enterprise", "Business Architect": "business", "Data Architect": "data", "Application Architect": "application",
                 "Technology Architect": "technology", "AI Architect": "ai", "Security Architect": "security", "UI-UX Architect": "uiux",
                 "Infrastructure Architect": "infrastructure", "Integration Architect": "integration", "Domain Architect": "domain", "Industry Architect": "industry"}
LEAK = ["smartrecruiters", "hiring", "candidate", "employee central", "hr02", "sap ", "s/4hana", "tenant-tested", "sap activate"]


def load_hr(sector_key):
    hr_dir = sector_key.replace("LIT01", "HR02")
    pages = [p for p in glob.glob(os.path.join(HR_ROOT, hr_dir, "05-Ultimate", "bootcamp", "*-smartrecruiters", "index.html")) if "esports" not in p]
    assert len(pages) == 1, (sector_key, pages)
    folder = os.path.dirname(pages[0])
    t = open(pages[0], encoding="utf-8").read()
    pers = {}
    for r in csv.DictReader(open(os.path.join(folder, "business-requirements.csv"), encoding="utf-8-sig")):
        if r["Persona group"] == "Case-study persona":
            pers[r["Persona ID"]] = dict(id=r["Persona ID"], name=r["Persona name"], des=r["Designation"], lime=r["LIME 12 stream"], group="Case-study persona", origin="Persona card")
    ctx = re.search(r'<section class="article" id="context">(.*?)</section>', t, re.S).group(1)
    lead = re.search(r'<p class="lead">(.*?)</p>', ctx).group(1)
    rows = [(a, b) for a, b in re.findall(r"<tr><td>(.*?)</td><td>(.*?)</td></tr>", ctx) if a in ("Scale", "Mix", "Assets", "Network", "Landscape", "Scope", "Founding")]
    lead = re.sub(r"hiring architecture", "leadership development design", lead)
    lead = re.sub(r"\b(recruiting|hiring)\b", "leadership development", lead, flags=re.I)
    rows = [(a, re.sub(r"HR02\w*", "the HR series", re.sub(r"\b(recruiting|hiring)\b", "people", b, flags=re.I))) for a, b in rows]
    h1 = re.search(r"<h1>(.*?)<br>", t).group(1)
    return dict(html=t, personas=list(pers.values()), lead=lead, rows=rows, company=h1)


def build_personas(S, hr):
    P = [dict(p) for p in hr["personas"]]
    assert len(P) == 16
    for i, (role, lime, _) in enumerate(ROLES, 1):
        P.append(dict(id=f"{S['code']}-R{i:02d}", name=role, des=f"{role}, {S['short']}", lime=lime, group=RG, origin="Synthetic role"))
    for i, (role, lime, _) in enumerate(AI_ROLES, 1):
        P.append(dict(id=f"{S['code']}-A{i:02d}", name=role, des=f"{role}, {S['short']}", lime=lime, group="AI-supported role", origin="Synthetic role"))
    return P


def ctxvars(S, pi, si):
    g = lambda lst, k: lst[k % len(lst)]
    return dict(seg=g(S["segs"], pi + si), seg2=g(S["segs"], pi + si + 1), seg3=g(S["segs"], pi + si + 2), offer=g(S["offers"], pi + si),
                event=g(S["events"], pi * 2 + si), chan=g(S["chans"], pi + si), rule=S["rule"], setting=S["setting"])


def gen_outcomes(S, P):
    rows, n = [], 0
    focus = {r[0]: r[2] for r in ROLES + AI_ROLES}
    for pi, p in enumerate(P):
        for si, stage in enumerate(STAGES):
            v = ctxvars(S, pi, si)
            items = []
            if p["group"] == "Case-study persona":
                items.append((TEMPLATES[si][pi % 4].format(**v), VERIFY[si], "Core" if si in (1, 5, 8) else "Stretch"))
                items.append((f"The {p['des']} can explain {VIEWS[si].format(**v)} to their own team, in their own words.", "Conversation", "Stretch" if si != 9 or pi % 4 else "Optional"))
            else:
                txt = TEMPLATES[si][(pi + si) % 4].format(**v) if si % 2 == 0 else f"The {p['name']} can {STAGE_ACTION[si]} with {v['seg']}, {focus[p['name']][si % 3]}."
                pr = "Core" if si in (1, 5, 8) else ("Optional" if (si == 9 and pi % 3 == 0) else "Stretch")
                items.append((txt, VERIFY[si], pr))
            for txt, ver, pr in items:
                n += 1
                rows.append(dict(id=f"{S['code']}-{CR}-{n:03d}", persona=p["id"], pname=p["name"], des=p["des"], group=p["group"], lime=p["lime"],
                                 stage=stage, dim=DIMENSIONS[(pi + si) % 5], text=txt, priority=pr, verify=ver))
    return rows


def gen_commitments(S, R):
    out = []
    for i, r in enumerate(R, 1):
        si = STAGES.index(r["stage"])
        body = r["text"].rstrip(".")
        out.append(dict(id=f"CM-{S['code']}-{i:03d}", req=r["id"], persona=r["persona"], epic=r["stage"],
                        text=f"As the {r['des']}, I commit to this: {body[0].lower() + body[1:]}, so that {BENEFIT[si]}.",
                        accept=f"{r['verify']} shows the commitment in practice, and the person chooses what to share."))
    return out


def gen_checks(S, R, CM):
    T = []
    for i, (r, c) in enumerate(zip(R, CM), 1):
        T.append(dict(id=f"PC-{S['code']}-{i:03d}", req=r["id"], story=c["id"], title=f"Practice check, {r['stage'].lower()}: {r['text'][:80].rstrip(' .,')}",
                      method=r["verify"], steps="1. Gather your own evidence. 2. Talk it through with a peer or coach. 3. Note one thing that changed and one thing to try next.",
                      expected="The person can show the practice in real work, or picks one small next step.", status="Not started"))
    cross = [(f"Leadership moment: {ev}", f"Talk through how leaders in {S['segs'][i % 3]} would show this programme's practice during {ev}, from the first hour to the review a month later.") for i, ev in enumerate(S["events"])]
    cross += list(N["cross"])
    for j, (title, steps) in enumerate(cross, 1):
        T.append(dict(id=f"PC-{S['code']}-X{j:02d}", req="Leadership moment", story="", title=title, method="Group conversation", steps=steps,
                      expected="Leaders choose a response that fits the company values and protects people's dignity.", status="Not started"))
    return T


def gen_usecases(S, P, R):
    U = []
    for i, (name, level, si, owner, does, never, guard) in enumerate(USECASES, 1):
        op = next(p for p in P if p["name"] == owner)
        reqs = [r["id"] for r in R if r["persona"] == op["id"] and r["stage"] == STAGES[si]][:2] or [r["id"] for r in R if r["persona"] == op["id"]][:2]
        U.append(dict(id=f"AIC-{S['code']}-{i:02d}", name=name, level=level, stage=STAGES[si], owner=op["id"], owner_name=op["name"], does=does, never=never, guard=guard, reqs=reqs))
    return U


def gen_prompts(S, U):
    out, n = [], 0
    for u in U:
        for kind, tpl in PROMPT_KINDS:
            n += 1
            body = (f"Role: you support a leader at {S['short']} as a reflection partner, not as an expert or a therapist. Practice: {u['name']} ({u['id']}). "
                    + tpl.format(seg=S["segs"][n % 3], offer=S["offers"][n % 3], rule=S["rule"]))
            out.append(dict(id=f"PR-{S['code']}-{n:03d}", usecase=u["id"], kind=kind, stage=u["stage"], persona=u["owner"], prompt=body,
                            guard=f"Never: {u['never'].lower()}. {u['guard']}", human=f"The leader decides; the {u['owner_name']} reviews the prompt rules."))
    return out


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def gen_skills(S, U):
    files = {}
    for u in U:
        nm = f"{S['prefix']}-{slug(u['name'])}"
        files[f"{nm}/SKILL.md"] = (f"---\nname: {nm}\ndescription: {u['does']} For leaders at {S['short']} ({S['sector']}); a reflection aid that never decides for the person. Use when a leader asks for this practice.\n---\n\n"
                                   f"# {u['name']} ({u['id']})\n\nSupport level: {u['level']}. Stage: {u['stage']}. Accountable person: {u['owner_name']}.\n\n"
                                   f"## What it does\n{u['does']}\n\n## What it must never do\n{u['never']}. Never give medical, therapy, legal or financial advice.\n\n## Guardrails\n{u['guard']} Reflections stay private to the leader unless they choose to share.\n\n"
                                   f"## Steps\n1. Ask the leader what they want help with; use only what they share.\n2. Offer questions or options, clearly marked as suggestions.\n"
                                   f"3. If the leader raises a personal, health or safety concern, say that a qualified person should help, and stop.\n\n"
                                   f"## Limits\nWorks with {S['segs'][0]}, {S['segs'][1]} and {S['segs'][2]}. Follows {S['rule']}. Illustrative learning design.\n")
    for nm, desc in N["utility"]:
        files[f"{S['prefix']}-{nm}/SKILL.md"] = (f"---\nname: {S['prefix']}-{nm}\ndescription: {desc} Utility skill for the {S['short']} leadership programme.\n---\n\n# {nm.replace('-', ' ').title()}\n\n{desc}\n\n"
                                                  f"## Steps\n1. Ask for the inputs the leader chooses to share.\n2. Apply {S['rule']}.\n3. Return suggestions only; never rate, rank or judge a person.\n")
    files["INDEX.md"] = "# AI skill library\n\n" + "\n".join(f"- {k.split('/')[0]}" for k in files if k.endswith("SKILL.md")) + "\n\nIllustrative learning design. Every skill supports reflection; people decide.\n"
    return files


def th(cells):
    return "<tr>" + "".join(f'<th scope="col">{e(c)}</th>' for c in cells) + "</tr>"


def table(head, rows, raw=False):
    body = "".join("<tr>" + "".join(f"<td>{c if raw else e(str(c))}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="scroll"><table><thead>{th(head)}</thead><tbody>{body}</tbody></table></div>'


def level_section():
    lo = N["levels"]
    rows = [("Foundation", "Self level · ■□□□ 1 of 4", lo[0], "A personal reflection and one small daily practice"),
            ("Essentials", "Team level · ■■□□ 2 of 4", lo[1], "A team conversation, peer feedback and a 30-day experiment"),
            ("Advanced", "Organisation level · ■■■□ 3 of 4", lo[2], "A leadership challenge across teams, with stakeholder feedback"),
            ("Ultimate", "Enterprise level · ■■■■ 4 of 4", lo[3], "A leadership programme blueprint for the enterprise, with measures and a story")]
    lv = "".join(f'<tr><th scope="row">{n}<br><small>{sm}</small></th><td>{e(obj)}</td><td>{e(prep)}</td><td>{"This case study" if n == "Ultimate" else '<a href="../../../../sectoral-case-studies/#levels">See the hub</a>'}</td></tr>' for n, sm, obj, prep in rows)
    marks = [("context", "Enterprise context", "Aware Practise Practise Lead"), ("story", "Story", "Practise Practise Practise Lead"), ("architecture", "Programme design", "Aware Practise Lead Lead"),
             ("fitgap", "Practice choices", "Practise Lead Lead Practise"), ("requirements", "Leadership outcomes", "Lead Lead Practise Practise"), ("lime12", "LIME 12 mapping", "Aware Aware Practise Practise"),
             ("delivery-pack", "Practice pack: commitments, checks, AI coaching", "Lead Lead Practise Aware"), ("resources", "Online resources and libraries", "Lead Practise Practise Aware"),
             ("business-case", "Business case", "Aware Aware Practise Lead"), ("next", "Where this continues", "Aware Aware Practise Practise")]
    cls = {"Aware": "m1", "Practise": "m2", "Lead": "m3"}
    mk = "".join(f'<tr><th scope="row"><a href="#{a}">{e(t)}</a></th>' + "".join(f'<td class="m {cls[w]}">{w}</td>' for w in m.split()) + "</tr>" for a, t, m in marks)
    return ('<section class="article" id="levels"><h2>BootCamp levels: Foundation to Ultimate</h2><p class="sla-lvnote"><b>BootCamp is not available for the Origin Story or Pre-Foundation (BaseCamp).</b> It starts at Foundation, with yourself, and widens through your team, the organisation and the enterprise.</p>'
            '<div class="sla-lvwrap"><table class="sla-lv" style="min-width:640px"><thead><tr><th scope="col">Level</th><th scope="col">Learning objective</th><th scope="col">What you can prepare</th><th scope="col">Open</th></tr></thead><tbody>' + lv + '</tbody></table></div>'
            '<h3>Which sections matter at your level</h3><div class="sla-lvwrap"><table class="sla-lv" style="min-width:520px"><thead><tr><th scope="col">BootCamp section</th><th scope="col">Foundation<small>Self level</small></th><th scope="col">Essentials<small>Team level</small></th><th scope="col">Advanced<small>Organisation level</small></th><th scope="col">Ultimate<small>Enterprise level</small></th></tr></thead><tbody>' + mk + '</tbody></table></div>'
            '<p class="sla-lvnote">Lead: produce and defend it · Practise: apply it · Aware: read it. A suggested study guide; every section stays open to every level.</p>'
            '<p class="sla-lvnote"><a href="../../../../sectoral-case-studies/#levels">Compare all six levels</a></p></section><!--/sla-levels-->')


def build_page(S, key, hr, P, R, CM, T, U, PR, skills):
    t = hr["html"]
    t = re.sub(r'<style id="sla-inspire">.*?</style>|<link[^>]*Noto\+Sans\+Devanagari[^>]*>|<script id="sla-verse-js">.*?</script>|<script id="sla-lq-js">.*?</script>', "", t, flags=re.S)
    pre, post = t[: t.index('<main id="main">')], t[t.index("<footer>"):]
    prog = ST[3]
    fm = dict(tension=S["tension"], seg0=S["segs"][0], seg1=S["segs"][1], seg2=S["segs"][2], offer0=S["offers"][0], offer1=S["offers"][1], event0=S["events"][0],
              event1=S["events"][1], rule=S["rule"], prog=prog, setting=S["setting"], scope=S["scope"], a=S["a"], b=S["b"], short=S["short"])
    F = lambda s: s.format(**fm)
    title = f"BootCamp | {CODE} · {ST[2]} | {prog} | {S['short']} Leadership Studio"
    pre = re.sub(r"<title>.*?</title>", f"<title>{e(title)}</title>", pre, 1, re.S)
    pre = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{e(hr["company"])} (fictional): {e(prog)}, a leadership and identity programme with {len(R)} leadership outcomes for the {CODE} {S["sector"]} Ultimate BootCamp.">', pre, 1)
    pre = pre.replace("SuccessLabs HR02", "SuccessLabs " + CODE).replace("</head>", FONT + INS.HEAD + "</head>", 1)
    pre = re.sub(r'<nav class="sla-hrnav" aria-label="HR navigation">.*?</nav>', '<nav class="sla-hrnav" aria-label="Leadership navigation"><a href="../../../../../index.html">← Leadership Hub</a><a href="../../../../sectoral-case-studies/index.html">All sectors</a></nav>', pre, count=1, flags=re.S)
    pre = re.sub(r'<div class="ev">HR02\w* · [^<]*</div>', f'<div class="ev">{CODE} · {ST[2]} · {e(S["sector"])} · Ultimate BootCamp</div>', pre, 1)
    pre = re.sub(r'<p class="sla-hq">.*?</p>', f'<p class="sla-hq">“{e(S["quotes"][0])}”</p>', pre, 1, re.S)
    co, n_r, n_p = hr["company"], len(R), len(P)
    grp = {g: sum(1 for p in P if p["group"] == g) for g in ("Case-study persona", RG, "AI-supported role")}
    hero = (f'<section class="hero"><h1>{co}<br><em>BootCamp | {CODE} · {ST[2]} | {e(prog)}</em></h1><p>{e(F(N["hero_p"]))}</p>'
            '<div class="ctas"><a class="btn b1 sla-lvbtn" href="#levels">BootCamp levels</a><a class="btn b1" href="#story">The story</a><a class="btn b1" href="#architecture">Programme design</a><a class="btn b2" href="#fitgap">Practice choices</a>'
            f'<a class="btn b4" href="#requirements">{n_r} leadership outcomes</a><a class="btn b4" href="#lime12">LIME 12 map</a><a class="btn b4" href="#delivery-pack">Practice pack</a><a class="btn b4" href="#resources">Online resources</a><a class="btn b3" href="#business-case">Read the business case</a></div>'
            f'<div class="tags"><span>{e(S["sector"])} (fictional enterprise)</span><span>{e(ST[4])}</span><span>{n_r} leadership outcomes</span><span>{n_p} personas incl. programme and AI-supported roles</span><span>Five life dimensions</span></div></section>'
            '<div class="grid">'
            f'<a class="card" href="#story"><span class="k">STORY</span><b>{e(N["story_title"])}</b><small>{e(S["tension"])}</small><span class="go">Explore →</span></a>'
            f'<a class="card" href="#architecture"><span class="k">PROGRAMME DESIGN</span><b>{e(N["card2"][0])}</b><small>{e(N["card2"][1])}</small><span class="go">Explore →</span></a>'
            '<a class="card" href="#fitgap"><span class="k">PRACTICE CHOICES</span><b>What to practise, and with what care</b><small>Core practices, optional ones and the ones that need extra care.</small><span class="go">Explore →</span></a>'
            f'<a class="card" href="#requirements"><span class="k">LEADERSHIP OUTCOMES</span><b>{n_r} leadership outcomes</b><small>For all {n_p} personas across ten stages and five life dimensions.</small><span class="go">Explore →</span></a>'
            f'<a class="card" href="#delivery-pack"><span class="k">PRACTICE PACK</span><b>Commitments, practice checks, AI coaching</b><small>{len(CM)} commitments, {len(T)} practice checks and {len(U)} AI coaching aids.</small><span class="go">Explore →</span></a>'
            '<a class="card" href="#resources"><span class="k">ONLINE RESOURCES</span><b>Workbook, prompts and skills</b><small>Downloads for the practice workbook, outcomes, coaching prompts and skills.</small><span class="go">Open →</span></a>'
            '<a class="card" href="#sources"><span class="k">SOURCES</span><b>Sources and currency</b><small>Public leadership research and reading this page was checked against.</small><span class="go">Explore →</span></a></div>')
    ctx_rows = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in hr["rows"])
    ctx = (f'<section class="article" id="context"><h2>Enterprise context</h2><p class="lead">{hr["lead"]} Its leaders work {e(S["setting"])}.</p><div class="scroll"><table><thead><tr><th scope="col">Attribute</th><th scope="col">Source baseline</th></tr></thead><tbody>{ctx_rows}'
           f'<tr><td>Leader populations</td><td>{e(", ".join(S["segs"]))}</td></tr><tr><td>Programme scope</td><td>{e(S["scope"])}</td></tr><tr><td>Company values</td><td>{e(S["rule"][0].upper() + S["rule"][1:])}</td></tr></tbody></table></div>'
           '<p class="note">Fictional baselines; no achieved outcome is asserted. The same enterprise appears in the HR, customer, finance, procurement, supply chain and transformation series.</p></section>')
    story = (f'<section class="article" id="story"><h2>{e(N["story_title"])}</h2><p class="lead">{e(S["tension"])}</p>'
             f'<p><b>Choose first:</b> {e(F(N["story_choose"]))}</p><p><b>What happens:</b> {e(F(N["story_reveal"]))}</p><p><b>Counterexample:</b> {e(F(N["story_counter"]))}</p>'
             '<h3>Who is in the story</h3>' + table(["Item", "What it is", "Role in the story"], [
                 [f"LDR-{S['code']}-01", "Leader", S["a"]], [f"LDR-{S['code']}-02", "Leader", S["b"]],
                 [f"GRP-{S['code']}-01", "Leader population", S["segs"][0].capitalize()], [f"MOM-{S['code']}-01", "Leadership moment", S["events"][0].capitalize()],
                 [f"PRC-{S['code']}-01", "Practice", S["offers"][0].capitalize()]])
             + '<p class="note">The people come from the fictional case; the story is Illustrative and written for this pack.</p></section>')
    arch = ('<section class="article" id="architecture"><h2>Programme design</h2>' f'<p class="lead">{e(F(N["arch_lead"]))}</p><ol class="flow">'
            + "".join(f'<li{" class=held" if i == len(N["flow"]) - 1 else ""}><b>{e(a)}</b>{e(b)}</li>' for i, (a, b) in enumerate(N["flow"])) + '</ol>'
            '<h3>The five life dimensions</h3>' + table(["Dimension", "What it means in this programme"], [(d, F(N["dims"][i])) for i, d in enumerate(DIMENSIONS)])
            + '<h3>Who owns each part</h3>' + table(["Part of the programme", "Accountable person", "Boundary"], [[F(c) for c in o] for o in N["owners"]])
            + f'<p class="note">{e(N["arch_note"])} {e(SUPPORT_NOTE)}</p></section>')
    fit = ('<section class="article" id="fitgap"><h2>Practice choices</h2><p class="lead">What this programme asks leaders to practise, and where extra care is needed. These are design choices, not test results.</p>'
           '<div class="scroll"><table><thead>' + th(["Practice", "What it involves", "Choice", "How to run it", "Sign it is working"]) + '</thead><tbody>'
           + "".join(f'<tr><td>{e(a)}</td><td>{e(F(b))}</td><td><span class="fit f-{c}">{d}</span></td><td>{e(F(f))}</td><td>{e(F(g))}</td></tr>' for a, b, c, d, f, g in X.PRACTICES)
           + '</tbody></table></div><p class="note">Choice labels: Core practice (everyone does it), Optional (leaders choose), Needs care (safeguards first), Limit noted (what the programme will not do). Company values applied in every row: ' + e(S["rule"]) + '.</p></section>')
    cov = "".join(f'<tr><td>{p["id"]}</td><td>{e(p["name"])}</td><td>{e(p["des"])}</td><td>{p["group"]}</td><td>{p["origin"]}</td><td>{p["lime"]}</td><td>{sum(1 for r in R if r["persona"] == p["id"])}</td></tr>' for p in P)
    opts = "".join(f'<optgroup label="{g}">' + "".join(f'<option value="{p["id"]}">{p["id"]} · {e(p["name"])}</option>' for p in P if p["group"] == g) + "</optgroup>" for g in ("Case-study persona", RG, "AI-supported role"))
    rr = "".join(f'<tr data-p="{r["persona"]}" data-g="{r["group"]}" data-s="{e(r["stage"])}" data-r="{r["priority"]}"><td>{r["id"]}</td><td>{r["persona"]}<br><span class="note">{e(r["pname"])} · {r["dim"]}</span></td><td>{e(r["stage"])}</td><td>{e(r["text"])}</td><td><span class="prio p-{ {"Core": "Must", "Stretch": "Should", "Optional": "Could"}[r["priority"]] }">{r["priority"]}</span></td><td>{r["verify"]}</td></tr>' for r in R)
    reqs = (f'<section class="article" id="requirements"><h2>Leadership outcomes</h2><p class="lead">{n_r} leadership outcomes for {e(N["topic"])} in {e(S["sector"].lower())}, covering all {n_p} personas ({grp["Case-study persona"]} case-study personas, {grp[RG]} {RG.lower()}s, {grp["AI-supported role"]} AI-supported roles) across ten stages and the five life dimensions.</p>'
            '<p class="note">How these were built: the 16 case-study personas are the same people as in the other series of this case. Programme roles and AI-supported roles are synthetic; AI-supported roles always keep a named person accountable. Outcomes are Illustrative, a starting point for a design workshop. Level: Core (everyone), Stretch (most leaders), Optional (by choice). Evidence names how a leader could show it; nobody is rated on private reflections.</p>'
            f'<p><a class="btn b1" href="leadership-outcomes.csv" download>Download all {n_r} outcomes (CSV)</a></p>'
            f'<details class="cov"><summary>Persona coverage ({n_p} personas)</summary><div class="scroll"><table><thead>{th(["Persona ID", "Name", "Designation", "Group", "Origin", "LIME 12 stream", "Outcomes"])}</thead><tbody>{cov}</tbody></table></div></details>'
            '<div class="req-tools"><div><label for="f-group">Persona group</label><select id="f-group"><option value="">All groups</option><option>Case-study persona</option><option>' + RG + '</option><option>AI-supported role</option></select></div>'
            f'<div><label for="f-persona">Persona</label><select id="f-persona"><option value="">All personas</option>{opts}</select></div>'
            '<div><label for="f-stage">Stage</label><select id="f-stage"><option value="">All stages</option>' + "".join(f"<option>{s}</option>" for s in STAGES) + '</select></div>'
            '<div><label for="f-prio">Level</label><select id="f-prio"><option value="">All</option><option value="Core">Core</option><option value="Stretch">Stretch</option><option value="Optional">Optional</option></select></div>'
            f'<div><label for="f-q">Search</label><input id="f-q" type="search" placeholder="{e(N["search_ph"])}"></div></div>'
            '<div class="req-count" id="req-count" aria-live="polite"></div><div class="scroll reqbox" tabindex="0" aria-label="Leadership outcomes table, scrollable"><table id="reqtable" class="reqtable"><thead><tr><th scope="col">ID</th><th scope="col">Persona</th><th scope="col">Stage</th><th scope="col">Outcome</th><th scope="col">Level</th><th scope="col">Evidence</th></tr></thead><tbody>'
            + rr + '</tbody></table></div></section>')
    by = {}
    for p in P:
        by.setdefault(p["lime"], []).append(p["id"])
    cnt = {k: sum(1 for r in R if r["lime"] == k) for k in by}
    lm = "".join(f'<tr><td><a href="{LIME}#{STREAM_ANCHOR[k]}" rel="noopener">{k}</a></td><td>{len(v)}</td><td>{cnt[k]}</td><td>{", ".join(v[:3])}{" and %d more" % (len(v) - 3) if len(v) > 3 else ""}</td></tr>' for k, v in sorted(by.items(), key=lambda x: -cnt[x[0]]))
    lime = ('<section class="article" id="lime12"><h2>Where this sits in LIME 12</h2><p class="lead">This case is one cell of the LIME 12 dashboard: a World of Work sector, the Leadership enterprise domain and the Business Architecture stream, with every persona mapped to the architecture stream closest to their decisions.</p>'
            '<div class="scroll"><table><thead><tr><th scope="col">LIME 12 axis</th><th scope="col">This case</th><th scope="col">Open in LIME 12</th></tr></thead><tbody>'
            f'<tr><td>World of Work sector</td><td>{e(S["sector"])}</td><td><a href="{LIME}#{S["lime"]}" rel="noopener">Open in LIME 12</a></td></tr>'
            f'<tr><td>Enterprise domain</td><td>Leadership and identity: {e(prog)}</td><td><a href="{LIME}#leadership" rel="noopener">Open the Leadership domain</a></td></tr>'
            f'<tr><td>Architecture stream (primary)</td><td>Business Architect: how leadership shapes the way the business works</td><td><a href="{LIME}#business" rel="noopener">Open Business Architecture</a></td></tr>'
            f'<tr><td>Dashboard</td><td>LIME 12: 12 architecture streams, 7 enterprise domains, 20 SuperLabs, 11 sectors</td><td><a href="{LIME}" rel="noopener">Open the LIME 12 dashboard</a></td></tr>'
            '<tr><td>Sector case-study hub</td><td>All 11 sectors in this series</td><td><a href="../../../../sectoral-case-studies/">Open the hub</a></td></tr></tbody></table></div>'
            '<h3>Personas by architecture stream</h3><div class="scroll"><table><thead><tr><th scope="col">Stream</th><th scope="col">Personas</th><th scope="col">Outcomes</th><th scope="col">Examples</th></tr></thead><tbody>' + lm + '</tbody></table></div>'
            '<p class="note">The stream mapping is a proposed teaching alignment, not an official role taxonomy.</p></section>')
    core = sum(1 for r in R if r["priority"] == "Core")
    counts = [["Personas", n_p], ["Leadership outcomes", n_r], ["Personal commitments", len(CM)], [f"Practice checks (incl. {len(T) - len(R)} leadership moments)", len(T)], ["AI coaching aids", len(U)], ["AI coaching prompts", len(PR)], ["AI skills (practice plus utility)", len(skills) - 1]]
    uc = [[u["id"], u["name"], u["level"], u["owner"], u["does"], u["never"]] for u in U]
    delivery = (f'<section class="article" id="delivery-pack"><h2>Practice pack</h2><p class="lead">The same pack is carried by every case in this series: {n_p} personas, {n_r} leadership outcomes, {len(CM)} personal commitments, {len(T)} practice checks, {len(U)} AI coaching aids, a prompt library, a skill library and a programme plan, with the workbook holding the tables.</p>'
                f'<p><a class="btn b1" href="{S["prefix"]}-practice-workbook.xlsx" download>Download the practice workbook (.xlsx)</a> <a class="btn b1" href="leadership-outcomes.csv" download>Outcomes (CSV)</a></p>'
                '<h3>What is in the pack</h3>' + table(["Item", "Count"], counts) + f'<p class="note">{core} of {n_r} outcomes are Core.</p>'
                '<h3>Programme phases</h3>' + table(["Phase", "What happens", "Review"], PHASES)
                + '<h3>AI coaching aids</h3>' + table(["ID", "Aid", "Support level", "Owner", "Does", "Never does"], uc)
                + '<p class="note">Support levels: Monitor notices patterns the leader asked about; Draft offers wording or questions; Recommend suggests options. No AI aid decides, rates or judges a person, and none gives medical, therapy, legal or financial advice. Every practice check starts as Not started.</p></section>')
    res = ('<section class="article" id="resources"><h2>Online resources and libraries</h2><p class="lead">Downloads for this case. Each opens or downloads directly, so nothing needs to be installed.</p><div class="grid">'
           f'<a class="card" href="{S["prefix"]}-practice-workbook.xlsx" download><span class="k">EXCEL</span><b>Practice workbook</b><small>Personas, outcomes, commitments, practice checks, AI coaching, prompts, practice choices, programme plan and risks.</small><span class="go">Download →</span></a>'
           f'<a class="card" href="leadership-outcomes.csv" download><span class="k">CSV</span><b>Leadership outcomes</b><small>All {n_r} outcomes with persona, stage, life dimension, level and evidence.</small><span class="go">Download →</span></a>'
           f'<a class="card" href="ai-codex/{S["prefix"]}-ai-coaching-prompts.md"><span class="k">AI CODEX</span><b>AI coaching prompts ({len(PR)} prompts)</b><small>Copy-ready reflection prompts with guardrails. Also as CSV.</small><span class="go">Open →</span></a>'
           f'<a class="card" href="ai-skills/{S["prefix"]}-ai-skill-library.zip" download><span class="k">AI SKILLS</span><b>AI skill library ({len(skills) - 1} SKILL.md files)</b><small>Skill files per coaching aid plus utility skills, as one zip.</small><span class="go">Download →</span></a><a class="card" href="wef-2027/"><span class="k">WORKFORCE OUTLOOK</span><b>WEF 2027 workforce outlook</b><small>Roles, skills and workforce signals for this sector, from the WEF Future of Jobs Report 2027.</small><span class="go">Open →</span></a></div>'
           '<p class="note">A facilitator deck and participant journal for this case are planned and not yet published. AI prompts and skills support reflection only; the leader decides.</p></section>')
    nxt = ('<section class="article" id="next"><h2>Where this continues</h2><p class="lead">The Origin Story is Level 0. This BootCamp page is the Ultimate level, where learners design the programme for a whole enterprise.</p>'
           + table(["Level", "Continuation"], [list(r) for r in N["next"]]) + '</section>')
    biz = (f'<section class="lab" id="business-case"><h2>Business case</h2><p>{e(F(N["biz"]))} This BootCamp is built on the fictional {e(S["short"])} enterprise case study. You might be interested in all other sectoral case studies: 11 sectors.</p>'
           '<a class="btn b3" href="../../../../sectoral-case-studies/" rel="noopener">All sectoral case studies →</a></section>'
           '<div class="strip"><b>Status:</b> Programme design, leadership outcomes and practice pack published as an Illustrative learning design. No participant results are claimed.</div>')
    srcs = ('<section class="article" id="sources"><h2>Sources and currency</h2><p class="note">Ideas were checked against the public sources below on 2026-12-11. They inform the design; this page does not reproduce them. Sector wording and outcomes are Illustrative.</p><ul>'
            + "".join(f'<li><a href="{u}" rel="noopener">{e(n)}</a></li>' for n, u in X.SOURCES) + '</ul></section></main>')
    keys = [skey(k) for k in SECTORS]
    off = 2 + keys.index(key)
    s = S["soft"]
    footer = re.sub(r"<footer>.*?</footer>", lambda m: (f'<footer>{INS.verse(off)}{INS.soft(s[3], s[0], s[1], s[2])}<p class="sla-fine">{e(S["short"])} is fictional. Illustrative leadership learning design. © SuccessLabs Academy.</p></footer>'), post, 1, re.S)
    footer = footer.replace('"” — SuccessLabs Academy"', '"” — ' + INS.FN + '"').replace("</body>", INS.JS + "</body>", 1)
    D = json.dumps({"l": S["quote_l"], "s": S["quotes"], "t": N["quote_t"]}, ensure_ascii=False)
    footer = re.sub(r"var D=\{.*?\},el=document", lambda m: "var D=" + D + ",el=document", footer, 1, re.S)
    page = pre + '<main id="main">' + hero + level_section() + ctx + story + arch + fit + reqs + lime + delivery + res + nxt + biz + srcs + footer
    low = re.sub(r"<script.*?</script>|<style.*?</style>", "", page, flags=re.S).lower()
    for bad in LEAK:
        assert bad not in low, (key, "leak", bad, low[low.index(bad) - 80: low.index(bad) + 80])
    return page


def write_all(S, key, hr, P, R, CM, T, U, PR, skills):
    d = os.path.join(LIT_ROOT, key, "05-Ultimate", "bootcamp", f"{S['prefix']}-{SLUG}")
    os.makedirs(os.path.join(d, "ai-codex"), exist_ok=True)
    os.makedirs(os.path.join(d, "ai-skills"), exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(build_page(S, key, hr, P, R, CM, T, U, PR, skills))
    with open(os.path.join(d, "leadership-outcomes.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Outcome ID", "Persona ID", "Persona name", "Designation", "Persona group", "LIME 12 stream", "Stage", "Life dimension", "Outcome", "Level", "Evidence"])
        for r in R:
            w.writerow([r["id"], r["persona"], r["pname"], r["des"], r["group"], r["lime"], r["stage"], r["dim"], r["text"], r["priority"], r["verify"]])
    with open(os.path.join(d, "ai-codex", f"{S['prefix']}-ai-coaching-prompts.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Prompt ID", "Aid ID", "Kind", "Stage", "Owner persona", "Prompt", "Guardrail", "Human check"])
        for p in PR:
            w.writerow([p["id"], p["usecase"], p["kind"], p["stage"], p["persona"], p["prompt"], p["guard"], p["human"]])
    md = [f"# {S['short']} AI coaching prompts ({CODE} · {ST[2]} · {ST[3]})\n", "Illustrative learning design. The AI is a reflection partner, not an expert or a therapist. The leader decides.\n"]
    for u in U:
        md.append(f"\n## {u['id']} {u['name']} ({u['level']})\n\nOwner: {u['owner_name']} ({u['owner']}). {u['does']}\n")
        for p in [x for x in PR if x["usecase"] == u["id"]]:
            md.append(f"\n### {p['id']} {p['kind']}\n\n```\n{p['prompt']}\n```\n\nGuardrail: {p['guard']}\n\nHuman check: {p['human']}\n")
    open(os.path.join(d, "ai-codex", f"{S['prefix']}-ai-coaching-prompts.md"), "w", encoding="utf-8").write("".join(md))
    with zipfile.ZipFile(os.path.join(d, "ai-skills", f"{S['prefix']}-ai-skill-library.zip"), "w", zipfile.ZIP_DEFLATED) as z:
        for k, v in sorted(skills.items()):
            z.writestr(k, v)
    spec = dict(meta=dict(slug=f"{S['prefix']}-{SLUG}", stream=CODE, wisdom_code=ST[2], programme=ST[3], sector=S["sector"], company=re.sub("<[^>]+>", "", hr["company"]).replace("&amp;", "&"),
                          case_code=S["code"], synthetic=True, lime12=dict(sector=S["lime"], domain="leadership", stream="business"),
                          id_patterns=dict(outcome=f"{S['code']}-{CR}-NNN", commitment=f"CM-{S['code']}-NNN", check=f"PC-{S['code']}-NNN", aid=f"AIC-{S['code']}-NN", prompt=f"PR-{S['code']}-NNN")),
                personas=P, outcomes=R, aids=U, prompts=PR, counts=dict(personas=len(P), outcomes=len(R), commitments=len(CM), checks=len(T), aids=len(U), prompts=len(PR), skills=len(skills) - 1))
    json.dump(spec, open(os.path.join(d, "case.spec.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    write_workbook(os.path.join(d, f"{S['prefix']}-practice-workbook.xlsx"), S, P, R, CM, T, U, PR)
    return d


def write_workbook(path, S, P, R, CM, T, U, PR):
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    wb = Workbook()
    hdr = PatternFill("solid", fgColor="2E5A12")

    def sheet(name, head, rows, widths):
        ws = wb.create_sheet(name)
        ws.append(head)
        for c in ws[1]:
            c.font, c.fill, c.alignment = Font(bold=True, color="FFFFFF"), hdr, Alignment(wrap_text=True, vertical="top")
        for r in rows:
            ws.append(list(r))
        ws.freeze_panes, ws.auto_filter.ref = "A2", ws.dimensions
        for i, w in enumerate(widths, 1):
            ws.column_dimensions[chr(64 + i)].width = w
        for row in ws.iter_rows(min_row=2):
            for c in row:
                c.alignment = Alignment(wrap_text=True, vertical="top")
    ws = wb.active
    ws.title = "Read Me"
    for line in [f"{S['short']} — {CODE} · {ST[2]} practice workbook: {ST[3]}", "Fictional enterprise; synthetic personas; Illustrative leadership learning design.",
                 "Reflections stay private to the leader. Nobody is rated on this workbook.", SUPPORT_NOTE,
                 f"Counts: {len(P)} personas, {len(R)} outcomes, {len(CM)} commitments, {len(T)} practice checks, {len(U)} AI coaching aids, {len(PR)} prompts."]:
        ws.append([line])
    ws.column_dimensions["A"].width = 120
    ws["A1"].font = Font(bold=True, size=14)
    sheet("Personas", ["ID", "Name", "Designation", "Group", "Origin", "LIME 12 stream"], [(p["id"], p["name"], p["des"], p["group"], p["origin"], p["lime"]) for p in P], [14, 34, 52, 20, 16, 22])
    sheet("Outcomes", ["ID", "Persona", "Persona name", "Stage", "Life dimension", "Outcome", "Level", "Evidence"], [(r["id"], r["persona"], r["pname"], r["stage"], r["dim"], r["text"], r["priority"], r["verify"]) for r in R], [16, 12, 28, 28, 14, 100, 10, 18])
    sheet("Commitments", ["ID", "Outcome", "Persona", "Stage", "Commitment", "How it shows"], [(c["id"], c["req"], c["persona"], c["epic"], c["text"], c["accept"]) for c in CM], [16, 16, 12, 28, 110, 60])
    sheet("Practice Checks", ["ID", "Outcome", "Commitment", "Title", "Evidence", "Steps", "Expected", "Status"], [(t["id"], t["req"], t["story"], t["title"], t["method"], t["steps"], t["expected"], t["status"]) for t in T], [14, 16, 16, 70, 18, 70, 50, 12])
    sheet("AI Coaching", ["ID", "Aid", "Support level", "Stage", "Owner", "Does", "Never does", "Guardrail", "Outcomes"], [(u["id"], u["name"], u["level"], u["stage"], f"{u['owner']} {u['owner_name']}", u["does"], u["never"], u["guard"], ", ".join(u["reqs"])) for u in U], [14, 32, 14, 28, 40, 60, 50, 60, 30])
    sheet("AI Prompts", ["ID", "Aid", "Kind", "Stage", "Owner", "Prompt", "Guardrail", "Human check"], [(p["id"], p["usecase"], p["kind"], p["stage"], p["persona"], p["prompt"], p["guard"], p["human"]) for p in PR], [16, 14, 14, 28, 14, 100, 70, 50])
    sheet("Practice Choices", ["Practice", "What it involves", "Choice", "How to run it", "Sign it is working"], [(a, b.format(rule=S["rule"], seg0=S["segs"][0], seg1=S["segs"][1], event0=S["events"][0]), d, f, g) for a, b, c, d, f, g in X.PRACTICES], [28, 70, 16, 70, 50])
    sheet("Programme Plan", ["Phase", "Deliverable", "Review", "Status"], [(a, b, c, "Not started") for a, b, c in PLAN], [14, 60, 18, 14])
    sheet("Risks", ["Type", "Item", "Rating", "Response"], [(t, i.format(rule=S["rule"], event0=S["events"][0]), r, q) for t, i, r, q in RAID + list(N.get("raid", []))], [14, 90, 10, 50])
    sheet("Traceability", ["Outcome", "Commitment", "Practice check", "Persona", "Stage"], [(r["id"], c["id"], t["id"], r["persona"], r["stage"]) for r, c, t in zip(R, CM, T)], [16, 16, 16, 12, 28])
    wb.save(path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only")
    a = ap.parse_args()
    for key, S in SECTORS.items():
        if a.only and skey(key) != a.only:
            continue
        S = dict(S)
        fm = dict(a=S["a"], b=S["b"], seg0=S["segs"][0], seg1=S["segs"][1], seg2=S["segs"][2], event0=S["events"][0], event1=S["events"][1], event2=S["events"][2], rule=S["rule"], setting=S["setting"], short=S["short"], sector=S["sector"])
        S.update(offers=X.OFFERS, tension=X.TENSION.format(**fm), scope=X.SCOPE.format(**fm), quotes=S["quotes"] + X.Q[: 7 - len(S["quotes"])], soft=X.SOFT.get(S["sector"], S["soft"]))
        S["quote_l"] = S["sector"] + " · " + ST[3]
        hr = load_hr(key)
        key = skey(key)
        P = build_personas(S, hr)
        R = gen_outcomes(S, P)
        assert len(R) == 500, len(R)
        CM = gen_commitments(S, R)
        T = gen_checks(S, R, CM)
        U = gen_usecases(S, P, R)
        PR = gen_prompts(S, U)
        skills = gen_skills(S, U)
        assert len({r["id"] for r in R}) == 500 and all(u["reqs"] for u in U)
        write_all(S, key, hr, P, R, CM, T, U, PR, skills)
        print("built", key, len(R), len(T), len(PR))


if __name__ == "__main__":
    main()
