def S(h, *p, ul=None):
    d = {"h2": h, "p": list(p)}
    if ul: d["ul"] = ul
    return d

ADD = {
"ecs-trainee-electrician-card": [
 S("What to ask your training provider before you apply",
   "Five minutes of questions can save you from applying for the wrong card. Get the answers in writing, so your application matches what your provider holds on file.",
   ul=["Is my programme a formal industry training programme that leads to a Gold Card?","Which trainee level do my current certificates support?","Will you register me with the JIB, or do I apply myself?","Which document proves my enrolment and start date?","What happens to my card if I pause or change course?"]),
 S("Keeping your progress on track",
   "Treat the expiry date as a deadline for planning, not just for renewal. The official ECS FAQ says trainee cards are valid for 24 months and cannot be renewed, so check the date on your card and speak to your provider well before it arrives.",
   "Once a month, compare your logbook with the units you still need. If your work has been mostly containment and cabling, ask your supervisor for time on isolation, testing observation or fault finding. A gap spotted early is far easier to fill than one found just before assessment.")],
"ecs-apprentice-card": [
 S("The health and safety assessment for apprentices",
   "The official ECS apprentice card page states that there are no exemptions for direct apprentice card applications. You need a current ECS Health, Safety and Environmental Assessment, which is valid for two years. The CITB test used for CSCS cards is not accepted.",
   "Book early in your apprenticeship, revise fire safety as well as general site topics, and keep the result with your Training Agreement."),
 S("If you change employer during your apprenticeship",
   "Apprenticeships do not always run in a straight line. A change of employer can leave your records out of step, so deal with it straight away.",
   ul=["Tell your training provider and ask for an updated Training Agreement.","Check whether your JIB registration details need amending.","Ask your old employer for a record of the work you completed.","Keep your assessment result, certificates and card together."])],
"ecs-labourer-card": [
 S("What a labourer can and cannot do",
   "Agree your duties with your supervisor on day one. The card supports a helper role, so craft work such as terminating, testing or installing circuits is outside it.",
   ul=["Typical support tasks include unloading, moving materials and keeping work areas clear.","You may help to set out equipment when a competent person directs you.","Do not isolate, connect or test circuits.","If someone asks you to do electrical work, stop and speak to your supervisor."]),
 S("If you want to become an electrician later",
   "A labourer card can get you on site, but time spent labouring does not turn it into a qualification. Look for an apprenticeship if you can train with an employer, or ask a training provider about other formal routes that lead to a Gold Card.",
   "While you work, note the tasks you see, ask which qualification your employer values, and keep every certificate. It will help you hold a useful conversation with a provider.")],
"toolbox-talk-revision": [
 S("A ten-minute talk on trailing cables",
   "Imagine second-fix work has started and extension leads now cross a shared corridor. A useful talk names the hazard and the place, explains who could trip, and agrees one fix, such as moving the supply point or routing leads overhead on suitable hangers.",
   "It ends with a question to the team: where else is this happening? Someone usually knows. The supervisor notes the answer, gives the action to a named person and checks it later that day."),
 S("How to answer scenario questions",
   "Look for the choice that shares information and acts on it. Be wary of answers that carry on regardless or rely on memory alone.",
   ul=["You did not understand the talk: ask before starting the task.","You arrived late: ask for a briefing before you begin.","The control described will not work in your area: tell your supervisor.","Conditions have changed since the talk: stop, report and ask for an updated briefing."])],
"housekeeping-revision-for-ecs-test": [
 S("Housekeeping during electrical work",
   "Electrical tasks leave their own kind of mess: cable offcuts, stripped sheath, empty drums, loose fixings and lifted floor tiles. Each one needs a plan before the job starts.",
   ul=["Collect offcuts in a bag or tub as you cut.","Never leave a floor opening uncovered or unguarded.","Keep access to distribution boards and isolators clear.","Separate waste that your site collects for recycling, such as metal and cardboard.","Put battery chargers on a clear, suitable surface away from combustible waste."]),
 S("A five-minute end-of-task check",
   "Before you walk away, stand where the next person will enter and look from there. Check the floor, the escape route, the access equipment and anything left live or open. Remove your waste, return tools and report what you cannot make safe yourself.",
   "In a test question, pick the answer that deals with the hazard promptly and safely. Waiting for the cleaner is rarely the right choice.")],
}

FIX = {
"ecs-apprentice-card": [
 ("Safety requirements vary, and some apprentices are exempt from the separate assessment.","You will also need a current assessment pass."),
 ("Assessment result or exemption evidence if required","Current ECS assessment result"),
 ("No. Some are exempt through their apprenticeship, so check before booking.","For a direct apprentice card application, yes. The official ECS page says there are no exemptions."),
 ("and any safety evidence your route requires","and a current ECS health and safety assessment"),
 ("Processing for an ECS apprentice card is typically 15 to 20 working days once the file is complete.","Check the current processing time with the scheme when you apply."),
 ("Typically 15 to 20 working days after a complete application.","Times change, so check with the scheme. A complete, clear application avoids extra queries.")],
"ecs-labourer-card": [
 ("15 to 20 working days","Check when you apply"),
 ("About five years, check current rules","Check the current period"),
 ("Typically 15 to 20 working days after a complete application.","Times change, so check with the scheme when you apply."),
 ("About five years is usual. Confirm the current period and check your card's expiry date.","Check the current period on the official ECS website and the expiry date on your card.")],
}

def apply(posts):
    for p in posts:
        k = p["slug"]
        def walk(v):
            if isinstance(v, str):
                for a, b in FIX.get(k, []):
                    v = b if v == a else v.replace(a, b)
                return v
            if isinstance(v, dict): return {x: walk(y) for x, y in v.items()}
            if isinstance(v, (list, tuple)): return type(v)(walk(x) for x in v)
            return v
        if k in FIX:
            for key in ("quick", "sections", "faqs"): p[key] = walk(p[key])
        if k in ADD:
            p["sections"] = p["sections"][:-1] + ADD[k] + p["sections"][-1:]
        if k == "ecs-apprentice-card":
            p["ext"] = list(p.get("ext", [])) + [("Official ECS apprentice card page", "https://www.ecscard.org.uk/card-types/apprentices-and-trainees/apprentice-electrician")]
    return posts
