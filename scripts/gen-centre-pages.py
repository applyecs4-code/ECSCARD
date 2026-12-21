#!/usr/bin/env python3
"""Writes the location booking-help pages: python3 scripts/gen-centre-pages.py (from repo root). Overwrites only the slugs in D."""
import os, json, html
SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site")
URL = "https://applyecscard.co.uk"
NI, WA, SC = "Northern Ireland", "Wales", "Scotland"
R = {"sw": "South West England", "nw": "North West England", "ne": "North East England", "se": "South East England",
     "ee": "East of England", "em": "the East Midlands", "wm": "the West Midlands", "yh": "Yorkshire and the Humber", "lo": "London"}
CC = {NI: "GB-NIR", WA: "GB-WLS", SC: "GB-SCT"}
# slug: (display name, county/area, region, lat, lng, [3 nearby towns])
D = {
"ballymena": ("Ballymena", "County Antrim", NI, 54.86, -6.28, ["Antrim", "Ballymoney", "Larne"]),
"belfast": ("Belfast", "County Antrim", NI, 54.60, -5.93, ["Lisburn", "Newtownabbey", "Bangor"]),
"newry-ni": ("Newry", "County Down", NI, 54.18, -6.34, ["Armagh", "Banbridge", "Warrenpoint"]),
"omagh": ("Omagh", "County Tyrone", NI, 54.60, -7.30, ["Enniskillen", "Strabane", "Dungannon"]),
"bangor": ("Bangor", "Gwynedd", WA, 53.23, -4.13, ["Caernarfon", "Llandudno", "Menai Bridge"]),
"bridgend": ("Bridgend", "Bridgend County Borough", WA, 51.51, -3.58, ["Porthcawl", "Maesteg", "Cardiff"]),
"builth-wells": ("Builth Wells", "Powys", WA, 52.15, -3.40, ["Llandrindod Wells", "Brecon", "Llanwrtyd Wells"]),
"merthyr-tydfil": ("Merthyr Tydfil", "Merthyr Tydfil County Borough", WA, 51.75, -3.38, ["Aberdare", "Pontypridd", "Ebbw Vale"]),
"newport-gwent": ("Newport (Gwent)", "Gwent", WA, 51.59, -3.00, ["Cwmbran", "Caerphilly", "Chepstow"]),
"rhyl": ("Rhyl", "Denbighshire", WA, 53.32, -3.49, ["Prestatyn", "Denbigh", "Llandudno"]),
"swansea": ("Swansea", "West Glamorgan", WA, 51.62, -3.94, ["Neath", "Llanelli", "Port Talbot"]),
"wrexham": ("Wrexham", "Wrexham County Borough", WA, 53.05, -2.99, ["Chester", "Mold", "Oswestry"]),
"barnstaple": ("Barnstaple", "Devon", R["sw"], 51.08, -4.06, ["Bideford", "Ilfracombe", "South Molton"]),
"bournemouth": ("Bournemouth", "Dorset", R["sw"], 50.72, -1.88, ["Poole", "Christchurch", "Ringwood"]),
"bristol": ("Bristol", "Bristol", R["sw"], 51.45, -2.59, ["Bath", "Weston-super-Mare", "Clevedon"]),
"penzance": ("Penzance", "Cornwall", R["sw"], 50.12, -5.54, ["St Ives", "Hayle", "Marazion"]),
"plymouth": ("Plymouth", "Devon", R["sw"], 50.37, -4.14, ["Saltash", "Plympton", "Tavistock"]),
"salisbury": ("Salisbury", "Wiltshire", R["sw"], 51.07, -1.79, ["Amesbury", "Wilton", "Warminster"]),
"swindon": ("Swindon", "Wiltshire", R["sw"], 51.56, -1.78, ["Marlborough", "Cirencester", "Highworth"]),
"taunton": ("Taunton", "Somerset", R["sw"], 51.02, -3.10, ["Bridgwater", "Wellington", "Minehead"]),
"torquay": ("Torquay", "Devon", R["sw"], 50.46, -3.53, ["Paignton", "Brixham", "Newton Abbot"]),
"truro": ("Truro", "Cornwall", R["sw"], 50.26, -5.05, ["Falmouth", "Redruth", "St Austell"]),
"weymouth": ("Weymouth", "Dorset", R["sw"], 50.61, -2.46, ["Dorchester", "Portland", "Bridport"]),
"yeovil": ("Yeovil", "Somerset", R["sw"], 50.94, -2.63, ["Sherborne", "Crewkerne", "Ilminster"]),
"barrow-in-furness": ("Barrow-in-Furness", "Cumbria", R["nw"], 54.11, -3.23, ["Ulverston", "Dalton-in-Furness", "Millom"]),
"blackpool": ("Blackpool", "Lancashire", R["nw"], 53.82, -3.05, ["Fleetwood", "Lytham St Annes", "Poulton-le-Fylde"]),
"bolton": ("Bolton", "Greater Manchester", R["nw"], 53.58, -2.43, ["Bury", "Horwich", "Farnworth"]),
"oldham": ("Oldham", "Greater Manchester", R["nw"], 53.54, -2.12, ["Rochdale", "Ashton-under-Lyne", "Royton"]),
"preston": ("Preston", "Lancashire", R["nw"], 53.76, -2.70, ["Chorley", "Leyland", "Blackburn"]),
"salford": ("Salford", "Greater Manchester", R["nw"], 53.48, -2.29, ["Manchester", "Eccles", "Swinton"]),
"st-helens": ("St Helens", "Merseyside", R["nw"], 53.45, -2.74, ["Warrington", "Wigan", "Widnes"]),
"stockport": ("Stockport", "Greater Manchester", R["nw"], 53.41, -2.16, ["Cheadle", "Bramhall", "Macclesfield"]),
"wigan": ("Wigan", "Greater Manchester", R["nw"], 53.54, -2.63, ["Leigh", "Skelmersdale", "Chorley"]),
"basildon": ("Basildon", "Essex", R["ee"], 51.58, 0.49, ["Billericay", "Wickford", "Southend-on-Sea"]),
"bury-st-edmunds": ("Bury St Edmunds", "Suffolk", R["ee"], 52.25, 0.72, ["Newmarket", "Thetford", "Stowmarket"]),
"lowestoft": ("Lowestoft", "Suffolk", R["ee"], 52.48, 1.75, ["Great Yarmouth", "Beccles", "Southwold"]),
"luton": ("Luton", "Bedfordshire", R["ee"], 51.88, -0.42, ["Dunstable", "Hitchin", "Harpenden"]),
"norwich": ("Norwich", "Norfolk", R["ee"], 52.63, 1.30, ["Wymondham", "Aylsham", "Dereham"]),
"peterborough": ("Peterborough", "Cambridgeshire", R["ee"], 52.57, -0.24, ["Stamford", "Huntingdon", "Whittlesey"]),
"southend-on-sea": ("Southend-on-Sea", "Essex", R["ee"], 51.54, 0.71, ["Rayleigh", "Rochford", "Leigh-on-Sea"]),
"stevenage": ("Stevenage", "Hertfordshire", R["ee"], 51.90, -0.20, ["Hitchin", "Letchworth", "Welwyn Garden City"]),
"berwick-upon-tweed": ("Berwick-upon-Tweed", "Northumberland", R["ne"], 55.77, -2.00, ["Alnwick", "Eyemouth", "Wooler"]),
"middlesbrough": ("Middlesbrough", "Tees Valley", R["ne"], 54.57, -1.23, ["Stockton-on-Tees", "Redcar", "Hartlepool"]),
"morpeth": ("Morpeth", "Northumberland", R["ne"], 55.17, -1.69, ["Ashington", "Alnwick", "Cramlington"]),
"newcastle-upon-tyne": ("Newcastle upon Tyne", "Tyne and Wear", R["ne"], 54.98, -1.62, ["Gateshead", "Tynemouth", "Washington"]),
"sunderland": ("Sunderland", "Tyne and Wear", R["ne"], 54.91, -1.38, ["Durham", "Washington", "Seaham"]),
"boston": ("Boston", "Lincolnshire", R["em"], 52.98, -0.03, ["Spalding", "Skegness", "Sleaford"]),
"mansfield": ("Mansfield", "Nottinghamshire", R["em"], 53.14, -1.20, ["Sutton-in-Ashfield", "Worksop", "Chesterfield"]),
"northampton": ("Northampton", "Northamptonshire", R["em"], 52.24, -0.90, ["Wellingborough", "Daventry", "Kettering"]),
"nottingham": ("Nottingham", "Nottinghamshire", R["em"], 52.95, -1.15, ["Beeston", "Derby", "Newark-on-Trent"]),
"redditch": ("Redditch", "Worcestershire", R["wm"], 52.31, -1.94, ["Bromsgrove", "Alcester", "Studley"]),
"shrewsbury": ("Shrewsbury", "Shropshire", R["wm"], 52.71, -2.75, ["Telford", "Oswestry", "Ludlow"]),
"stoke-on-trent": ("Stoke-on-Trent", "Staffordshire", R["wm"], 53.00, -2.18, ["Newcastle-under-Lyme", "Hanley", "Leek"]),
"stratford-upon-avon": ("Stratford-upon-Avon", "Warwickshire", R["wm"], 52.19, -1.71, ["Warwick", "Alcester", "Shipston-on-Stour"]),
"sutton-coldfield": ("Sutton Coldfield", "West Midlands", R["wm"], 52.57, -1.82, ["Birmingham", "Lichfield", "Tamworth"]),
"wolverhampton": ("Wolverhampton", "West Midlands", R["wm"], 52.59, -2.13, ["Walsall", "Dudley", "Telford"]),
"worcester": ("Worcester", "Worcestershire", R["wm"], 52.19, -2.22, ["Droitwich Spa", "Malvern", "Evesham"]),
"scunthorpe": ("Scunthorpe", "North Lincolnshire", R["yh"], 53.58, -0.65, ["Brigg", "Gainsborough", "Doncaster"]),
"northallerton": ("Northallerton", "North Yorkshire", R["yh"], 54.34, -1.43, ["Thirsk", "Richmond", "Bedale"]),
"scarborough": ("Scarborough", "North Yorkshire", R["yh"], 54.28, -0.40, ["Whitby", "Bridlington", "Filey"]),
"skipton": ("Skipton", "North Yorkshire", R["yh"], 53.96, -2.02, ["Keighley", "Settle", "Ilkley"]),
"york": ("York", "North Yorkshire", R["yh"], 53.96, -1.08, ["Selby", "Harrogate", "Tadcaster"]),
"milton-keynes": ("Milton Keynes", "Buckinghamshire", R["se"], 52.04, -0.76, ["Bletchley", "Newport Pagnell", "Olney"]),
"newport-isle-of-wight": ("Newport (Isle of Wight)", "Isle of Wight", R["se"], 50.70, -1.29, ["Cowes", "Ryde", "Shanklin"]),
"portsmouth": ("Portsmouth", "Hampshire", R["se"], 50.82, -1.09, ["Gosport", "Havant", "Fareham"]),
"reading": ("Reading", "Berkshire", R["se"], 51.45, -0.97, ["Wokingham", "Newbury", "Henley-on-Thames"]),
"slough": ("Slough", "Berkshire", R["se"], 51.51, -0.59, ["Windsor", "Maidenhead", "Eton"]),
"southampton": ("Southampton", "Hampshire", R["se"], 50.91, -1.40, ["Eastleigh", "Winchester", "Totton"]),
"tunbridge-wells": ("Tunbridge Wells", "Kent", R["se"], 51.13, 0.26, ["Sevenoaks", "Tonbridge", "Crowborough"]),
"worthing": ("Worthing", "West Sussex", R["se"], 50.81, -0.37, ["Littlehampton", "Shoreham-by-Sea", "Brighton"]),
"oban": ("Oban", "Argyll and Bute", SC, 56.41, -5.47, ["Connel", "Dunbeg", "Lochgilphead"]),
"pitlochry": ("Pitlochry", "Perth and Kinross", SC, 56.70, -3.73, ["Aberfeldy", "Blair Atholl", "Dunkeld"]),
"portree": ("Portree", "Isle of Skye", SC, 57.41, -6.19, ["Dunvegan", "Broadford", "Uig"]),
"stirling": ("Stirling", "Stirling", SC, 56.12, -3.94, ["Dunblane", "Falkirk", "Bridge of Allan"]),
"stornoway": ("Stornoway", "Isle of Lewis", SC, 58.21, -6.39, ["Tarbert", "Callanish", "Ness"]),
"stranraer": ("Stranraer", "Dumfries and Galloway", SC, 54.90, -5.03, ["Cairnryan", "Newton Stewart", "Portpatrick"]),
"tarbert": ("Tarbert", "Highlands and Islands", SC, 57.90, -6.80, ["Stornoway", "Portree", "Ullapool"]),
"ullapool": ("Ullapool", "Highland", SC, 57.90, -5.16, ["Achiltibuie", "Lochinver", "Gairloch"]),
"wick-caithness": ("Wick", "Caithness", SC, 58.44, -3.09, ["Thurso", "Lybster", "John o' Groats"]),
"london-kingston": ("Kingston London", "Greater London", R["lo"], 51.41, -0.30, ["Surbiton", "Richmond", "New Malden"]),
"london-mile-end": ("Mile End London", "Greater London", R["lo"], 51.53, -0.03, ["Stratford", "Bow", "Whitechapel"]),
"london-sidcup": ("Sidcup London", "Greater London", R["lo"], 51.43, 0.10, ["Bexleyheath", "Eltham", "Orpington"]),
"london-southwark": ("Southwark London", "Greater London", R["lo"], 51.50, -0.09, ["Bermondsey", "Peckham", "Elephant and Castle"]),
"london-uxbridge": ("Uxbridge London", "Greater London", R["lo"], 51.55, -0.48, ["Hayes", "Ruislip", "Hillingdon"]),
}

def pick(lo, hi, options):
    for o in options:
        if lo <= len(o) <= hi: return o
    raise SystemExit("length: " + repr([(len(o), o) for o in options]))

def link(town):
    s = next((k for k, v in D.items() if v[0] == town), town.lower().replace(" ", "-"))
    return f'<a href="/ecs-test-centre-{s}">{town}</a>' if os.path.exists(f"{SITE}/ecs-test-centre-{s}.html") else town

def build(slug, c):
    city, county, region, _, _, nb = c
    if slug == "tarbert": county = "Isle of Harris"
    place = city if county == city else f"{city}, {county}"
    kw = f"ECS test centre {city}"
    titles = [a + b + c for a in (kw, "Book at an " + kw) for b in (": Booking Guide", ": Book Your Test", ": Test Booking Help", ": How to Book", " | HS&E Test", " Guide", " Booking", "") for c in ("", " 2026", " | ApplyECS", " for Electricians", " Made Easy", " | UK", " (UK Guide)", " - Easy Steps")]
    title = pick(55, 60, titles)
    start = f"Looking for an {kw}? "
    mids = ["See how to book the ECS HS&E test", "Learn how to book your ECS test", "How to book the ECS test", "Booking help"]
    ends = [", what ID to bring, the pass mark and nearby options.", ", the pass mark, ID rules and nearby options.", ", what to bring and the pass mark.", ", ID rules and the pass mark.", " and the pass mark.", " and what to bring on the day.", ", plus ID and pass mark tips.", " and nearby options.", "."]
    extra = ["", " Start here.", " Read on.", " Free guide.", " Updated 2026.", " Plain English."]
    more = ["", " Online too.", " Book with help.", " For UK electricians.", " Easy steps inside.", " Clear, simple answers.", " Includes quick FAQs for you.", " Simple steps for electricians."]
    desc = pick(150, 155, [start + m + e + y + x for m in mids for e in ends for y in more for x in extra])
    n = ", ".join(link(t) for t in nb[:2]) + " or " + link(nb[2])
    scot = region == SC
    local = ('<p>In Scotland, the Scottish Joint Industry Board (SJIB) also arranges paper-based assessments. You can check this route on the SJIB assessment page before you decide.</p>' if scot else
             f'<p>Venues in and around {region} can change, so ask us for the current list before you plan your journey.</p>')
    faqs = [
      (f"Is there an ECS test centre in {city}?", f"Venue availability changes, so we do not promise a centre in {city} itself. Ask us to check the closest available venue for you."),
      ("Can I take the ECS test online?", "Yes. A remotely invigilated assessment can be taken at home or work. You need a private room, photo ID, a webcam and a stable internet connection."),
      ("How many questions are in the ECS HS&E test?", "There are 50 multiple-choice questions, and you have 30 minutes to answer them."),
      ("What is the pass mark?", "You need at least 43 correct answers out of 50, which is 86 per cent."),
      ("What should I bring to the test?", "Bring photo ID such as a passport or in-date photocard driving licence, your National Insurance number and a personal email address."),
      ("What happens if I fail?", "You can book another attempt. Spend some time on the topics that caught you out before you try again."),
      ("How should I revise?", "Read the official ECS revision guide, then practise questions on every topic. Little and often works better than one long night."),
      ("Is ApplyECS the official ECS scheme?", "No. ApplyECS is an independent booking support service. ECS cards are issued by the Electrotechnical Certification Scheme."),
    ]
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faqs)
    canon = f"{URL}/ecs-test-centre-{slug}"
    ld = {"@context": "https://schema.org", "@graph": [
      {"@type": "WebPage", "@id": canon, "url": canon, "name": title, "description": desc, "inLanguage": "en-GB", "about": "ECS Health, Safety and Environmental Assessment", "dateModified": "2026-12-21"},
      {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": a, "item": b} for i, (a, b) in enumerate([("Home", URL + "/"), ("ECS test centres", URL + "/ecs-test-centre"), (city, canon)])]},
      {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}]}
    keys = f"{kw}, ECS test {city}, ECS health and safety test {city}, ECS HS&E assessment, ECS card {county}, book ECS test, ECS revision, ECS online test"
    tags = "".join(f'<meta property="article:tag" content="{t}">' for t in (kw, "ECS test", "ECS card", county))
    e = html.escape
    return f"""<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="keywords" content="{e(keys)}">{tags}
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">
<link rel="canonical" href="{canon}"><link rel="icon" href="/favicon.ico">
<meta property="og:type" content="article"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{URL}/img/blog-og.png">
<script type="application/ld+json">{json.dumps(ld)}</script>
<style>.lp{{max-width:820px;margin:0 auto;padding:24px 16px 48px;font-family:Arial,sans-serif;line-height:1.7;color:#1f2937}}.lp h1,.lp h2{{color:#0a2f5c;line-height:1.3}}.lp table{{width:100%;border-collapse:collapse}}.lp th,.lp td{{border:1px solid #d1d5db;padding:8px;text-align:left}}.lp details{{border-bottom:1px solid #e5e7eb;padding:10px 0}}.lp summary{{font-weight:700;cursor:pointer}}</style></head>
<body><div id="header-container"></div>
<main class="lp">
<p><a href="/">Home</a> / <a href="/ecs-test-centre">ECS test centres</a> / {city}</p>
<h1>ECS Test Centre {city}: How to Book Your Assessment</h1>
<p><strong>Quick answer:</strong> if you need an {kw}, you have two routes. You can sit the ECS Health, Safety and Environmental (HS&amp;E) assessment at an approved venue, or take it online with a remote invigilator. It has 50 questions, lasts 30 minutes and needs 43 correct answers to pass.</p>
<p>This guide is for electricians, apprentices and other electrotechnical workers in {place}. ApplyECS is an independent booking support service. We are not a test venue and we are not the ECS scheme.</p>
<h2>Finding an ECS test near {city}</h2>
<p>Start by asking us which venues are available. If nothing suits you in {city}, compare travel to {n}. Check the route and the appointment time together, because an early slot is no use if you cannot get there.</p>
{local}
<p>Would you rather stay at home? Check the remote assessment requirements and test your webcam and connection first.</p>
<h2>ECS test at a glance</h2>
<table><tr><th>Detail</th><th>What to expect</th></tr><tr><td>Format</td><td>50 multiple-choice questions</td></tr><tr><td>Time limit</td><td>30 minutes</td></tr><tr><td>Pass mark</td><td>43 out of 50 (86%)</td></tr><tr><td>Where</td><td>Approved venue or online with remote invigilation</td></tr><tr><td>ID</td><td>Photo ID, such as a passport or photocard driving licence</td></tr></table>
<h2>How to book, step by step</h2>
<ol><li>Check <a href="/which-ecs-test-do-i-need">which ECS test you need</a> for your job role.</li><li>Decide between a venue near {city} and the online option.</li><li><a href="/book">Send us your booking request</a> with your preferred dates.</li><li>Wait for your confirmation before arranging travel.</li><li>After you pass, <a href="/ecscardbooking">apply for your ECS card</a>.</li></ol>
<h2>Getting ready for the day</h2>
<p>Questions cover everyday site safety, including fire, manual handling, working at height, electrical hazards and the environment. Read each question slowly. Thirty minutes is enough for most people who have revised, so there is no need to rush.</p>
<p>The night before, put your ID and confirmation together. Check the address and start time again. If you are testing online, clear your desk and pick a quiet room where nobody will walk in.</p>
<p>Not sure which card fits your work? Compare the <a href="/ecs-cards">ECS card types</a>, or <a href="/contact">ask our team</a>.</p>
<h2>{kw}: frequently asked questions</h2>
{faq}
</main>
<div id="footer-container"></div>
<script src="/header.js"></script>
</body></html>
"""

for slug, c in D.items():
    open(f"{SITE}/ecs-test-centre-{slug}.html", "w", encoding="utf8").write(build(slug, c))
print("written", len(D))
