#!/usr/bin/env python3
"""Light plain-English pass on paragraphs, list items and FAQ answers. Safe to run twice. Legal pages skipped."""
import os,re,glob,json
S=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','site')
R=[('It is','It’s'),('it is','it’s'),('You are','You’re'),('you are','you’re'),('We are','We’re'),('we are','we’re'),('That is','That’s'),('that is','that’s'),
('There is','There’s'),('there is','there’s'),('does not','doesn’t'),('is not','isn’t'),('are not','aren’t'),('you will','you’ll'),('You will','You’ll'),('we will','we’ll'),('We will','We’ll'),('cannot','can’t'),
('In order to','To'),('in order to','to'),('Prior to','Before'),('prior to','before'),('Utilise','Use'),('utilise','use'),('Commence','Start'),('commence','start'),('Additionally,','Also,'),('Furthermore,','Also,'),('Moreover,','Also,'),('In addition,','Also,')]
# contractions read wrong at the end of a clause ("where it is."), so require a following word
P=[(re.compile(r'\b'+re.escape(a)+(r'\b' if a.endswith(' to') or a.endswith(',') else r'\b(?=\s+[a-z0-9])')),b) for a,b in R]
def plain(t):
    for p,b in P: t=p.sub(b,t)
    return t
def block(m):
    return m.group(1)+''.join(x if x.startswith('<') else plain(x) for x in re.split(r'(<[^>]+>)',m.group(2)))+m.group(3)
def ld(m):
    def walk(v):
        if isinstance(v,dict): return {k:(plain(x) if k=='text' and isinstance(x,str) else walk(x)) for k,x in v.items()}
        return [walk(x) for x in v] if isinstance(v,list) else v
    try: j=json.loads(m.group(2))
    except ValueError: return m.group(0)
    return m.group(1)+json.dumps(walk(j),ensure_ascii=False).replace('</','<\\/')+m.group(3)
n=0
for f in glob.glob(S+'/**/*.html',recursive=True):
    if re.search(r'terms|privacy|refund|cookie|disclaimer',os.path.basename(f)): continue
    s=open(f,encoding='utf-8',errors='surrogateescape').read()
    parts=re.split(r'(?is)(<script\b.*?</script>|<style\b.*?</style>)',s)
    for i,x in enumerate(parts):
        if x.lower().startswith('<script') and 'ld+json' in x[:80]: parts[i]=re.sub(r'(?s)^(<script[^>]*>)(.*)(</script>)$',ld,x)
        elif not x.lower().startswith(('<script','<style')): parts[i]=re.sub(r'(?s)(<(?:p|li)\b[^>]*>)(.*?)(</(?:p|li)>)',block,x)
    t=''.join(parts)
    if t!=s: open(f,'w',encoding='utf-8',errors='surrogateescape').write(t); n+=1
print('pages changed',n)
