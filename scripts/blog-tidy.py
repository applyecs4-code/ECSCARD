# Max 8 FAQs and paragraphs of about 60 words in static blogs. Safe to run again.
import re,glob,json
words=lambda t:len(re.sub(r'<[^>]+>','',t).split())
def split(m):
    attr,body=m[1],m[2]
    if words(body)<=60: return m[0]
    parts=[];cur=''
    for x in re.split(r'(?<=[.!?]) +(?=[A-Z<])',body):
        balanced=all(len(re.findall(rf'<{t}[ >]',cur))==cur.count(f'</{t}>') for t in ('a','strong','em','b','i','span'))
        if cur and words(cur+' '+x)>60 and balanced: parts.append(cur);cur=x
        else: cur=(cur+' '+x).strip()
    parts.append(cur)
    return ''.join(f'<p{attr}>{p}</p>' for p in parts)
def ld(m):
    d=json.loads(m[2]); changed=False
    for n in (d.get('@graph',[d]) if isinstance(d,dict) else d):
        if n.get('@type')=='FAQPage' and len(n['mainEntity'])>8: n['mainEntity']=n['mainEntity'][:8];changed=True
    return m[1]+json.dumps(d,ensure_ascii=False).replace('</','<\\/')+m[3] if changed else m[0]
def faq(m):
    n=[0]
    def keep(x): n[0]+=1; return x[0] if n[0]<=8 else ''
    return re.sub(r'<details\b.*?</details>',keep,m[0],flags=re.S)
for f in glob.glob('site/blog/*.html'):
    if f.endswith('index.html'): continue
    s=open(f,encoding='utf-8').read()
    t=re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)',ld,s,flags=re.S)
    t=re.sub(r'<section class="faq".*?</section>',faq,t,flags=re.S)
    t=re.sub(r'<p( [^>]*)?>((?:(?!</p>).)*)</p>',lambda m:split((m[0],m[1] or '',m[2])),t,flags=re.S)
    if t!=s: open(f,'w',encoding='utf-8').write(t)
