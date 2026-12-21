#!/usr/bin/env python3
"""UK spelling in visible text, titles and meta; lang=en-GB; missing og tags. Safe to run twice."""
import os,re,glob,collections
S=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','site')
W={'center':'centre','centers':'centres','color':'colour','colors':'colours','organization':'organisation','organizations':'organisations','organize':'organise','organized':'organised',
'authorize':'authorise','authorized':'authorised','authorization':'authorisation','recognize':'recognise','recognized':'recognised','analyze':'analyse','minimize':'minimise','prioritize':'prioritise',
'specialize':'specialise','specialized':'specialised','labor':'labour','behavior':'behaviour','enroll':'enrol','enrollment':'enrolment','fulfill':'fulfil','meter':'metre','meters':'metres',
'catalog':'catalogue','defense':'defence','aluminum':'aluminium','optimize':'optimise','utilize':'use','customize':'customise','apologize':'apologise','summarize':'summarise'}
del W['meter'],W['meters']  # an electrical "meter" is correct in UK English
rx=re.compile(r'(?<![@/\-_.])\b('+'|'.join(W)+r')\b(?![\-_@/]|\.\w)',re.I)
hits=collections.Counter()
def uk(t):
    def f(m):
        a=m.group(0); b=W[a.lower()]; hits[a.lower()]+=1
        return b.upper() if a.isupper() else b.capitalize() if a[0].isupper() else b
    return rx.sub(f,t)
for p in glob.glob(S+'/**/*.html',recursive=True):
    s=open(p,encoding='utf-8',errors='surrogateescape').read()
    parts=re.split(r'(?is)(<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->|<[^>]+>)',s)
    for i,x in enumerate(parts):
        if not x.startswith('<'): parts[i]=uk(x)
        elif re.match(r'(?i)<meta\s[^>]*(name="(description|keywords|twitter:title|twitter:description)"|property="og:(title|description)")',x):
            parts[i]=re.sub(r'(content=")([^"]*)',lambda m:m.group(1)+uk(m.group(2)),x)
    t=''.join(parts)
    if re.search(r'e-learning-checkout',p):
        t=re.sub(r'<html\b[^>]*>','<html lang="en-GB">',t,1)
        ti=re.search(r'<title>(.*?)</title>',t,re.S)
        if 'og:title' not in t and ti: t=t.replace('</title>',f'</title>\n<meta property="og:title" content="{ti.group(1).strip()}">',1)
    if t!=s: open(p,'w',encoding='utf-8',errors='surrogateescape').write(t)
print(dict(hits))
