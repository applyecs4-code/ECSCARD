# Makes one WebP title card per static blog: site/img/blog/<slug>-guide.webp  (run again after adding posts)
import glob,os,re,html,textwrap
from PIL import Image,ImageDraw,ImageFont
os.makedirs('site/img/blog',exist_ok=True)
F='/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'
big,small=ImageFont.truetype(F%'-Bold',54),ImageFont.truetype(F%'',30)
for f in glob.glob('site/blog/*.html'):
    slug=os.path.basename(f)[:-5]
    if slug=='index': continue
    m=re.search(r'<h1[^>]*>(.*?)</h1>',open(f,encoding='utf-8').read(),re.S)
    title=html.unescape(re.sub(r'<[^>]+>','',m[1])).strip() if m else slug.replace('-',' ')
    im=Image.new('RGB',(1200,630),'#005BAC'); d=ImageDraw.Draw(im)
    d.rectangle([0,540,1200,630],fill='#ffffff')
    y=90
    for line in textwrap.wrap(title,30)[:5]:
        d.text((80,y),line,font=big,fill='#ffffff'); y+=78
    d.text((80,566),'ApplyECSCard guide',font=small,fill='#005BAC')
    im.save(f'site/img/blog/{slug}-guide.webp','WEBP',quality=78)
