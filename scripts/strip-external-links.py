"""Remove every clickable link that points to another website. Map embeds are kept. Safe to re-run."""
import re,glob,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
EXT=r'(?:https?:)?//(?!(?:www\.)?applyecscard\.co\.uk)'
DROP=r'facebook\.com|twitter\.com|linkedin\.com|goo\.gl|maps\.google|google\.com/maps|wa\.me'
n=0
for f in glob.glob("site/**/*.html",recursive=True):
    t=open(f,encoding="utf8").read(); o=t
    t=t.replace("applyapplyecscard.co.uk","applyecscard.co.uk")
    t=re.sub(r'<section class="sources">.*?</section>\n?','',t,flags=re.S)
    def a(m):
        href=m[1]; inner=m[2]
        if re.search(DROP,href) or not re.sub(r'<[^>]+>','',inner).strip(): return ""
        return inner
    t=re.sub(r'<a\b[^>]*?href=["\']('+EXT+r'[^"\']*)["\'][^>]*>(.*?)</a>',a,t,flags=re.S)
    if t!=o: open(f,"w",encoding="utf8").write(t); n+=1
print("files changed",n)
