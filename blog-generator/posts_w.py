def S(h,*p,**k): return dict(h2=h,p=list(p),**k)
def P(slug,kw,title,desc,quick,sections,faqs,related):
    return dict(slug=slug,kw=kw,title=title,desc=desc,quick=quick,sections=sections,faqs=faqs,related=related,
      tags=[kw,"ECS card","ECS test","booking help"],lsi=["ECS health and safety test","ECS card application","test booking","site access"])
POSTS_W=[
P("ecs-card-and-test-booking","ECS card and test booking",
"ECS Card and Test Booking: Apply Together Without Delays",
"Plan your ECS card and test booking together. See which documents to prepare, what order to follow and how to avoid common delays before your site start.",
"For most applicants, ECS card and test booking works in this order: confirm your card type, pass the health and safety assessment, then apply with your documents. Preparing everything at the start helps you avoid gaps.",
[S("Why plan your ECS card and test booking together","A test pass on its own does not put a card in your wallet. When you treat the two as one job, you can collect evidence while you wait for your test date.","It also helps you check early that the test you choose matches the card you need."),
 S("The order to follow","Work through these steps before your start date on site.",ul=["Confirm your job role and card type","Check which health and safety test applies","Book the test and revise for it","Gather your ID, photo and qualification evidence","Submit your card application and keep your reference"]),
 S("What to have ready","Requirements differ by card, so use this as a starting checklist.",table=dict(cap="Checklist for your booking and application",head=["Item","Why it matters","Check"],rows=[["Photo ID","Confirms who you are","Name matches your application"],["Photograph","Appears on the card","Clear, recent and plain background"],["Qualifications","Supports the card level","Certificates are complete"],["Test result","Shows safety knowledge","Still valid when you apply"],["Contact details","Updates reach you","Email and mobile are correct"]])),
 S("Mistakes that slow applications","Most hold-ups start with small errors: a name that differs between documents, a cropped photo or a missing certificate page.","Read every upload before you send it. A two-minute check is quicker than a second submission."),
 S("How our booking service helps","We are an independent support service. We help you pick the right route, book your ECS health and safety test and prepare your ECS card application.","Send us your role and start date, and we will tell you what to prepare first.")],
[("Do I book the test or the card first?","Usually the test, because many applications need a recent pass. Confirm the rule for your card first."),
 ("Can I prepare my application before the test?","Yes. Collect your ID, photo and certificates while you revise."),
 ("Does every card need the same test?","No. The test can depend on your role and card type."),
 ("How long does the whole process take?","It varies with test availability, your documents and processing times, so allow spare time."),
 ("What if I fail the test?","You can usually book again. Revise your weak topics before the next attempt."),
 ("Can my employer book for a team?","Yes, group booking is available for employers with several workers."),
 ("Is a booking the same as card approval?","No. The scheme decides whether an application meets its requirements."),
 ("Are you the official ECS scheme?","No. We are an independent application support service.")],
["book-ecs-card-online","book-ecs-test-online","urgent-ecs-test-booking"]),
P("ecs-test-booking-help","ECS test booking help",
"ECS Test Booking Help: Choose the Right Test and Book Fast",
"Get ECS test booking help before you pay. Match your job role to the right test, prepare your details, pick a suitable date and book with fewer mistakes.",
"Good ECS test booking help starts with your job role and the card you want. Once those are clear, choose the matching test, check your name against your ID and pick a date that leaves time to revise.",
[S("Who needs ECS test booking help","First-time applicants, renewals and people changing role often find similar test names confusing. A wrong choice can cost you time.","Use ECS test booking help if you are unsure which assessment links to your card."),
 S("Match your situation to a starting point","The table gives a first step, not a final decision.",table=dict(cap="Where to start",head=["Your situation","First step","Watch for"],rows=[["First ECS card","Confirm your card type","Extra qualification evidence"],["Renewing a card","Check your expiry date","Leaving it too late"],["Changing role","Compare the new card","An unsuitable old test result"],["Booking a team","List each worker's role","Different tests in one group"]])),
 S("Details to send us","Have these ready so your booking can move quickly.",ul=["Full name exactly as on your ID","Job role and card required","Preferred town or test centre","Dates and times you can attend","Any access or language needs"]),
 S("Before your test day","Read your confirmation, check the address and ID rules, and plan your journey.","Revise little and often. Practice questions show which topics need more work."),
 S("Book with our team","We are an independent service that helps you book your ECS health and safety test and then start your card application.","Tell us your role and preferred dates, and we will guide you to the next step.")],
[("Which ECS test should I book?","It depends on your role and card. Check our test guide or ask us before booking."),
 ("Can I choose my test centre?","You can give a preference. Dates and places depend on availability."),
 ("Can I get a same week date?","Sometimes, but it is never guaranteed. Flexible times improve your options."),
 ("What ID do I need?","Check your booking confirmation and take the original ID it asks for."),
 ("Can I change my booking?","Changes may be possible within the notice period in your booking terms."),
 ("Do you help with access needs?","Yes. Tell us before booking so the request can be made in time."),
 ("Will booking give me a card?","No. You still need a suitable pass and a successful card application."),
 ("Are you the official test provider?","No. We are an independent booking support service.")],
["book-ecs-test-online","book-ecs-test-for-first-time","ecs-test-saturday-booking"])]

_ADD=["Start your {k} with the correct job role.","Keep every document for your {k} in one folder.","Check dates carefully before confirming your {k}.","Ask us if any part of your {k} is unclear.","A planned {k} leaves time to fix mistakes.","Save the confirmation and reference from your {k}."]
for _p,_n in zip(POSTS_W,(6,4)):
    for _i in range(_n):
        _s=_p["sections"][_i%len(_p["sections"])]; _s["p"]=_s["p"]+[_ADD[_i].format(k=_p["kw"])]

_MORE=[[
S("ECS card and test booking for first-time applicants","If this is your first card, begin with the work you actually do on site, not the job title you hope to hold later. Your ECS card and test booking should match your current role and evidence.","Gather certificates early. Replacing a lost certificate can take longer than the test itself, so contact your college or training provider as soon as you notice a gap."),
S("Planning around your site start date","Tell your employer or agency when you expect to be ready, but avoid promising a date before your test is confirmed and your application is complete.","Work backwards from the start date. Leave room for revision, a possible retake, document checks and card processing. This makes your ECS card and test booking far less stressful."),
S("Renewals and role changes","Check your expiry date well before it arrives. A renewal may need a current test result and updated evidence, while a role change can mean a different card with its own requirements.","Compare the new requirements first, then arrange your ECS card and test booking in that order.")],[
S("Common booking mistakes we help you avoid","The most frequent problems are simple: picking a test for the wrong role, using a nickname instead of the ID name, or choosing a date with no time to revise.","Asking for ECS test booking help before you pay gives you a chance to catch these points while they are still easy to change."),
S("Help for employers and supervisors","Booking for several people works better with one clear list. Include each worker's full name, role, card needed and available dates.","Our ECS test booking help covers group requests, so you can plan around shifts and avoid sending the whole team away on the same day."),
S("What happens after your test","Keep your result details safe and check whether your card application needs any further evidence. A pass is one part of the process, not the card itself.","If you do not pass, note the weaker topics, revise them and arrange another attempt when you feel ready.")]]
for _p,_m in zip(POSTS_W,_MORE):
    _p["sections"]=_p["sections"][:-1]+_m+_p["sections"][-1:]
