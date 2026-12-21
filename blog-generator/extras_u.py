import json, os
_TD = json.load(open(os.path.join(os.path.dirname(__file__), "u_td.json"), encoding="utf8"))

def X(slug, h1, a1, a2, h2, b1, b2):
    return {"title": _TD[slug][0], "desc": _TD[slug][1], "faq_rename": {},
            "sections": [{"h2": h1, "p": [a1, a2]}, {"h2": h2, "p": [b1, b2]}]}

EXTRAS_U = {}
def add(slug, *a): EXTRAS_U[slug] = X(slug, *a)

add("ecs-test-booking-for-site-managers",
 "Handing over site cover for ECS test booking for site managers",
 "Brief your deputy a few days before the appointment. Hand over the programme, the permits in progress and the key contacts, and agree who makes decisions while you are away. That is the most practical part of ECS test booking for site managers.",
 "Keep your phone on silent in the test, but tell the team when you will be back. A clear handover means the site runs safely and you can concentrate.",
 "Using your experience well",
 "Experience helps with scenario questions because you have seen the situations. Even so, ECS test booking for site managers should include a short revision of the current rules, as habits can drift over the years.",
 "Focus on CDM duties, permits, reporting and emergency arrangements, which sit at the heart of a management role.")

add("ecs-test-booking-for-new-employees",
 "A simple process for ECS test booking for new employees",
 "Write the process down once and reuse it. A one-page checklist that covers role, card, ID, booking and revision turns ECS test booking for new employees into routine admin rather than a scramble.",
 "Assign one person to own the process, so nothing falls between HR, the site team and the new starter.",
 "Supporting the new starter",
 "A new starter may be nervous about the test, especially if it is their first. Share revision guides and explain what to expect. Supportive onboarding makes ECS test booking for new employees a positive start.",
 "Keep a record of dates, results and card details, so renewals are planned well before expiry.")

add("ecs-test-booking-in-bad-weather",
 "Having a back-up for ECS test booking in bad weather",
 "Decide in advance what you will do if conditions are poor. Know the latest time you can leave, which alternative route or train you would use and who you will call. A back-up plan is the heart of ECS test booking in bad weather.",
 "If conditions are severe, do not take risks. Ring the provider, explain and ask about options.",
 "Staying calm when plans change",
 "Delays can raise stress, which is the last thing you need before an assessment. Take a moment, breathe and focus on what you can control. Calm thinking makes ECS test booking in bad weather easier to manage.",
 "Once you have rebooked, use the extra time to revise a little more, and the test will feel easier.")

add("ecs-test-booking-with-access-needs",
 "Keeping a record for ECS test booking with access needs",
 "Save any emails or notes about what has been agreed. If a centre confirms step-free access or a quiet waiting area, keep that message. It makes ECS test booking with access needs smoother on the day, because staff can see what was promised.",
 "Take a copy with you, in case someone at the desk is not aware of the arrangement.",
 "Looking after yourself on the day",
 "Plan breaks, travel and refreshments so that you arrive comfortable and ready. Travel fatigue can affect concentration, so allow extra time and avoid rushing.",
 "Tell the centre staff if anything is not as agreed. Good communication is the key to ECS test booking with access needs that works for you.")

add("ecs-test-booking-for-college-leavers",
 "Turning college learning into test success",
 "College gives you a good foundation, but the assessment has its own style. For ECS test booking for college leavers, add practice questions to your routine, so you get used to the wording and the scenarios.",
 "Look at your college notes on health and safety and compare them with our revision guides.",
 "Looking after your future card",
 "Your first card is the start of a career record. Keep copies of every certificate and every result, because you will need them for renewals and upgrades. ECS test booking for college leavers is the first step on a longer path.",
 "Ask your employer or placement provider about future cards, so you can plan the next step early.")

add("ecs-test-booking-for-a-new-contract",
 "Keeping the client informed during ECS test booking for a new contract",
 "If there is any risk to your start date, tell the contractor early. Explain what you have booked and when you expect the card. Clear communication makes ECS test booking for a new contract less stressful for everyone.",
 "Most managers prefer an early warning to a surprise on the first morning.",
 "Planning beyond the first day",
 "Check when your card and assessment will next expire, and note it in your diary. Long contracts can run past expiry dates, and renewing mid-job is harder than renewing before it starts.",
 "A little forward planning after ECS test booking for a new contract saves trouble later in the year.")

add("missing-ecs-booking-confirmation",
 "Acting quickly on a missing ECS booking confirmation",
 "Check as soon as you realise it has not arrived, not the night before. A missing ECS booking confirmation found a week early is a small admin task, while one found on the morning is a crisis.",
 "Set a reminder to look for the email within an hour of booking, so you can fix any problem straight away.",
 "Keeping your records tidy",
 "Create a folder called ECS in your email and move every booking, receipt and result into it. Take a screenshot of the confirmation too. Good records make a missing ECS booking confirmation easy to resolve.",
 "Write the date, time and address in your phone calendar as a second safety net.")

add("ecs-test-id-requirements",
 "Checking ECS test ID requirements early",
 "Check your ID a week before the test, not the night before. If a document is out of date or damaged, you need time to sort it. Meeting ECS test ID requirements is mostly about early attention to detail.",
 "Look at the name, the photo and the expiry date, and compare them with your booking.",
 "What to do if there is a problem",
 "If you cannot meet ECS test ID requirements because a document is missing or expired, contact the provider straight away. They can explain what is acceptable and whether the date needs to move.",
 "Do not wait until you reach the centre, because by then there is little that anyone can do.")

add("late-for-ecs-test",
 "Staying calm if you are late for ECS test day",
 "Panic leads to mistakes, so take a breath and make the call. Being honest about the delay helps the centre decide what to do. If you are late for ECS test slots, calm communication is your best tool.",
 "Do not rush your journey in a way that puts you or others at risk.",
 "Turning it into a plan",
 "If you cannot sit the test, ask about the next step and write down what you are told. Then book the next slot as soon as possible, so your momentum is not lost.",
 "Use the new date to revise further and learn from what happened. Many people find that being late for ECS test day once is enough to build excellent habits.")

add("change-name-on-ecs-card",
 "Keeping records straight when you change name on ECS card details",
 "Make a simple list of every place your name appears: ID, bank, employer, card and test booking. Tick each one off as you update it. It helps you change name on ECS card details without missing a record.",
 "Keep copies of the evidence you send, along with the date and who you sent it to.",
 "Timing the change",
 "If you have a test or renewal coming up, think carefully about the order. It is often smoother to update your ID first and make sure your booking matches before you change name on ECS card records.",
 "Ask the provider or the scheme if you are unsure which name to use during the transition.")

add("update-ecs-card-details",
 "Making it easy to update ECS card details",
 "Set a yearly reminder to check that your address, phone number and email are correct. A five-minute check makes it easy to update ECS card details before a problem appears.",
 "Add the card's expiry date to the same reminder so renewals do not catch you out.",
 "When your employer changes",
 "A new employer often means new site requirements. Check whether your card and assessment still meet them, and tell the scheme if the change needs reporting.",
 "Keeping this information current helps you update ECS card details at the right time, rather than in a hurry when a contract starts.")

add("ecs-card-photo-guide",
 "A quick routine for a better ECS card photo",
 "Try a simple routine: clean the lens, find soft light, stand a short distance from a plain wall and ask someone to take several shots. A good ECS card photo usually takes only a few minutes.",
 "Check the result on a bigger screen before you upload it.",
 "If your photo is rejected",
 "Do not be discouraged. Read the reason, retake the picture and submit again. A rejected ECS card photo is one of the most common and easiest delays to fix.",
 "Keep the approved image saved, as you can often use a similar one for renewals if it still looks like you.")

add("budgeting-for-ecs-card-costs",
 "Planning your ECS card costs month by month",
 "If you know a renewal is coming, set aside a small amount each month. Spreading ECS card costs makes the bill easier to handle when the test and application fall due.",
 "Add travel and time off to the plan, not just the fees.",
 "Getting value from your spend",
 "Revision is the cheapest way to protect your investment. A few hours of preparation can prevent a retake, which would double your ECS card costs for the same card.",
 "Keep receipts and ask your employer about contributions, because it is easy to overlook support that is on offer.")

add("ecs-multiple-choice-tips",
 "Putting ECS multiple choice tips into practice",
 "Do a set of ten questions and apply the routine on each one: read, predict, check all options, rule out, choose. Using these ECS multiple choice tips consistently turns them into habit.",
 "Afterwards, look at your errors and ask which step you skipped.",
 "Common traps in the options",
 "Examiners often include an answer that is almost right but misses one condition, or one that sounds safe but breaks a rule. These ECS multiple choice tips help you spot them by reading every word.",
 "When in doubt, return to the principle: is it safe, is it lawful and is it the first thing to do?")

add("sleep-before-the-ecs-test",
 "A realistic plan for sleep before the ECS test",
 "Set an alarm to remind you to start winding down. Put your phone away, dim the lights and do something calm. Good sleep before the ECS test often begins an hour before bed.",
 "Avoid long scrolling sessions, which can keep your mind active.",
 "Making the morning easy",
 "Lay out your clothes, ID and keys the night before so the morning is calm. A smooth start protects the benefit of good sleep before the ECS test.",
 "Eat a light breakfast and drink water, and leave early enough to arrive relaxed.")

add("ecs-revision-with-a-study-partner",
 "Getting more from ECS revision with a study partner",
 "Swap roles often. When you explain a topic to your partner, you learn it better yourself. This is one of the biggest benefits of ECS revision with a study partner.",
 "Take notes on anything either of you finds tricky, and return to it the next day.",
 "Keeping it honest and friendly",
 "Agree to be straight with each other. If an answer is wrong, say so kindly and explain why. Good humour and honesty keep ECS revision with a study partner productive.",
 "End each session with a short target for next time, so you both keep moving forward.")

add("ecs-revision-for-visual-learners",
 "Building a simple system for ECS revision for visual learners",
 "Choose one colour for hazards, another for controls and a third for the law. When you apply the same colours every time, ECS revision for visual learners becomes quicker and clearer.",
 "Keep your diagrams to a single page per topic.",
 "Using what you see on site",
 "Photos from real jobs are powerful revision tools. Take a picture of a tidy and an untidy workspace and note the differences. Seeing the hazard helps you remember the rule, which is the heart of ECS revision for visual learners.",
 "Look at warning signs too, since the safety signs revision guide links colours and shapes with meaning.")

add("mewp-safety-revision",
 "Linking MEWP safety revision to real jobs",
 "Think about the last time you used a platform. What did you check first? Where was the ground? What was above you? Answering these questions makes MEWP safety revision real and memorable.",
 "Write three checks you would always carry out.",
 "Why the details matter",
 "Small details decide safety on a platform, such as the tyre condition, the guardrails and the controls at ground level. MEWP safety revision teaches you to look for them before you lift off.",
 "If in doubt, lower the platform and ask. That attitude is what test questions reward.")

add("excavation-safety-revision",
 "Linking excavation safety revision to electrical work",
 "Electricians meet excavations when laying supplies, installing lighting columns or working on external wiring. Excavation safety revision is therefore directly relevant, not a topic for groundworkers alone.",
 "Think about the permits and plans you would expect before a trench is opened near you.",
 "Staying out of danger",
 "Never enter an unsupported trench, and never work beneath a load or near a moving machine. Excavation safety revision gives you the confidence to say no and to ask for the right controls.",
 "A short conversation with the supervisor before work begins can prevent a serious incident.")

add("site-induction-revision",
 "Getting more from a site induction",
 "Treat the induction as the first safety task of the day. Listen for emergency arrangements, routes and rules, then ask about anything unclear. Active attention is the best site induction revision you can do.",
 "Make a quick note of the assembly point and the first aid contact.",
 "Remembering what you learned",
 "Use your phone to photograph the site plan if allowed, and review it during your first break. Site induction revision is easier when the details are fresh.",
 "If your work changes to a new area, ask whether extra briefing is needed.")

add("housekeeping-revision-for-ecs-test",
 "Making housekeeping revision part of your day",
 "Treat every task as a chance to practise. Clear your area, store tools and remove waste before you leave. Doing so turns housekeeping revision into a daily habit.",
 "Notice the places where clutter builds up and think about why.",
 "Why housekeeping links to other topics",
 "Poor housekeeping causes slips, fires and blocked escape routes, so it connects with several other test topics. Housekeeping revision is an easy way to strengthen your understanding of all of them.",
 "When a question mentions rubbish, cables or blocked exits, think about the simple fix first.")

add("110v-tools-revision",
 "A quick routine for 110V tools revision",
 "Before every use, look at the plug, the lead and the casing. If anything looks damaged, stop. This simple routine is the practical core of 110V tools revision.",
 "Check for inspection labels and make sure they are in date.",
 "Why reduced voltage is not risk-free",
 "Reduced voltage cuts the danger of a fatal shock, but burns, fire and trips remain. 110V tools revision should remind you that good habits are still essential.",
 "Battery tools remove the lead completely, which is why many sites prefer them.")

add("overhead-power-lines-revision",
 "Making overhead power lines revision practical",
 "On your next site, stop at the gate and look up. Note any lines and think about the route plant and deliveries will take. Overhead power lines revision becomes real when you see it in front of you.",
 "Ask who has planned the work near the lines and what controls are in place.",
 "Thinking about emergencies",
 "Know what the site plan says about contact with a line, and make sure you know the emergency contacts. Overhead power lines revision includes knowing what to do, as well as how to avoid the problem.",
 "The safe response always involves keeping others away and calling for help.")

add("toolbox-talk-revision",
 "Getting value from toolbox talk revision",
 "Listen actively, and write down one point from each talk. Over a few weeks, you will have a useful list. Toolbox talk revision is more effective when it reflects what you actually hear on site.",
 "Ask a question each time, as it keeps you engaged.",
 "Giving a good talk",
 "If you ever lead one, keep it short, specific and practical. Use a real example from the site, and invite comments. Toolbox talk revision helps you see why simple, focused briefings work.",
 "Record who attended and what was covered, so the talk counts as evidence.")

add("stress-and-wellbeing-revision",
 "Making stress and wellbeing revision personal",
 "Think about how pressure shows up for you: tiredness, short temper or poor sleep. Recognising your own signs makes stress and wellbeing revision more meaningful.",
 "Think too about who you could talk to if things become hard.",
 "Looking out for others",
 "Safety culture includes noticing how colleagues are doing. A quick, kind check can make a difference. Stress and wellbeing revision reminds us that looking after each other is part of safe work.",
 "If you are worried about your own health, speak to your GP as well as your employer.")

EXTRAS_U["ecs-test-booking-in-bad-weather"]["faq_rename"] = {"Is a mid-morning slot safer in winter?": "Is a mid-morning slot safer for ECS test booking in bad weather?", "Can I choose a closer centre in winter?": "Can I choose a closer centre for ECS test booking in bad weather?"}
EXTRAS_U["ecs-test-booking-for-college-leavers"]["faq_rename"] = {"How long should I revise?": "How long should I revise before ECS test booking for college leavers?", "Can my employer book for me?": "Can my employer help with ECS test booking for college leavers?"}
EXTRAS_U["late-for-ecs-test"]["faq_rename"] = {"Should I save the centre's phone number?": "Should I save the centre's number in case I am late for ECS test day?", "How early should I arrive?": "How early should I arrive so I am not late for ECS test day?"}
