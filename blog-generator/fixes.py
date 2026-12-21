"""Final SEO pass: official external links, wording, extra internal keyword links."""
import re
H="https://www.hse.gov.uk/"
TOPICS=[("asbestos",H+"asbestos/","HSE guidance on asbestos"),("electric",H+"electricity/","HSE guidance on electrical safety"),
("isolation",H+"electricity/","HSE guidance on electrical safety"),("coshh",H+"coshh/","HSE guidance on hazardous substances (COSHH)"),
("noise",H+"noise/","HSE guidance on noise at work"),("vibration",H+"vibration/","HSE guidance on vibration at work"),
("riddor",H+"riddor/","HSE guidance on RIDDOR reporting"),("height",H+"work-at-height/","HSE guidance on work at height"),
("ladder",H+"work-at-height/","HSE guidance on work at height"),("scaffold",H+"work-at-height/","HSE guidance on work at height")]
BASE=[("https://www.ecscard.org.uk/","The official ECS card scheme website"),(H+"construction/index.htm","HSE health and safety guidance for construction")]
def sources(slug):
    out=[(u,t) for k,u,t in TOPICS if k in slug][:1]+BASE
    li="".join(f'<li><a href="{u}" rel="noopener" target="_blank">{t}</a></li>' for u,t in out)
    return f'<section class="sources"><h2>Official sources to check</h2><ul>{li}</ul></section>'
def reword(o):
    if isinstance(o,str):
        o=re.sub(r"\bA comprehensive understanding\b","A full understanding",o)
        o=re.sub(r"\ba comprehensive understanding\b","a full understanding",o)
        o=re.sub(r"\bComprehensive\b","Thorough",o)
        return re.sub(r"\bcomprehensive\b","thorough",o)
    if isinstance(o,dict): return {k:reword(v) for k,v in o.items()}
    if isinstance(o,list): return [reword(v) for v in o]
    if isinstance(o,tuple): return tuple(reword(v) for v in o)
    return o
EXTRA_LINKS=[("health and safety test","/ecs-health-and-safety-test-only"),("revision","/revision-training-courses"),("ECS card","/ecs-cards"),("ECS test","/ecs-test")]

TABLE={"cap":"Safety behaviour scenarios at a glance","head":["Situation","Responsible action"],"rows":[
["A colleague removes a guard","Stop, make safe if you can and report it"],["You spot a hazard while passing","Warn others and tell the right person"],
["A near miss happens","Report it promptly and factually"],["A new starter seems unsure","Explain the site rule and offer help"]]}
def add_tables(posts):
    for p in posts:
        if p["slug"]=="safety-behaviours-revision": p["sections"][-2]["table"]=TABLE
    return posts
