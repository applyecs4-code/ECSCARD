"""Bring titles to 55-60 and descriptions to 150-155 characters on non-blog pages."""
import re,glob,html,os,zlib,itertools
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","site"))
SKIP={"header","footer","cart","login"}
def clean(s): return re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>","",s))).strip()
def pick(opts,lo,hi,seed):
    ok=[o for o in opts if lo<=len(o)<=hi]
    return ok[zlib.crc32(seed.encode())%len(ok)] if ok else None
ENDS={"centre":["Book Your H&S Test","H&S Test Booking","Test Booking Help","Booking Help","Book Your Test","Booking Guide","Booking","Book Online","Guide","Health and Safety Test","Health and Safety Test Booking","ECS Health and Safety Test Booking Help","ECS Health and Safety Test Booking Guide"],
 "test":["Book Online","Booking Guide","What to Expect","Booking and Revision","UK Booking Guide","UK","Guide","Format and Booking","Topics and Booking","Format, Topics and Booking","Booking and Revision Guide","How to Book and Prepare","How to Book and Prepare in the UK","UK Booking and Revision Guide"],
 "card":["How to Apply","UK Requirements","Requirements","Eligibility Guide","UK","Guide","UK Guide","Apply Online","Requirements and Steps","How to Apply in the UK","Eligibility and How to Apply","UK Requirements and How to Apply","Who Qualifies and How to Apply"],
 "page":["ApplyECSCard","ApplyECSCard UK","ECS Card Help","ECS Card Help UK","UK Guide","UK ECS Card Help","ECS Cards and Tests","ECS Card and Test Help","ECS Card and Test Help UK","UK ECS Card and Test Guidance"]}
ENDS["city"]=ENDS["centre"]
def title(kw,kind,seed):
    o=[]
    for e in ENDS[kind]:
        last=e.split()[0]
        if kind!="page" and last in ("UK","Guide","Booking","Test") and last in kw.split(): continue
        o+=[f"{kw}: {e}",f"{kw} | {e}"]
        o+=[f"{kw}: {e} 2026",f"{kw} | {e} | ApplyECSCard"]
    return pick(o,55,60,seed)
A={"centre":["Looking for an {k}?","Planning to use an {k}?","Booking at an {k}?","Need help with an {k}?"],
   "city":["Planning your {k}?","Arranging {k}?","Need help with {k}?","Looking into {k}?"],
   "test":["Preparing for the {k}?","Booking the {k}?","Planning to sit the {k}?","Need the {k}?"],
   "card":["Applying for the {k}?","Need the {k}?","Planning to get the {k}?","Interested in the {k}?"],
   "page":["{k}:","{k} from ApplyECSCard:","About {k}:","{k} at ApplyECSCard:"]}
B={"centre":["See how to book","Check how to book","Learn how to book","Find out how to book"],
   "test":["See how to book","Check how to book","Learn how to book","Find out how to book"],
   "card":["See who can apply","Check who qualifies","Learn who can apply","Find out who qualifies"],
   "page":["clear information","plain guidance","straightforward help","useful details"]}
B["city"]=B["centre"]
C={"centre":["your health and safety test","the ECS assessment","your ECS test","the health, safety and environment test"],
   "test":["the test","your assessment","this ECS test","your ECS test"],
   "card":["for it","and how to apply","for this ECS card","and what to prepare"],
   "page":["for UK electrical workers","on ECS cards and tests","for people working on UK sites","about ECS cards and assessments"]}
C["city"]=C["centre"]
D=["what ID to bring and how to prepare","which documents to bring and how to revise","what to check before you pay and how to get ready","how to prepare","what to bring","what to do next",
   "which documents you need and what happens next","how to revise and what to take with you on the day","and get ready","the steps involved and how to avoid common delays",
   "the steps to follow","what to expect on the day","how to avoid delays","what evidence you need before you start"]
E_=["",""," Start here."," Read our guide."," Plain English help."," Clear UK guidance."," Independent UK help."," Get support today."]
def desc(kw,kind,seed):
    o=[]
    for a,b,c,d,e in itertools.product(A[kind],B[kind],C[kind],D,E_):
        join=", " if not d.startswith(("and ","with ")) else " "
        o.append(f"{a.format(k=kw)} {b} {c}{join}{d}.{e}")
    return pick(o,150,155,seed)
HAND={"book":"CITB Test Booking for ECS Card: Book Online | ApplyECSCard","contact":"Contact ApplyECSCard | ECS Card and Test Booking Help UK",
"e-learning-checkout-2":"E-Learning Checkout | Online Safety Courses | ApplyECSCard",
"emergency-security-systems-installer-level-3-ecs-card":"Emergency and Security Systems Installer ECS Card (Level 3)",
"privacy-policy":"Privacy Policy | How ApplyECSCard Handles Your Personal Data",
"terms-and-conditions":"Terms and Conditions for Using ApplyECSCard Booking Services",
"ecs-cards":"All ECS Card Types in the UK: Find the Right Card for You",
"faq":"ECS Card and Test FAQs: Booking, Eligibility and Documents",
"index":"ECS Card Application and ECS Test Booking Help in the UK"}
for k,v in HAND.items(): assert 55<=len(v)<=60,(k,len(v))
report={"title":0,"desc":0,"canon":0,"miss":[]}
for f in sorted(glob.glob("*.html")):
    n=f[:-5]
    if n in SKIP: continue
    t=open(f,encoding="utf8").read(); old=t
    mt=re.search(r"<title>(.*?)</title>",t,re.S); md=re.search(r'(<meta\s+name="description"\s+content=")([^"]*)(")',t)
    h=re.search(r"<h1[^>]*>(.*?)</h1>",t,re.S)
    if not mt: continue
    name=clean(h[1]) if h else clean(mt[1]).split("|")[0]
    name=re.split(r"\s+[-–—|]\s+|:\s",name)[0].strip(" ?.")
    kind="page"
    if n.startswith("ecs-test-centre-"): kind="centre"
    elif n.startswith("ecs-test-booking-"): kind="city"
    elif n.endswith("-test") or n.endswith("-test-only") or n.endswith("assessment"): kind="test"
    elif "card" in n and n not in("ecs-cards","ecscardbooking"): kind="card"
    if kind in("centre","city"): name=re.sub(r"^(ECS Test (Centre|Booking) .+?)( Book.*)?$",r"\1",name)
    if len(name)>45: name=clean(mt[1]).split("|")[0].strip()
    k=name
    if n in HAND or not 55<=len(clean(mt[1]))<=60:
        new=HAND.get(n) or title(k,kind,n)
        if new:
            t=t.replace(mt[0],f"<title>{html.escape(new,quote=False)}</title>",1); report["title"]+=1
            t=re.sub(r'((?:property="og:title"|name="twitter:title")\s+content=")[^"]*(")',lambda m:m[1]+html.escape(new)+m[2],t)
        else: report["miss"].append((n,"title",k))
    if not md or not 150<=len(html.unescape(md[2]))<=155:
        new=desc(k,kind,n)
        if new:
            if md: t=t.replace(md[0],md[1]+html.escape(new)+md[3],1)
            else: t=t.replace("</title>",f'</title>\n<meta name="description" content="{html.escape(new)}">',1)
            t=re.sub(r'((?:property="og:description"|name="twitter:description")\s+content=")[^"]*(")',lambda m:m[1]+html.escape(new)+m[2],t)
            report["desc"]+=1
        else: report["miss"].append((n,"desc",k))
    if 'rel="canonical"' not in t and "noindex" not in t:
        t=t.replace("</head>",f'<link rel="canonical" href="https://applyecscard.co.uk/{"" if n=="index" else n}">\n</head>',1); report["canon"]+=1
    if t!=old: open(f,"w",encoding="utf8").write(t)
print(report["title"],report["desc"],report["canon"],len(report["miss"]),report["miss"][:30])
titles={}
for f in glob.glob("*.html"):
    m=re.search(r"<title>(.*?)</title>",open(f).read(),re.S)
    if m: titles.setdefault(m[1],[]).append(f)
print("duplicate titles",[v for v in titles.values() if len(v)>1])
