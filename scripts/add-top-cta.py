import glob,os,re
R=os.path.join(os.path.dirname(__file__),'..')
# first keyword found in the slug wins: (keyword, card page, test page)
M=[('fess-apprentice','/fess-apprentice-ecs-card','/ecs-fess-apprentice-test'),
('apprentice','/ecs-apprentice-card','/ecs-health-and-safety-test-only'),
('electrical-labourer','/ecs-electrical-labourer-card',None),('labourer','/ecs-labourer-card',None),
('trainee','/ecs-trainee-electrician-card',None),('approved-electrician','/ecs-approved-electrician-gold-card','/approved-electrician-test'),
('installation-electrician','/ecs-installation-electrician-gold-card','/ecs-installation-electrician-test'),
('maintenance-electrician','/ecs-maintenance-electrician-gold-card','/ecs-maintenance-electrician-test'),
('technician','/ecs-technician-gold-card','/ecs-technician-test'),('site-supervisor','/ecs-site-supervisor-card',None),
('site-manager','/ecs-site-manager-card',None),('project-manager','/ecs-project-manager-card',None),
('contracts-manager','/ecs-contracts-manager-card',None),('visitor','/ecs-visitor-card',None),
('gold-card','/ecs-installation-electrician-gold-card',None),('pat-test','/pat-testing-card','/ecs-portable-appliance-testing-pat-test'),
('telecommunications','/ecs-telecommunications-fitter-card','/ecs-telecommunications-fitter-test'),
('renewal','/ecs-cards','/ecs-renewal-health-and-safety-test')]
def page(u): return u and os.path.exists(R+'/site'+u+'.html')
def box(slug):
    hit=next((m for m in M if m[0] in slug),(None,None,None))
    links=[]
    if page(hit[1]) and hit[1]!='/ecs-cards': links.append(f'<a href="{hit[1]}">See the card requirements</a>')
    else: links.append('<a href="/ecs-cards">Compare all ECS cards</a>')
    if page(hit[2]): links.append(f'<a href="{hit[2]}">About this test</a>')
    else: links.append('<a href="/which-ecs-test-do-i-need">Which test do I need?</a>')
    return (f'<div class="cta cta-top"><p>Ready to get started? Book your test or apply for your card.</p>'
        f'<a class="btn" data-cta="top-test-{slug}" href="/book">Book your ECS test</a> '
        f'<a class="btn" data-cta="top-card-{slug}" href="/ecscardbooking">Apply for your ECS card</a>'
        f'<p>{" · ".join(links)}</p></div>')
n=0
for f in glob.glob(R+'/site/blog/*.html'):
    slug=os.path.basename(f)[:-5]; s=open(f,encoding='utf-8',newline='').read()
    if slug=='index' or 'cta-top' in s: continue
    s,k=re.subn(r'(<aside id="quick-answer".*?</aside>)',lambda m:m.group(1)+'\n      '+box(slug),s,count=1,flags=re.S)
    if k: open(f,'w',encoding='utf-8',newline='').write(s); n+=1
print(n,'pages')
