import re, os, html, json, sys
sys.path.insert(0, os.path.dirname(__file__))
from posts_a import POSTS_A
from posts_b import POSTS_B
from posts_c import POSTS_C
from posts_d import POSTS_D
from posts_e import POSTS_E
from posts_f import POSTS_F
from posts_g import POSTS_G
from posts_h import POSTS_H
from posts_i import POSTS_I
from posts_j import POSTS_J
from posts_k import POSTS_K
from posts_l import POSTS_L
from posts_m import POSTS_M
from posts_n import POSTS_N
from posts_o import POSTS_O
from posts_p import POSTS_P
from posts_q import POSTS_Q
from posts_r import POSTS_R
from posts_s import POSTS_S
from posts_t import POSTS_T
from posts_u import POSTS_U
from posts_v import POSTS_V

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "site"))
SITE = "https://applyecscard.co.uk"
DATE = "2026-12-21"
POSTS = POSTS_A + POSTS_B + POSTS_C + POSTS_D + POSTS_E + POSTS_F + POSTS_G + POSTS_H + POSTS_I + POSTS_J + POSTS_K + POSTS_L + POSTS_M + POSTS_N + POSTS_O + POSTS_P + POSTS_Q + POSTS_R + POSTS_S + POSTS_T + POSTS_U + POSTS_V

from extras_f import EXTRAS_F
for _p in POSTS_F:
    _x = EXTRAS_F[_p["slug"]]
    _p["title"], _p["desc"] = _x["title"], _x["desc"]
    _p["sections"] = _p["sections"][:-1] + _x["sections"] + _p["sections"][-1:]
    _p["faqs"] = [(_x["faq_rename"].get(q, q), a) for q, a in _p["faqs"]]

from extras_g import EXTRAS_G
for _p in POSTS_G:
    _x = EXTRAS_G[_p["slug"]]
    _p["title"], _p["desc"] = _x["title"], _x["desc"]
    _p["sections"] = _p["sections"][:-1] + _x["sections"] + _p["sections"][-1:]
    _p["faqs"] = [(_x["faq_rename"].get(q, q), a) for q, a in _p["faqs"]]

from extras_h import EXTRAS_H
for _p in POSTS_H:
    _x = EXTRAS_H[_p["slug"]]
    _p["title"], _p["desc"] = _x["title"], _x["desc"]
    _p["sections"] = _p["sections"][:-1] + _x["sections"] + _p["sections"][-1:]
    _p["faqs"] = [(_x["faq_rename"].get(q, q), a) for q, a in _p["faqs"]]

from extras_i import EXTRAS_I
for _p in POSTS_I:
    _x = EXTRAS_I[_p["slug"]]
    _p["title"], _p["desc"] = _x["title"], _x["desc"]
    _p["sections"] = _p["sections"][:-1] + _x["sections"] + _p["sections"][-1:]
    _p["faqs"] = [(_x["faq_rename"].get(q, q), a) for q, a in _p["faqs"]]

from extras_j import EXTRAS_J
for _p in POSTS_J:
    _x = EXTRAS_J[_p["slug"]]
    _p["title"], _p["desc"] = _x["title"], _x["desc"]
    _p["sections"] = _p["sections"][:-1] + _x["sections"] + _p["sections"][-1:]
    _p["faqs"] = [(_x["faq_rename"].get(q, q), a) for q, a in _p["faqs"]]

from extras_k import EXTRAS_K
for _p in POSTS_K:
    _x = EXTRAS_K[_p["slug"]]
    _p["title"], _p["desc"] = _x["title"], _x["desc"]
    _p["sections"] = _p["sections"][:-1] + _x["sections"] + _p["sections"][-1:]
    _p["faqs"] = [(_x["faq_rename"].get(q, q), a) for q, a in _p["faqs"]]

from extras_l import EXTRAS_L
for _p in POSTS_L:
    _x = EXTRAS_L[_p["slug"]]
    _p["title"], _p["desc"] = _x["title"], _x["desc"]
    _p["sections"] = _p["sections"][:-1] + _x["sections"] + _p["sections"][-1:]
    _p["faqs"] = [(_x["faq_rename"].get(q, q), a) for q, a in _p["faqs"]]

from extras_m import EXTRAS_M
for _p in POSTS_M:
    _x = EXTRAS_M[_p["slug"]]
    _p["title"], _p["desc"] = _x["title"], _x["desc"]
    _p["faqs"] = [(_x["faq_rename"].get(q, q), a) for q, a in _p["faqs"]]

from extras_n import EXTRAS_N
for _p in POSTS_N:
    _x = EXTRAS_N[_p["slug"]]
    _p["title"], _p["desc"] = _x["title"], _x["desc"]
    _p["sections"] = _p["sections"][:-1] + _x["sections"] + _p["sections"][-1:]

from extras_o import EXTRAS_O
for _p in POSTS_O:
    _x = EXTRAS_O[_p["slug"]]
    _p["title"], _p["desc"] = _x["title"], _x["desc"]
    if _x.get("sections"):
        _p["sections"] = _p["sections"][:-1] + _x["sections"] + _p["sections"][-1:]
    _p["faqs"] = [(_x["faq_rename"].get(q, q), a) for q, a in _p["faqs"]]

from extras_p import EXTRAS_P
for _p in POSTS_P:
    _x = EXTRAS_P[_p["slug"]]
    _p["title"], _p["desc"] = _x["title"], _x["desc"]
    _p["sections"] = _p["sections"][:-1] + _x["sections"] + _p["sections"][-1:]
    _p["faqs"] = [(_x["faq_rename"].get(q, q), a) for q, a in _p["faqs"]]

from extras_q import EXTRAS_Q
for _p in POSTS_Q:
    _x = EXTRAS_Q[_p["slug"]]
    _p["title"], _p["desc"] = _x["title"], _x["desc"]
    if _x.get("sections"):
        _p["sections"] = _p["sections"][:-1] + _x["sections"] + _p["sections"][-1:]
    _p["faqs"] = [(_x.get("faq_rename", {}).get(q, q), a) for q, a in _p["faqs"]]

from extras_r import EXTRAS_R
for _p in POSTS_R:
    _x = EXTRAS_R[_p["slug"]]
    _p["title"], _p["desc"] = _x["title"], _x["desc"]
    if _x.get("sections"):
        _p["sections"] = _p["sections"][:-1] + _x["sections"] + _p["sections"][-1:]
    _p["faqs"] = [(_x.get("faq_rename", {}).get(q, q), a) for q, a in _p["faqs"]]

from extras_s import EXTRAS_S
for _p in POSTS_S:
    _x = EXTRAS_S[_p["slug"]]
    _p["title"], _p["desc"] = _x["title"], _x["desc"]
    if _x.get("sections"):
        _p["sections"] = _p["sections"][:-1] + _x["sections"] + _p["sections"][-1:]
    _p["faqs"] = [(_x.get("faq_rename", {}).get(q, q), a) for q, a in _p["faqs"]]

from extras_t import EXTRAS_T
for _p in POSTS_T:
    _x = EXTRAS_T[_p["slug"]]
    _p["title"], _p["desc"] = _x["title"], _x["desc"]
    _p["sections"] = _p["sections"][:-1] + _x["sections"] + _p["sections"][-1:]
    _p["faqs"] = [(_x.get("faq_rename", {}).get(q, q), a) for q, a in _p["faqs"]]

from extras_u import EXTRAS_U
for _p in POSTS_U:
    _x = EXTRAS_U[_p["slug"]]
    _p["title"], _p["desc"] = _x["title"], _x["desc"]
    _p["sections"] = _p["sections"][:-1] + _x["sections"] + _p["sections"][-1:]
    _p["faqs"] = [(_x.get("faq_rename", {}).get(q, q), a) for q, a in _p["faqs"]]

# apply extras and metadata for batch E
import json as _json
from extras_e import EXTRAS
_META = _json.load(open(os.path.join(os.path.dirname(__file__), "meta_e.json"), encoding="utf8"))
for _p in POSTS_E:
    _x = EXTRAS[_p["slug"]]
    _p["title"], _p["desc"] = _META[_p["slug"]]
    _p["sections"] = _p["sections"][:-1] + _x["sections"] + _p["sections"][-1:]
    _p["faqs"] = [(_x["faq_rename"].get(q, q), a) for q, a in _p["faqs"]]

# keyword phrase -> internal URL (first occurrence per article only)
LINKS = [
 ("ECS apprentice card", "/ecs-apprentice-card"),
 ("ECS labourer card", "/ecs-labourer-card"),
 ("Installation Electrician Gold Card", "/ecs-installation-electrician-gold-card"),
 ("ECS Gold Card", "/ecs-installation-electrician-gold-card"),
 ("Health, Safety and Environment assessment", "/ecs-health-safety-environment-assessment"),
 ("health, safety and environment assessment", "/ecs-health-safety-environment-assessment"),
 ("ECS health and safety test", "/ecs-health-and-safety-test-only"),
 ("renewal health and safety test", "/ecs-renewal-health-and-safety-test"),
 ("which ECS test do I need", "/which-ecs-test-do-i-need"),
 ("which ECS test guide", "/which-ecs-test-do-i-need"),
 ("full list of ECS cards", "/ecs-cards"),
 ("ECS cards page", "/ecs-cards"),
 ("group booking service", "/ecs-group-booking"),
 ("book your ECS health and safety test", "/book"),
 ("book your test", "/book"),
 ("start your ECS card application", "/ecscardbooking"),
 ("ECS card application", "/ecscardbooking"),
 ("test centres", "/ecs-test-centre"),
 ("test centre", "/ecs-test-centre"),
 ("London", "/ecs-test-booking-london"),
 ("contact us", "/contact"),
 ("ECS labourer", "/ecs-labourer-card"),
 ("ECS industry placement card guide", "/blog/ecs-industry-placement-card"),
 ("team health and safety training booking", "/blog/team-health-and-safety-training-booking"),
 ("safety training records for employers", "/blog/safety-training-records-for-employers"),
 ("online construction safety courses", "/blog/online-construction-safety-courses-uk"),
 ("mobile health and safety courses", "/blog/mobile-health-and-safety-courses"),
 ("health and safety courses for apprentices", "/blog/health-and-safety-courses-for-apprentices"),
 ("safety awareness training evidence", "/blog/safety-awareness-training-evidence"),
 ("ECS test booking for apprentices", "/blog/ecs-test-booking-for-apprentices"),
 ("ECS test booking for labourers", "/blog/ecs-test-booking-for-labourers"),
 ("ECS test booking for electricians", "/blog/ecs-test-booking-for-electricians"),
 ("guide on how to read ECS test questions", "/blog/how-to-read-ecs-test-questions"),
 ("ECS labourer card guide", "/blog/ecs-labourer-card"),
 ("guide to the ECS apprentice card", "/blog/ecs-apprentice-card"),
 ("ECS wireman panel builder card", "/ecs-wireman-panel-builder-gold-card"),
 ("ECS marine electrician card", "/ecs-marine-electrician-gold-card"),
 ("ECS auto electrician card", "/ecs-auto-electrician-card"),
 ("ECS instruments mechanic card", "/ecs-instruments-mechanic-card"),
 ("ECS gate safe installer card", "/gate-safe-installer-card"),
 ("ECS engineering maintenance electrician card", "/ecs-engineering-maintenance-electrician-gold-card"),
 ("ECS product service engineer card", "/ecs-electrical-product-service-engineer-card"),
 ("ECS electrical winder card", "/ecs-electrical-winder-card"),
 ("ECS distribution networks electrician card", "/ecs-distribution-networks-electrician-card"),
 ("ECS radio television electrician card", "/ecs-radio-television-electrician-card"),
 ("banksman awareness course", "/revision-training-courses"),
 ("CDM awareness course", "/revision-training-courses"),
 ("SHARPS awareness course", "/revision-training-courses"),
 ("temporary works awareness course", "/revision-training-courses"),
 ("workplace safety awareness course", "/revision-training-courses"),
 ("slips trips and falls awareness course", "/revision-training-courses"),
 ("apprentice card guide", "/blog/ecs-apprentice-card"),
 ("ECS site supervisor card guide", "/blog/ecs-site-supervisor-card-guide"),
 ("ECS Gold Card guide", "/blog/ecs-gold-card"),
 ("labourer card guide", "/blog/ecs-labourer-card"),
 ("electrical safety revision guide", "/blog/electrical-safety-revision"),
 ("slips trips falls revision guide", "/blog/slips-trips-falls-revision"),
 ("CDM roles revision guide", "/blog/cdm-roles-revision"),
 ("fire marshal awareness course", "/revision-training-courses"),
 ("hot works awareness course", "/revision-training-courses"),
 ("ladder safety awareness course", "/revision-training-courses"),
 ("LOLER awareness course", "/revision-training-courses"),
 ("noise awareness course", "/revision-training-courses"),
 ("PUWER awareness course", "/revision-training-courses"),
 ("RIDDOR awareness course", "/revision-training-courses"),
 ("work at height awareness course", "/revision-training-courses"),
 ("network infrastructure assistant ECS card", "/network-infrastructure-assistant-ecs-card"),
 ("network infrastructure installer ECS card", "/network-infrastructure-installer-ecs-card"),
 ("LV jointer ECS card", "/lv-jointer-ecs-card"),
 ("telecommunications fitter ECS card", "/ecs-telecommunications-fitter-card"),
 ("cellular network field engineer ECS card", "/ecs-cellular-network-field-engineer-card"),
 ("signal distribution specialist ECS card", "/ecs-signal-distribution-specialist-card"),
 ("telecoms operative ECS card", "/ecs-telecoms-operative-card"),
 ("AV operative technician ECS card", "/ecs-av-operative-av-technician-card"),
 ("broadcast media supervisor ECS card", "/ecs-broadcast-media-supervisor-card"),
 ("PAT testing ECS card", "/pat-testing-card"),
 ("network infrastructure test booking", "/blog/network-infrastructure-test-booking"),
 ("telecommunications fitter test booking", "/blog/telecommunications-fitter-test-booking"),
 ("cellular network engineer test booking", "/blog/cellular-network-engineer-test-booking"),
 ("signal distribution test booking", "/blog/signal-distribution-test-booking"),
 ("AV technician test booking", "/blog/av-technician-test-booking"),
 ("broadcast media supervisor test booking", "/blog/broadcast-media-supervisor-test-booking"),
 ("PAT test booking", "/blog/pat-test-booking-ecs"),
 ("PPE awareness course", "/revision-training-courses"),
 ("fire safety awareness course", "/revision-training-courses"),
 ("risk assessment awareness course", "/revision-training-courses"),
 ("mental health first aid awareness course", "/revision-training-courses"),
 ("lone working awareness course", "/revision-training-courses"),
 ("hand arm vibration awareness course", "/revision-training-courses"),
 ("asbestos awareness course", "/revision-training-courses"),
 ("abrasive wheels awareness course", "/revision-training-courses"),
 ("confined space awareness course", "/revision-training-courses"),
 ("COSHH awareness course", "/revision-training-courses"),
 ("DSE awareness course", "/revision-training-courses"),
 ("electrical safety awareness course", "/revision-training-courses"),
 ("manual handling awareness course", "/blog/manual-handling-awareness-course"),
 ("ECS health and safety course", "/blog/ecs-health-and-safety-course-online"),
 ("ECS contracts manager card", "/ecs-contracts-manager-card"),
 ("ECS project manager card", "/ecs-project-manager-card"),
 ("ECS client representative card", "/ecs-client-representative-card"),
 ("ECS site support occupations card", "/ecs-site-support-occupations-card"),
 ("ECS academically qualified person card", "/ecs-academically-qualified-person-card"),
 ("ECS professionally qualified person card", "/ecs-professionally-qualified-person-pqp-card"),
 ("ECS visitor card", "/ecs-visitor-card"),
 ("FESS apprentice ECS card", "/fess-apprentice-ecs-card"),
 ("ECS site supervisor card", "/ecs-site-supervisor-card"),
 ("FESS apprentice test booking", "/blog/fess-apprentice-test-booking"),
 ("ECS electrical labourer card", "/ecs-electrical-labourer-card"),
 ("ECS trainee electrician card", "/ecs-trainee-electrician-card"),
 ("ECS industry placement card", "/ecs-industry-placement-card-t-level"),
 ("ECS experienced worker card", "/ecs-experienced-worker-card-green-stripe-temporary"),
 ("ECS provisional installation electrician card", "/ecs-provisional-installation-electrician-card"),
 ("ECS approved electrician gold card", "/ecs-approved-electrician-gold-card"),
 ("ECS registered electrician gold card", "/ecs-registered-electrician-gold-card"),
 ("ECS technician gold card", "/ecs-technician-gold-card"),
 ("ECS maintenance electrician gold card", "/ecs-maintenance-electrician-gold-card"),
 ("ECS electrical fitter gold card", "/ecs-electrical-fitter-gold-card"),
 ("ECS card types guide", "/blog/ecs-card-types"),
 ("guide to ECS card renewal", "/blog/ecs-card-renewal"),
 ("ECS standard labourer card", "/ecs-labourer-card"),
 ("signal distribution test", "/ecs-signal-distribution-specialist-test"),
 ("AV technician test", "/ecs-av-technician-test"),
 ("broadcast media supervisor test", "/ecs-broadcast-media-supervisor-test"),
 ("creative industries production test", "/creative-industries-production-test"),
 ("sound engineer test", "/ecs-sound-engineer-test"),
 ("PAT test", "/ecs-portable-appliance-testing-pat-test"),
 ("lecturer assessor test", "/ecs-lecturer-assessor-test"),
 ("visitor supervisor test", "/ecs-visitor-supervisor-test"),
 ("ECS renewal test", "/ecs-renewal-health-and-safety-test"),
 ("installation electrician test booking", "/blog/installation-electrician-test-booking"),
 ("approved electrician test booking", "/blog/approved-electrician-test-booking"),
 ("maintenance electrician test booking", "/blog/maintenance-electrician-test-booking"),
 ("ECS technician test booking", "/blog/ecs-technician-test-booking"),
 ("installation electrician test", "/ecs-installation-electrician-test"),
 ("approved electrician test", "/approved-electrician-test"),
 ("maintenance electrician test", "/ecs-maintenance-electrician-test"),
 ("ECS technician test", "/ecs-technician-test"),
 ("FESS apprentice test", "/ecs-fess-apprentice-test"),
 ("FESS systems technician test", "/fess-systems-technician-engineer-test"),
 ("FESS engineer test", "/ecs-fess-engineer-test"),
 ("network infrastructure test", "/ecs-network-infrastructure-operative-test"),
 ("telecommunications fitter test", "/ecs-telecommunications-fitter-test"),
 ("cellular network engineer test", "/ecs-cellular-network-field-engineer-test"),
 ("ECS HSE revision guide", "/revision-training-courses"),
 ("revision and training courses page", "/revision-training-courses"),
 ("awareness courses", "/revision-training-courses"),
 ("ECS site manager card", "/ecs-site-manager-card"),
 ("contracts manager card", "/ecs-contracts-manager-card"),
 ("group booking page", "/ecs-group-booking"),
 ("book your ECS test", "/book"),
 ("electrical labourer", "/ecs-electrical-labourer-card"),
 ("HS&E test", "/ecs-health-safety-environment-assessment"),
 ("HS&E assessment", "/ecs-health-safety-environment-assessment"),
]
import fixes
import rewrites
POSTS = rewrites.apply(fixes.add_tables(fixes.reword(POSTS)))
import batch1
import batch2
import batch3
import batch4
import batch5
POSTS = batch1.apply(POSTS)
import facts
POSTS = facts.apply(POSTS)
from posts_w import POSTS_W
POSTS = POSTS + POSTS_W
LINKS += [x for x in fixes.EXTRA_LINKS if x[0].lower() not in {l[0].lower() for l in LINKS}]
POST_URL = {p["slug"]: f"/blog/{p['slug']}" for p in POSTS}
CROSS = {  # cross-links between articles, by anchor phrase
 "guide to the ECS health and safety test": "/blog/ecs-health-and-safety-test",
 "guide to what happens if you fail the ECS test": "/blog/fail-the-ecs-test",
 "guide on what happens if you fail the ECS test": "/blog/fail-the-ecs-test",
 "how to book ECS test online": "/blog/book-ecs-test-online",
 "seven-day revision schedule": "/blog/ecs-revision-plan",
 "seven-day plan": "/blog/ecs-revision-plan",
 "revision plan guide": "/blog/ecs-revision-plan",
 "reschedule guide": "/blog/reschedule-ecs-test",
}

def esc(s): return html.escape(s, quote=False)

def linkify(text, used, maxlinks=9, self_url=None):
    pats = sorted(LINKS, key=lambda x: -len(x[0]))
    rx = re.compile("|".join(re.escape(p[0]) for p in pats), re.I)
    amap = {p[0].lower(): p[1] for p in pats}
    def sub(m):
        k = m.group(0).lower()
        url = amap[k]
        if url in used or len(used) >= maxlinks:
            return m.group(0)
        used.add(url)
        return f'<a href="{url}">{m.group(0)}</a>'
    return rx.sub(sub, esc(text)) if False else None

SELF_URL = ""

def render_text(text, used):
    # escape first, then link on the escaped string (phrases contain no special chars except commas)
    t = esc(text)
    pats = sorted(LINKS, key=lambda x: -len(x[0]))
    rx = re.compile(r"\b(?:" + "|".join(re.escape(esc(p[0])) for p in pats) + r")\b", re.I)
    amap = {esc(p[0]).lower(): p[1] for p in pats}
    def sub(m):
        url = amap[m.group(0).lower()]
        if url == SELF_URL:
            return m.group(0)
        if url in used or len(used) >= 9:
            return m.group(0)
        used.add(url)
        return f'<a href="{url}">{m.group(0)}</a>'
    t = rx.sub(sub, t)
    for phrase, url in CROSS.items():
        if phrase in t and url not in used:
            t = t.replace(phrase, f'<a href="{url}">{phrase}</a>', 1); used.add(url)
    return t

def words(s): return re.findall(r"[A-Za-z0-9&’'\-]+", s)

def plain(p):
    parts = [p["title"], p["quick"]]
    for s in p["sections"]:
        parts.append(s["h2"]); parts += s.get("p", []); parts += s.get("ul", [])
        if "table" in s:
            t = s["table"]; parts.append(t["cap"]); parts += t["head"]
            for r in t["rows"]: parts += r
    for q, a in p["faqs"]: parts += [q, a]
    return " ".join(parts)

def metrics(p):
    txt = plain(p); w = len(words(txt))
    kw = p["kw"].lower()
    n = len(re.findall(re.escape(kw), txt.lower()))
    return w, n, round(100 * n / w, 2)

TPL = open(os.path.join(os.path.dirname(__file__), "template.html"), encoding="utf8").read()

def render_post(p, i):
    global SELF_URL
    SELF_URL = "/blog/" + p["slug"]
    used = set()
    body = []
    toc = []
    seen_ids = {"faq"}
    for s in p["sections"]:
        sid = re.sub(r"[^a-z0-9]+", "-", s["h2"].lower()).strip("-")[:60] or "section"
        base_id, n_id = sid, 2
        while sid in seen_ids:
            sid = f"{base_id}-{n_id}"; n_id += 1
        seen_ids.add(sid); toc.append((sid, s["h2"]))
        body.append(f'<section><h2 id="{sid}">{esc(s["h2"])}</h2>')
        for para in s.get("p", [])[:1]:
            body.append(f"<p>{render_text(para, used)}</p>")
        if s.get("ul"):
            body.append("<ul>" + "".join(f"<li>{render_text(x, used)}</li>" for x in s["ul"]) + "</ul>")
        for para in s.get("p", [])[1:]:
            body.append(f"<p>{render_text(para, used)}</p>")
        if "table" in s:
            t = s["table"]
            th = "".join(f'<th scope="col">{esc(h)}</th>' for h in t["head"])
            tr = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>" for r in t["rows"])
            body.append(f'<div class="table-wrap" tabindex="0" role="region" aria-label="{esc(t["cap"])}"><table><caption>{esc(t["cap"])}</caption><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>')
        body.append("</section>")
    if p.get("ext"):
        body.append('<section><h2 id="sources">Useful official links</h2><ul>'+"".join(f'<li><a href="{u}" rel="noopener" target="_blank">{esc(n)}</a></li>' for n,u in p["ext"])+'</ul></section>')
    if p.get("centres"):
        _small = {"of", "upon", "on"}
        _ov = {"newry-ni": "Newry", "wick-caithness": "Wick", "newport-gwent": "Newport (Gwent)", "newport-isle-of-wight": "Newport (Isle of Wight)", "kings-lynn": "King\u2019s Lynn", "isle-of-wight": "Isle of Wight"}
        def _nm(s):
            if s in _ov: return _ov[s]
            return " ".join(w if (i and w in _small) else w.capitalize() for i, w in enumerate(s.split("-")))
        body.append(f'<section><h2>{esc(p["centres_title"])}</h2><ul class="centres">' + "".join(f'<li><a href="/ecs-test-centre-{c}">{esc(_nm(c))}</a></li>' for c in p["centres"]) + "</ul></section>")
    if p.get("linklist"):
        body.append(f'<section><h2>{esc(p["linklist_title"])}</h2><ul class="centres">' + "".join(f'<li><a href="{u}">{esc(t)}</a></li>' for t, u in p["linklist"]) + "</ul></section>")
    toc.append(("faq", "Frequently asked questions"))
    toc_html = ('<nav class="toc" aria-label="In this guide"><strong>In this guide</strong><ol>' + "".join(f'<li><a href="#{a}">{esc(h)}</a></li>' for a, h in toc) + "</ol></nav>") if len(toc) >= 5 else ""
    faq_html = "".join(f"<details><summary>{esc(q)}</summary><p>{render_text(a, used)}</p></details>" for q, a in p["faqs"])
    rel = "".join(
        f'<li><a href="{POST_URL[r]}">{esc(next(x["title"] for x in POSTS if x["slug"] == r))}</a></li>' for r in p["related"])
    tags = "".join(f"<li>{esc(t)}</li>" for t in p["tags"])
    w, n, d = metrics(p)
    mins = max(3, round(w / 200))
    url = f"{SITE}/blog/{p['slug']}"
    faq_ld = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faqs"]]}
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BlogPosting", "@id": url + "#article", "headline": p["title"], "description": p["desc"],
         "inLanguage": "en-GB", "about": [{"@type": "Thing", "name": p["kw"]}], "datePublished": DATE, "dateModified": DATE,
         "mainEntityOfPage": {"@type": "WebPage", "@id": url},
         "image": {"@type": "ImageObject", "url": SITE + "/img/blog-og.png", "width": 1200, "height": 630},
         "articleSection": p["tags"][0] if p["tags"] else "ECS cards",
         "keywords": ", ".join([p["kw"]] + p["lsi"]), "wordCount": w, "timeRequired": f"PT{max(3, round(w / 200))}M",
         "isPartOf": {"@type": "Blog", "@id": SITE + "/blog#blog", "name": "ApplyECSCard blog", "url": SITE + "/blog"},
         "author": {"@type": "Organization", "name": "ApplyECSCard Editorial Team", "url": SITE + "/"},
         "publisher": {"@type": "Organization", "@id": SITE + "/#org", "name": "ApplyECSCard", "url": SITE + "/", "logo": {"@type": "ImageObject", "url": SITE + "/img/logo.png", "width": 500, "height": 500}},
         "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["#quick-answer", "h1"]}},
        faq_ld,
        {"@type": "Organization", "@id": SITE + "/#org", "name": "ApplyECSCard", "url": SITE + "/",
         "address": {"@type": "PostalAddress", "streetAddress": "120 City Road", "addressLocality": "London", "postalCode": "EC1V 2NX", "addressCountry": "GB"},
         "areaServed": {"@type": "Country", "name": "United Kingdom"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
            {"@type": "ListItem", "position": 3, "name": p["title"], "item": url}]}]}
    out = TPL
    rep = {"{{TITLE}}": esc(p["title"]), "{{DESC}}": html.escape(p["desc"]), "{{URL}}": url,
           "{{KEYWORDS}}": html.escape(", ".join([p["kw"]] + p["lsi"])), "{{DATE}}": DATE,
           "{{H1}}": esc(p["title"]), "{{QUICK}}": esc(p["quick"]), "{{BODY}}": "\n".join(body),
           "{{FAQ}}": faq_html, "{{RELATED}}": rel, "{{TAGS}}": tags, "{{MINS}}": str(mins),
           "{{LD}}": json.dumps(ld, ensure_ascii=False).replace("</", "<\\/"),
           "{{TOC}}": toc_html, "{{SECTION}}": html.escape(p["tags"][0] if p["tags"] else "ECS cards"),
           "{{ARTICLETAGS}}": "\n  ".join(f'<meta property="article:tag" content="{html.escape(t_)}">' for t_ in p["tags"])}
    for k, v in rep.items(): out = out.replace(k, v)
    return out, used

os.makedirs(f"{ROOT}/blog", exist_ok=True)
report = []
for i, p in enumerate(POSTS):
    out, used = render_post(p, i)
    open(f"{ROOT}/blog/{p['slug']}.html", "w", encoding="utf8").write(out)
    w, n, d = metrics(p)
    report.append((p["slug"], len(p["title"]), len(p["desc"]), len(p["faqs"]), w, n, d, len(used)))

print(f"{'slug':28} title desc faqs words kw  dens% links")
bad = False
for r in report:
    flag = ""
    if not 55 <= r[1] <= 60: flag += " TITLE"
    if not 150 <= r[2] <= 155: flag += " DESC"
    if not 8 <= r[3] <= 10: flag += " FAQ"
    if not 1.6 <= r[6] <= 2.4: flag += " DENS"
    print(f"{r[0]:28} {r[1]:5} {r[2]:4} {r[3]:4} {r[4]:5} {r[5]:3} {r[6]:5} {r[7]:4}{flag}")

# index page
cards = ""
for p in POSTS:
    cards += f'<article class="card"><h2><a href="/blog/{p["slug"]}">{esc(p["title"])}</a></h2><p>{esc(p["desc"])}</p><ul class="tags">' + "".join(f"<li>{esc(t)}</li>" for t in p["tags"][:3]) + "</ul></article>"
idx_ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "CollectionPage", "@id": SITE + "/blog#page", "name": "ECS Card and Test Guides", "url": SITE + "/blog", "inLanguage": "en-GB",
     "isPartOf": {"@type": "WebSite", "name": "ApplyECSCard", "url": SITE + "/"}, "breadcrumb": {"@id": SITE + "/blog#crumbs"}, "mainEntity": {"@id": SITE + "/blog#list"}},
    {"@type": "Blog", "@id": SITE + "/blog#blog", "name": "ApplyECSCard blog", "url": SITE + "/blog", "inLanguage": "en-GB",
     "publisher": {"@type": "Organization", "name": "ApplyECSCard", "url": SITE + "/", "logo": {"@type": "ImageObject", "url": SITE + "/img/logo.png"}}},
    {"@type": "BreadcrumbList", "@id": SITE + "/blog#crumbs", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"}]},
    {"@type": "ItemList", "@id": SITE + "/blog#list", "numberOfItems": len(POSTS), "itemListElement": [
        {"@type": "ListItem", "position": n + 1, "name": q["title"], "url": f"{SITE}/blog/{q['slug']}"} for n, q in enumerate(POSTS)]}]}
idx = open(os.path.join(os.path.dirname(__file__), "index_template.html"), encoding="utf8").read().replace("{{CARDS}}", cards).replace("{{DATE}}", DATE).replace("{{LD}}", json.dumps(idx_ld, ensure_ascii=False).replace("</", "<\\/"))
open(f"{ROOT}/blog/index.html", "w", encoding="utf8").write(idx)

# --- RSS feed (/blog/feed.xml) ---
import email.utils, datetime
_pub = email.utils.format_datetime(datetime.datetime.fromisoformat(DATE).replace(hour=9, tzinfo=datetime.timezone.utc))
_items = "".join(f"<item><title>{html.escape(q['title'])}</title><link>{SITE}/blog/{q['slug']}</link><guid isPermaLink=\"true\">{SITE}/blog/{q['slug']}</guid><pubDate>{_pub}</pubDate><description>{html.escape(q['desc'])}</description>" + "".join(f"<category>{html.escape(t_)}</category>" for t_ in q["tags"][:3]) + "</item>" for q in POSTS)
open(f"{ROOT}/blog/feed.xml", "w", encoding="utf8").write(f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>ApplyECSCard blog</title><link>{SITE}/blog</link><description>Plain-English UK guides on ECS cards, assessments, documents and renewals.</description><language>en-GB</language><lastBuildDate>{_pub}</lastBuildDate><atom:link href="{SITE}/blog/feed.xml" rel="self" type="application/rss+xml"/>{_items}</channel></rss>')

# --- keep sitemap.xml in sync with the blog (idempotent) ---
SM = f"{ROOT}/sitemap.xml"
sm = open(SM, encoding="utf8").read()
sm = re.sub(r"[ \t]*<url><loc>" + re.escape(SITE) + r"/blog(?:/[^<]*)?</loc>.*?</url>\n?", "", sm)
add = f'  <url><loc>{SITE}/blog</loc><lastmod>{DATE}</lastmod><priority>0.8</priority></url>\n'
for p in POSTS:
    add += f'  <url><loc>{SITE}/blog/{p["slug"]}</loc><lastmod>{DATE}</lastmod><priority>0.7</priority></url>\n'
sm = sm.replace("</urlset>", add + "</urlset>")
open(SM, "w", encoding="utf8").write(sm)
print("sitemap synced:", len(POSTS) + 1, "blog URLs; total", sm.count("<loc>"))

# re-apply the top call to action after every rebuild
import runpy, os
runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts", "add-top-cta.py"))
