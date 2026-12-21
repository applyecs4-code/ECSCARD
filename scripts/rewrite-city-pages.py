import glob,re,json,html,os
S=os.path.join(os.path.dirname(__file__),'..','site')
CSS=':root{color-scheme:light}body{margin:0;background:#fff;color:#1d2733;font:17px/1.65 Arial,sans-serif}.city{max-width:780px;margin:auto;padding:24px 18px}.city h1{font-size:1.9rem;line-height:1.25}.city h2{margin-top:2rem;font-size:1.3rem}.city a{color:#0057a8}.city .btn{display:inline-block;background:#0057a8;color:#fff;padding:12px 22px;border-radius:6px;text-decoration:none}.city summary{cursor:pointer;font-weight:bold;padding:8px 0}'
done=0
for f in sorted(glob.glob(S+'/ecs-test-*.html')):
    s=open(f,encoding='utf-8').read()
    m=re.match(r'ecs-test-(booking|centre)-(.+)\.html',os.path.basename(f))
    if not m or not any(k in s for k in ('Fast-track your','Planning to use an ECS Test Centre')): continue
    kind,slug=m.groups(); c=slug.replace('-',' ').title()
    can=re.search(r'<link[^>]*rel="canonical"[^>]*>',s); can=can.group(0) if can else f'<link rel="canonical" href="https://applyecscard.co.uk/ecs-test-{kind}-{slug}">'
    fee=re.search(r'£\s?\d+(\.\d\d)?',s); fee=fee.group(0) if fee else None
    other='centre' if kind=='booking' else 'booking'
    if kind=='booking':
        title=f'Book Your ECS Test in {c} | ApplyECSCard'; h1=f'Booking your ECS test in {c}'
        desc=f'Book the ECS health, safety and environmental assessment near {c}. See what you need, how booking works and how to prepare. Independent service.'
        intro=f'Need an ECS test date in or around {c}? Send us your details and preferred dates, and we will check what is available and help you book. You are only booked once you receive confirmation.'
    else:
        title=f'ECS Test Centre {c}: Where to Take Your Test'; h1=f'Taking your ECS test near {c}'
        desc=f'Looking for an ECS test centre near {c}? Check your options, the test format and what ID to bring before you book. Independent UK help.'
        intro=f'If you live or work near {c}, you may be able to sit the assessment at a test centre or take it online with a remote invigilator. Venues and dates change, so check the venue name and full address before you travel.'
    qa=[('What is the ECS test?','It is the ECS Health, Safety and Environmental assessment. Most ECS card applications need a pass or an accepted exemption.'),
        ('How many questions are there?','There are 50 multiple-choice questions to answer in 30 minutes. You need at least 43 correct answers to pass.'),
        ('Can I take the test online?','Remotely invigilated assessments can be taken at home or at work. You need a quiet room to yourself, current photo ID, a stable internet connection and a working webcam.'),
        ('Does passing give me an ECS card?','Not on its own. You also need to meet the qualification and experience requirements for the card you are applying for.')]
    if fee: qa.append(('How much does booking through you cost?',f'Our indicative total fee is {fee}. Please check the final price before you pay.'))
    faq=''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in qa)
    ld=json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in qa]},ensure_ascii=False)
    page=f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{can}
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<style>{CSS}</style>
<script type="application/ld+json">{ld}</script>
</head>
<body>
<div id="header-container"></div>
<script src="header.js"></script>
<main class="city">
<h1>{h1}</h1>
<p>{intro}</p>
<p><a class="btn" href="/ecscardbooking">Start your booking</a></p>
<h2>How booking works</h2>
<ol><li>Tell us which card you are applying for and when you are free.</li><li>We check available dates, either at a centre or online.</li><li>Read your confirmation carefully for the date, time and venue.</li></ol>
<h2>Before the day</h2>
<p>Revise from the current ECS revision guide and try a few timed practice papers. Bring valid photo ID and your booking confirmation, and allow plenty of time for travel.</p>
<p>You can also check the official venue list at ecscard.org.uk/venues. ApplyECSCard is an independent support service, not ECS or the JIB.</p>
<h2>Common questions</h2>
{faq}
<p>Still unsure? Email <a href="mailto:booking@applyecscard.co.uk">booking@applyecscard.co.uk</a>. You can also read about <a href="/ecs-test-{other}-{slug}">{"test centre options" if kind=="booking" else "booking a test"} in {c}</a> or see <a href="/ecs-cards">all ECS cards</a>.</p>
</main>
</body>
</html>
'''
    if not os.path.exists(f'{S}/ecs-test-{other}-{slug}.html'): page=re.sub(r' You can also read about <a.*?</a> or see',' You can also see',page)
    open(f,'w',encoding='utf-8').write(page); done+=1
print(done)
