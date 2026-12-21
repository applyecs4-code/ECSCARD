import re
TIME = "Processing times change, so check the current figure with the scheme when you apply."
SWAP = {
 "Some apprentices are exempt, and some newer cards ask for a different qualification.": "Direct apprentice card applications have no assessment exemption, and some newer cards ask for a different qualification.",
 "Possibly not, if the course is an accepted exemption for your route.": "For a direct ECS apprentice card application you still need the assessment, because no exemptions apply.",
}

def fix(v):
    if isinstance(v, str):
        for a, b in SWAP.items():
            v = v.replace(a, b)
        if not re.search(r"\d+ (to|and) \d+ working days", v):
            return v
        if len(v) < 45 and not v.endswith("."):
            return "Check when you apply"
        out = []
        for s in re.split(r"(?<=[.?!])\s+", v):
            if re.search(r"\d+ (to|and) \d+ working days", s):
                s = TIME
            if s != TIME or TIME not in out:
                out.append(s)
        return " ".join(out)
    if isinstance(v, dict): return {k: fix(x) for k, x in v.items()}
    if isinstance(v, (list, tuple)): return type(v)(fix(x) for x in v)
    return v

def apply(posts):
    return [fix(p) for p in posts]

# ---- source-checked corrections ----
_apply = apply
_REGION = ("ecs-test-booking-north-east", "ecs-test-booking-north-west", "ecs-test-booking-northern-ireland", "ecs-test-booking-wales")
_CARD = "Check the expiry date on your card"
def _correct(slug, v):
    if isinstance(v, dict): return {k: _correct(slug, x) for k, x in v.items()}
    if isinstance(v, (list, tuple)): return type(v)(_correct(slug, x) for x in v)
    if not isinstance(v, str): return v
    v = re.sub(r"\bthe the\b", "the", v)
    if slug in _REGION or slug.startswith("ecs-test-booking-"):  # ECS HS&E assessment is 30 minutes, 50 questions
        v = re.sub(r"(?i)(around|about) 45 minutes", "30 minutes", v)
    if slug == "ecs-electrical-labourer-card":
        if v.strip().lower() == "around 5 years": return _CARD
        v = re.sub(r"[^.?!]*\b(around|about) (five|5) years\b[^.?!]*[.?!]", " " + _CARD + ", because validity depends on the card type.", v).strip()
    if slug == "riddor-awareness-course" and "within 15 days" in v and v.endswith("."):
        v += " HSE consulted on changes to RIDDOR in 2026, so check its current guidance."
    return v
def apply(posts):
    return [_correct(p["slug"], p) for p in _apply(posts)]

# ---- hand-written sections for key booking posts ----
_apply2 = apply
_HAND = {
"book-ecs-test-online": {"h2": "Test first, or card first?", "p": [
 "If your card route needs the assessment and you don’t have a current pass, book the test first. You have two years from passing to apply for the card, so there’s no need to have every other document ready on the same day.",
 "Already passed within the last two years? Check the date on your result, then put your time into the qualification evidence and ID instead of booking again.",
 "Not sure which applies to you? Send us your job title, your highest electrical qualification and the date of any earlier pass. Those three details are the quickest place to start."]},
"ecs-card-types": {"h2": "Three quick questions to narrow your choice", "p": [
 "Start with where you are now, not the card you hope to hold later."],
 "ul": ["Are you in a formal apprenticeship? Look at the apprentice card, and have your Training Agreement ready.",
  "Are you training towards a Gold Card outside a standard apprenticeship? Look at the trainee electrician card, which lasts 24 months and can’t be renewed.",
  "Do you support electricians without doing electrical work yourself? Look at the labourer cards."]},
"ecs-card-renewal": {"h2": "Work backwards from your expiry date", "p": [
 "Find the date on your card, then check your assessment. A pass from more than two years ago can’t be used for a new application, so you’ll need to sit it again.",
 "You can renew when the card has less than six months left. Use the start of that window to book the assessment and gather certificates, so a failed attempt or a missing document doesn’t leave you without a card on site.",
 "Some cards, including trainee and experienced worker cards, can’t be renewed. If you hold one, plan your next card instead."]},
}
def apply(posts):
    out = _apply2(posts)
    for p in out:
        if p["slug"] in _HAND:
            p["sections"] = [p["sections"][0], _HAND[p["slug"]]] + p["sections"][1:]
    return out

# ---- remove unconfirmed specialist test duration ----
_apply3 = apply
def _nodur(v):
    if isinstance(v, dict): return {k: _nodur(x) for k, x in v.items()}
    if isinstance(v, (list, tuple)): return type(v)(_nodur(x) for x in v)
    if not isinstance(v, str) or "60 to 90 minutes" not in v: return v
    if len(v) < 70 and v.startswith("Typically") and "Check your" not in v: return "Check your booking confirmation"
    v = re.sub(r"Typically 60 to 90 minutes, depending on the provider\.( Check your confirmation for the exact time\.)?", "Check your booking confirmation for the exact time, as it can differ between providers.", v)
    v = re.sub(r"is typically 60 to 90 minutes of ", "is made up of ", v)
    v = re.sub(r" is typically 60 to 90 minutes\.", " length can differ between providers, so check your booking confirmation.", v)
    return v
def apply(posts):
    return [_nodur(p) for p in _apply3(posts)]
