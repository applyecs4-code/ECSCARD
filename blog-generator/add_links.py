"""Run after build.py: gives every blog post at least 2 inbound links under 'Keep reading'."""
import glob,re,os,collections
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','site','blog'))
S={f[:-5]:open(f,encoding='utf-8').read() for f in glob.glob('*.html') if f!='index.html'}
L=lambda s:set(re.findall(r'href="/blog/([a-z0-9-]+)"',s))
inn=collections.Counter(t for k,s in S.items() for t in L(s)-{k})
words=lambda k:set(k.split('-'))-{'ecs','the','for','test','card','a','to','and','course','booking','revision','awareness'}
added=collections.Counter();changed=set()
for t in sorted(S):
    while inn[t]<2:
        c=[k for k in S if k!=t and t not in L(S[k]) and added[k]<3 and 'Keep reading' in S[k]]
        if not c: break
        k=max(sorted(c),key=lambda k:(len(words(k)&words(t))*3+len(set(k.split('-'))&set(t.split('-')))-added[k]))
        title=re.search(r'<h1>(.*?)</h1>',S[t],re.S)[1]
        i=S[k].index('Keep reading');m=re.compile(r'</(ul|ol)>').search(S[k],i)
        if not m: added[k]=9;continue
        S[k]=S[k][:m.start()]+f'<li><a href="/blog/{t}">{title}</a></li>'+S[k][m.start():]
        inn[t]+=1;added[k]+=1;changed.add(k)
for k in changed: open(k+'.html','w',encoding='utf-8').write(S[k])
print('changed',len(changed),'links',sum(v for v in added.values() if v<9),'still_under_2',sum(inn[t]<2 for t in S))
