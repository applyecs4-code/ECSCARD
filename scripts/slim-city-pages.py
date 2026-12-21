#!/usr/bin/env python3
"""Cuts repeated text from the templated city pages. Keeps <head>; only local facts plus one link to the shared guide.
Run from repo root, after gen-centre-pages.py if that is ever re-run."""
import ast,glob,html,json,math,os,re
here=os.path.dirname(os.path.abspath(__file__)); S=os.path.join(here,'..','site')
g=open(os.path.join(here,'gen-centre-pages.py'),encoding='utf-8').read()
env={}
for node in ast.parse(g).body:
    if isinstance(node,ast.Assign) and any(n in ('D','R','NI','CC') for t in node.targets for n in [getattr(x,'id',None) for x in ast.walk(t)]):
        exec(compile(ast.Module([node],[]),'gen','exec'),env)
D=env['D']
def miles(a,b):
    p,q,dp,dl=map(math.radians,(a[3],b[3],b[3]-a[3],b[4]-a[4]))
    return 7918*math.asin(math.sqrt(math.sin(dp/2)**2+math.cos(p)*math.cos(q)*math.sin(dl/2)**2))
def name(c): return D[c][0] if c in D else c.replace('-',' ').title()
done=0
for f in sorted(glob.glob(S+'/ecs-test-*.html')):
    m=re.match(r'ecs-test-(centre|booking)-(.+)\.html',os.path.basename(f))
    if not m: continue
    s=open(f,encoding='utf-8').read(); kind,c=m.groups()
    tag=re.search(r'<main class="(lp|city)">',s)
    if not tag: continue
    n=html.escape(name(c)); parts=[]
    if kind=='booking': parts.append(f'<h1>Book an ECS test in {n}</h1>\n<p>Send us your card type and preferred dates, and we will check what is available around {n}. Your booking exists only once you have a confirmation.</p>')
    else: parts.append(f'<h1>ECS test centre options near {n}</h1>\n<p>We do not list a venue in {n} unless we can confirm it. Ask us for the current options before you plan travel, or choose a remotely invigilated test.</p>')
    if c in D:
        _,county,region,*_,towns=D[c]
        place=', '.join(dict.fromkeys(x for x in (county,region) if x!=D[c][0]))
        parts.append(f'<h2>Places to compare</h2>\n<p>{n}{" is in "+html.escape(place) if place else ""}. If dates are limited, ask about {html.escape(towns[0])}, {html.escape(towns[1])} or {html.escape(towns[2])} as well.</p>')
        near=sorted((miles(D[c],D[k]),k) for k in D if k!=c and os.path.exists(f'{S}/ecs-test-centre-{k}.html'))[:3]
        if near: parts.append(f'<p>Other areas we cover: '+', '.join(f'<a href="/ecs-test-centre-{k}">{html.escape(name(k))}</a>' for d,k in near)+'.</p>')
    links=['<a class="btn" href="/book">Request a test date</a>']
    other='centre' if kind=='booking' else 'booking'
    extra=f' See also <a href="/ecs-test-{other}-{c}">{"venue options" if other=="centre" else "booking a test"} in {n}</a>.' if os.path.exists(f'{S}/ecs-test-{other}-{c}.html') else ''
    parts.append(f'<p>{links[0]}</p>\n<p>Format, pass mark, ID and revision are the same everywhere, so we explain them once in the <a href="/ecs-health-safety-environment-assessment">ECS assessment guide</a>.{extra}</p>\n<p>ApplyECSCard is an independent support service, not a test venue, ECS or the JIB.</p>')
    main=f'<main class="{tag.group(1)}">\n'+'\n'.join(parts)+'\n</main>'
    s=re.sub(r'(?s)<main class="(?:lp|city)">.*?</main>',lambda _:main,s)
    # FAQ markup must match what is visible
    def ld(x):
        j=json.loads(x.group(1))
        if j.get('@type')=='FAQPage': return ''
        if '@graph' in j: j['@graph']=[i for i in j['@graph'] if i.get('@type')!='FAQPage']
        return '<script type="application/ld+json">'+json.dumps(j,ensure_ascii=False)+'</script>'
    s=re.sub(r'(?s)<script type="application/ld\+json">(.*?)</script>',ld,s)
    open(f,'w',encoding='utf-8').write(s); done+=1
print('slimmed',done)
