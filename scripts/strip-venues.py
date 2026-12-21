import glob,re,os
S=os.path.join(os.path.dirname(__file__),'..','site')
def end(s,i):
    d=0
    for m in re.compile(r'<div\b|</div>').finditer(s,i):
        d+=1 if m.group(0)=='<div' else -1
        if d==0: return m.end()
note='<div class="test-centres"><h2>Finding a test venue</h2><p>Venues and dates change. We confirm the venue name and full address when you book, and you can check the official list at ecscard.org.uk/venues.</p></div>'
done=[];names=set()
for f in sorted(glob.glob(S+'/ecs-test-*.html')):
    s=open(f,encoding='utf-8',newline='').read()
    if 'class="centre-card"' not in s: continue
    i=s.find('<div class="test-centres"'); j=end(s,i) if i>=0 else None
    if not j: print('SKIP',f); continue
    names.update((os.path.basename(f),n.strip()) for n in re.findall(r'class="centre-card".*?<h\d[^>]*>(.*?)</h\d>',s[i:j],re.S))
    s=s[:i]+note+s[j:]
    open(f,'w',encoding='utf-8',newline='').write(s); done.append(f)
left=sum(1 for f,n in names if n in open(S+'/'+f,encoding='utf-8').read())
print(len(done),'stripped; venue names still in text:',left)
print([ (f,n) for f,n in sorted(names) if n in open(S+'/'+f,encoding='utf-8').read()][:5])
