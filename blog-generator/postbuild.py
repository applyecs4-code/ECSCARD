"""Run after build.py: restores internal links, practical sections and removes scheme-site links."""
import glob,re,os,runpy
here=os.path.dirname(os.path.abspath(__file__));root=os.path.join(here,'..')
for n in ('enrich.py','add_links.py'):
    runpy.run_path(os.path.join(here,n),run_name='__main__')
P=re.compile(r'<a\b[^>]*href=["\']https?://(?:www\.)?(?:ecscard\.org\.uk|sjib\.org\.uk|jib\.org\.uk)[^>]*>(.*?)</a>',re.S|re.I)
for f in glob.glob(os.path.join(root,'site','**','*.html'),recursive=True):
    s=open(f,encoding='utf-8',errors='surrogateescape').read();t=P.sub(r'\1',s)
    if t!=s: open(f,'w',encoding='utf-8',errors='surrogateescape').write(t)

runpy.run_path(os.path.join(root,'scripts','humanize.py'),run_name='__main__')
runpy.run_path(os.path.join(root,'scripts','uk-seo.py'),run_name='__main__')
