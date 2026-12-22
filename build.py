#!/usr/bin/env python3
"""Builds every page of the Ansari & Associates site.  Run: python3 build.py
Bump V to bust caches for CSS / logo / JS links on every page."""
import urllib.parse as up, os
V = "1.1.1"
WA = "919867056824"
PHONES = [("+919867056824", "98670 56824"), ("+919967306824", "99673 06824")]
ADDR = "Office No. 6, 1st Floor, Guru Krupa Apartment, Santoshi Nagar, Opp. Mittal Ground, Mumbra, Dist. Thane – 400612."
MAIL = "ansariassociates72@gmail.com"

def wa(t="Hello Ansari & Associates, I would like to know more about your services."):
    return f"https://wa.me/{WA}?text=" + up.quote(t)

P = {
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 "pin": '<path d="M12 21s7-6.2 7-11.5a7 7 0 0 0-14 0C5 14.800 12 21 12 21z"/><circle cx="12" cy="9.500" r="2.500"/>',
 "phone": '<path d="M5 4h4l2 5-2.500 1.500a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
 "shield": '<path d="M12 3l8 3v6c0 5-3.500 8-8 9-4.500-1-8-4-8-9V6z"/><path d="m8.500 12 2.500 2.500 4.500-5"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "headset": '<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="14" width="4" height="6" rx="1.500"/><rect x="17" y="14" width="4" height="6" rx="1.500"/><path d="M19 20c0 1-2 2-5 2"/>',
 "calc": '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 12h.01M12 12h.01M16 12h.01M8 16h.01M12 16h.01M16 16h.01"/>',
 "file": '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/>',
 "brief": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v2M3 13h18"/>',
 "users": '<circle cx="9" cy="8" r="3.500"/><path d="M2.500 20a6.500 6.500 0 0 1 13 0"/><circle cx="17" cy="9" r="2.500"/><path d="M17 14a5 5 0 0 1 4.500 5"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "check": '<path d="m5 12.500 4.500 4.500L19 7"/>',
 "star": '<path d="m12 3 2.800 5.800 6.200.9-4.500 4.400 1 6.200L12 17.300l-5.500 3 1-6.200L3 9.700l6.200-.9z"/>',
 "chev": '<path d="m6 9 6 6 6-6"/>',
 "trend": '<path d="M3 17l6-6 4 4 8-8M15 7h6v6"/>',
 "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
 "store": '<path d="M4 9l1.500-5h13L20 9M4 9v11h16V9M4 9a3 3 0 0 0 5.300 2 3 3 0 0 0 5.400 0A3 3 0 0 0 20 9"/>',
 "bell": '<path d="M6 17V11a6 6 0 0 1 12 0v6l2 2H4zM10 21h4"/>',
 "img": '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="1.500"/><path d="m21 16-5-5-9 9"/>',
 "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
 "x": '<path d="M6 6l12 12M18 6 6 18"/>',
 "send": '<path d="M21 3 10 14M21 3l-7 18-4-7-7-4z"/>',
 "book": '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2zM4 19V5M9 8h6"/>',
 "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4"/>',
}
def ic(n, c=""):
    return f'<svg class="ic {c}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[n]}</svg>'

# Official WhatsApp glyph (Simple Icons, CC0)
WAI = ('<svg class="wa" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg>')

def r(i=0, k=""):
    return f' data-r="{k}" style="--d:{i*0.08:.2f}s"'

# Illustrative Pexels photography. Team headshots stay as placeholders until real portraits are supplied.
PHOTO_IDS = {
    "hero": 7433874,
    "about": 7433848,
    "office": 8296970,
    "income tax": 8296970,
    "gst": 7821546,
    "business compliance": 6285072,
    "advisory": 7821671,
    "registration": 8296970,
    "licences": 6285072,
    "tax, accounts": 8296970,
    "hr, payroll": 7433848,
    "gem": 6285072,
    "dispute": 7821671,
    "technology": 7821546,
}
def photo_url(label):
    key = label.lower()
    photo_id = PHOTO_IDS["hero"]
    for term, candidate in PHOTO_IDS.items():
        if term != "hero" and term in key:
            photo_id = candidate
            break
    return f"https://images.pexels.com/photos/{photo_id}/pexels-photo-{photo_id}.jpeg?auto=compress&cs=tinysrgb&w=1600"

def ph(label, ar="4/3", i=0):
    if label in ("Nizam Ansari", "Team member"):
        return f'<div class="ph" role="img" aria-label="{label} portrait pending" style="--ar:{ar}"{r(i,"z")}>{ic("img")}<span>{label}</span></div>'
    return f'<div class="ph photo" style="--ar:{ar}"{r(i,"z")}><img src="{photo_url(label)}" alt="{label} — illustrative stock photograph" loading="lazy" decoding="async"></div>'

def btn(t, href, cls="", icon="arrow", ext=False):
    x = ' target="_blank" rel="noopener"' if ext else ""
    ii = WAI if icon == "wa" else (ic(icon) if icon else "")
    return f'<a class="btn {cls}" href="{href}"{x}><span>{t}</span>{ii}</a>'

NAV = [("index.html", "Home"), ("about.html", "About Us"), ("services.html", "Services"),
       ("information.html", "Information"), ("contact.html", "Contact Us")]

def head(title, desc):
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title><meta name="description" content="{desc}">
<meta name="theme-color" content="#1d2266">
<link rel="icon" type="image/svg+xml" href="assets/logo.svg?v={V}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css?v={V}">
<noscript><style>[data-r]{{opacity:1!important;transform:none!important}}</style></noscript>
</head><body>
<a class="skip" href="#main">Skip to content</a>'''

def header(active):
    links = "".join(f'<a href="{h}"{" class=on aria-current=page" if h == active else ""}>{t}</a>' for h, t in NAV)
    return f'''<div class="top"><div class="wrap">
<a href="mailto:{MAIL}">{ic("mail")}<span>{MAIL}</span></a>
<span class="ta">{ic("pin")}<span>{ADDR}</span></span>
{"".join(f'<a class="tp" href="tel:{t}">{ic("phone")}<span>{n}</span></a>' for t, n in PHONES)}</div></div>
<header class="hdr"><div class="wrap">
<a class="logo" href="index.html" aria-label="Ansari &amp; Associates home"><img src="assets/logo.svg?v={V}" alt="Ansari &amp; Associates – Income Tax &amp; GST Consultants" width="250" height="46"></a>
<nav class="nav" id="nav" aria-label="Main">{links}
<a class="btn nm" href="{wa()}" target="_blank" rel="noopener"><span>Chat on WhatsApp</span>{WAI}</a></nav>
<a class="btn hb" href="contact.html"><span>Get a Consultation</span>{ic("arrow")}</a>
<button class="nt" aria-label="Menu" aria-expanded="false" aria-controls="nav"><span class="o">{ic("menu")}</span><span class="c">{ic("x")}</span></button>
</div></header><div class="ov"></div>
<main id="main">'''

def cta(t="Need help with registration or compliance?", s="Send us a message on WhatsApp and we will tell you which documents to share. No jargon, no pressure."):
    return f'''<section class="cta"><div class="wrap"><div class="cbox"{r(0,"z")}>
<div><h2>{t}</h2><p>{s}</p></div>
<div class="cb">{btn("Chat on WhatsApp", wa(), "wa", "wa", True)}{"".join(btn(f"Call {n}", f"tel:{t}", "ow", "phone") for t, n in PHONES)}</div></div></div></section>'''

def footer():
    ql = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)
    sv = "".join(f'<li><a href="services.html#{a}">{t}</a></li>' for a, _, t, _, _ in SV)
    return f'''</main>
<footer class="ft"><div class="wrap"><div class="fg">
<div><img class="fl" src="assets/logo.svg?v={V}" alt="Ansari &amp; Associates" width="230" height="42">
<p>Business registration, licences, GST, tax, compliance, HR and technology support from Mumbra, Thane.</p></div>
<div><h3>Quick links</h3><ul>{ql}</ul></div>
<div><h3>Services</h3><ul>{sv}</ul></div>
<div><h3>Contact</h3><ul class="fc">
<li>{ic("pin")}<span>{ADDR}</span></li>
{"".join(f'<li>{ic("phone")}<a href="tel:{t}">{n}</a></li>' for t, n in PHONES)}
<li>{ic("mail")}<a href="mailto:{MAIL}">{MAIL}</a></li>
<li>{WAI}<a href="{wa()}" target="_blank" rel="noopener">WhatsApp us</a></li></ul></div>
</div><div class="fb"><span>© <span id="yr">2026</span> Ansari &amp; Associates. All rights reserved.</span>
<span>A private consultancy, not affiliated with any government body. We do not provide legal advice or representation. Content is general guidance.</span></div></div></footer>
<a class="wf" href="{wa()}" target="_blank" rel="noopener" aria-label="Chat with us on WhatsApp">{WAI}<span class="wt">Chat with us</span></a>
<script src="js/main.js?v={V}" defer></script></body></html>'''

def sec(title, sub="", body="", cls="", eyebrow=""):
    e = f'<div class="eb"{r()}><i></i><span>{eyebrow}</span><i></i></div>' if eyebrow else ""
    s = f'<p class="sub"{r(2)}>{sub}</p>' if sub else ""
    return f'<section class="sec {cls}"><div class="wrap"><div class="sh">{e}<h2{r(1)}>{title}</h2>{s}</div>{body}</div></section>'

def phero(t, sub, crumb):
    return f'''<section class="phero"><div class="hbg"></div><div class="wrap">
<nav class="crumb" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><b>{crumb}</b></nav>
<h1{r(0)}>{t}</h1><p{r(1)}>{sub}</p></div></section>'''

SV = [
 ("business", "brief", "Business Registration", "Help with forming your business and the related formalities.",
  ["Private Limited Company registration", "Limited Liability Partnership (LLP) registration", "One Person Company (OPC) registration", "Public Limited and Section 8 Company registration"]),
 ("licences", "shield", "Licences &amp; Registrations", "Licences, certifications and brand protection.",
  ["FSSAI food licence registration and renewal", "Importer Exporter Code (IEC) registration and modification", "Trademark registration, objections and copyright", "BIS and ISO certification support"]),
 ("gst", "file", "GST Services", "Registration and ongoing GST compliance.",
  ["GST registration", "GST return filing", "GST registration modification", "GST registration cancellation"]),
 ("income-tax", "calc", "Tax, Accounts &amp; Statutory", "Income tax, bookkeeping and employee-related compliance.",
  ["Income Tax Return (ITR) filing", "Tax planning and consultancy", "Online bookkeeping and accounting", "PF/EPF and ESIC registration and returns"]),
 ("hr", "users", "HR, Payroll &amp; HRMS", "Workforce records and routine HR workflows.",
  ["Employee records, documents and digital onboarding", "Attendance and shifts, including web and mobile marking", "Leave applications, approvals, balances and holidays", "Payroll and workforce administration"]),
 ("advisory", "target", "Corporate Compliance &amp; Advisory", "Support for startups, MSMEs and established businesses.",
  ["Corporate compliance and filings", "Corporate risk and governance support", "Virtual CXO services", "Strategic advisory"]),
 ("gem", "store", "GeM &amp; Tender Support", "For businesses that want to sell to government buyers.",
  ["GeM registration", "GeM bid drafting and tender responses", "Eligibility and document review", "Technical response formatting and submission guidance"]),
 ("disputes", "headset", "Dispute &amp; Consumer Support", "Digital ways to take up disputes and complaints.",
  ["Online Dispute Resolution (ODR) support", "Consumer complaint support for purchases and services", "Help organising documents for your case", "Referral to a qualified lawyer where legal help is needed"]),
 ("technology", "trend", "Technology &amp; Digital", "IT, marketing and marketplace services.",
  ["Digital marketing and creative solutions", "Software, website and CRM support", "AI automation, cloud and cybersecurity", "Marketplace registration, listing and management"]),
]

FAQ = [
 ("Which business structure can you help me register?", "Private Limited, LLP, One Person Company, Public Limited and Section 8 companies. The right choice and the documents needed depend on your circumstances."),
 ("What documents are needed for company registration?", "Commonly director photographs, PAN, Aadhaar or other identity proof, address proof, a recent electricity bill and, where applicable, a no-objection certificate."),
 ("How long is a trademark registration valid?", "It is generally valid for 10 years and can be renewed. Classes 1 to 34 cover goods and classes 35 to 45 cover services."),
 ("Which ISO standard should I choose?", "It depends on your activity and goals. Common examples are ISO 9001, ISO 27001 and ISO 14001. Businesses of different sizes can apply."),
 ("Can HRMS work for remote or field teams?", "Yes. Employees can mark attendance on mobile or web, and leave, payroll and employee records can be managed alongside it."),
 ("Is GST registration compulsory for my business?", "It depends on your turnover, business activity and the tax rules in force. Share your details and we will check."),
]

def acc(items):
    o = "".join(f'<div class="ai"{r(i)}><button class="aq" aria-expanded="false"><span>{q}</span>{ic("chev")}</button><div class="ab"><div><p>{a}</p></div></div></div>' for i, (q, a) in enumerate(items))
    return f'<div class="acc">{o}</div>'

# ---------------- HOME ----------------
def home():
    trust = [("users", "Experienced<br>Professionals"), ("shield", "Accurate &amp;<br>Compliant Filing"), ("clock", "Timely Service<br>&amp; Reminders"), ("headset", "Personalised<br>Support")]
    t = "".join(f'<div class="ti"{r(i)}>{ic(a)}<span>{b}</span></div>' for i, (a, b) in enumerate(trust))
    cards = "".join(f'<a class="card" href="services.html#{a}"{r(i)}><span class="ib">{ic(b)}</span><h3>{c}</h3><p>{d}</p><span class="more">Learn more {ic("arrow")}</span></a>' for i, (a, b, c, d, _) in enumerate(SV))
    why = [("shield", "Accuracy first", "Every figure is cross-checked before anything is filed."), ("clock", "On-time filing", "We track due dates so you never pay avoidable late fees."),
           ("headset", "Direct access", "You talk to the person doing your work, not a call centre."), ("lock", "Confidential", "Your documents and financial details stay private."),
           ("trend", "Tax-smart advice", "We look for legitimate ways to reduce your tax outgo."), ("bell", "Proactive reminders", "A nudge on WhatsApp before every deadline.")]
    w = "".join(f'<div class="card flat"{r(i)}><span class="ib">{ic(a)}</span><h3>{b}</h3><p>{c}</p></div>' for i, (a, b, c) in enumerate(why))
    steps = [("Tell us what you need", "We identify the service that applies."), ("Share your documents", "Send your details and supporting documents."),
             ("Review and filing", "We check requirements, prepare and file or coordinate."), ("Updates and outcome", "We handle queries and share the certificate or result.")]
    st = "".join(f'<li{r(i)}><b>{i+1}</b><h3>{a}</h3><p>{b}</p></li>' for i, (a, b) in enumerate(steps))
    who = [("users", "Salaried individuals"), ("store", "Small businesses"), ("brief", "Professionals"), ("target", "Startups &amp; MSMEs"), ("book", "Established companies"), ("shield", "Institutions")]
    wh = "".join(f'<div class="chip"{r(i)}>{ic(a)}<span>{b}</span></div>' for i, (a, b) in enumerate(who))
    tm = "".join(f'<figure class="card flat tm"{r(i)}><div class="stars">{ic("star")*5}</div><blockquote>Replace this with a genuine client testimonial about the service, the speed or the support received.</blockquote><figcaption><b>Client name</b><span>Business type, City</span></figcaption></figure>' for i in range(3))
    return head("Ansari &amp; Associates | Registration, Tax &amp; Compliance in Mumbra, Thane", "Business registration, licences, GST, tax, compliance, HR and technology support in Mumbra, Thane.") + header("index.html") + f'''
<section class="hero"><div class="hbg"></div><div class="wrap hw"><div class="hc">
<p class="kick"{r(0)}>Registration <i></i> Tax <i></i> Compliance</p>
<h1{r(1)}>Business Registration, Tax &amp; Compliance Services</h1>
<p class="lead"{r(2)}>One place for registrations, licences, GST, tax, HR and corporate support.</p>
<div class="bt"{r(3)}>{btn("Our Services", "services.html", "", "")}{btn("Contact Us", "contact.html", "o", "")}</div></div>
<aside class="glass"{r(4,"l")}><div class="gi">{WAI}</div><div><b>Free first consultation</b><span>Ask your business or tax question on WhatsApp</span></div>
<a class="gl" href="{wa()}" target="_blank" rel="noopener" aria-label="Start WhatsApp chat">{ic("arrow")}</a></aside></div></section>
<section class="trust"><div class="wrap tg">{t}</div></section>
{sec("Our services", "From starting a business to running it day to day.", f'<div class="grid g3">{cards}</div>', "", "Our Services")}
<section class="sec alt"><div class="wrap split"><div>{ph("About us image", "5/4")}</div><div>
<div class="eb l"{r()}><i></i><span>About Ansari &amp; Associates</span></div>
<h2{r(1)}>One point of contact for your business</h2>
<p class="body"{r(2)}>We support startups, small businesses, established companies and institutions, with a focus on clarity, consistency and accountability.</p>
<ul class="tick">{"".join(f'<li{r(3+i)}>{ic("check")}<span>{x}</span></li>' for i, x in enumerate(["Defined workflows and timelines", "Progress updates through the process", "A single point of contact for support"]))}</ul>
<div{r(6)}>{btn("More about us", "about.html")}</div></div></div></section>
<section class="stats"><div class="wrap sg">{"".join(f'<div{r(i)}><b data-n="{n}" data-s="{s}">0</b><span>{l}</span></div>' for i, (n, s, l) in enumerate([(10, "+", "Years of experience"), (1000, "+", "Returns filed"), (500, "+", "GST clients"), (98, "%", "On-time filings")]))}</div></section>
{sec("Why clients choose us", "Small details that make filing feel easy.", f'<div class="grid g3">{w}</div>', "", "Why Us")}
{sec("How it works", "Four steps from first enquiry to outcome. Steps and timelines vary by service.", f'<ol class="steps">{st}</ol>', "alt", "Our Process")}
{sec("Who we help", "Whatever your work or income source, we have you covered.", f'<div class="chips">{wh}</div>', "", "Clients")}
{sec("What clients say", "", f'<div class="grid g3">{tm}</div>', "alt", "Testimonials")}
{sec("Frequently asked questions", "Quick answers to what people ask us most.", acc(FAQ), "narrow", "FAQ")}
{cta()}''' + footer()

# ---------------- ABOUT ----------------
def about():
    vals = [("shield", "Integrity", "We give honest advice, even when it is not the easiest answer."), ("target", "Accuracy", "Numbers are checked twice before anything is submitted."),
            ("clock", "Punctuality", "Deadlines are planned for, not chased at the last minute."), ("headset", "Care", "Every client gets patient, personal attention.")]
    v = "".join(f'<div class="card flat"{r(i)}><span class="ib">{ic(a)}</span><h3>{b}</h3><p>{c}</p></div>' for i, (a, b, c) in enumerate(vals))
    team = "".join(f'<div class="card flat team"{r(i)}>{ph(n, "1/1")}<h3>{n}</h3><p>{d}</p></div>' for i, (n, d) in enumerate([("Nizam Ansari", "Income Tax &amp; GST Consultant"), ("Team member", "Role / designation"), ("Team member", "Role / designation")]))
    return head("About Us | Ansari &amp; Associates", "Learn about Ansari & Associates, business compliance and tax support in Mumbra, Thane.") + header("about.html") + phero("About Ansari &amp; Associates", "Business compliance and corporate support from a team you can reach.", "About Us") + f'''
<section class="sec"><div class="wrap split"><div>
<h2{r()}>Support beyond one-time registration</h2>
<p class="body"{r(1)}>Ansari &amp; Associates is based in Mumbra, Thane. We bring business registration, licences, GST and tax, regulatory compliance, HR and payroll, technology and corporate support together.</p>
<p class="body"{r(2)}>Our focus is ongoing compliance, operational clarity, workforce systems and corporate risk and governance support, with defined workflows and clear accountability.</p></div>
<div>{ph("Office or team photo", "4/3")}</div></div></section>
<section class="stats"><div class="wrap sg">{"".join(f'<div{r(i)}><b data-n="{n}" data-s="{s}">0</b><span>{l}</span></div>' for i, (n, s, l) in enumerate([(10, "+", "Years of experience"), (1000, "+", "Returns filed"), (500, "+", "GST clients"), (98, "%", "On-time filings")]))}</div></section>
{sec("What we stand for", "", f'<div class="grid g4">{v}</div>', "", "Our Values")}
{sec("Meet the team", "The people behind your filings.", f'<div class="grid g3">{team}</div>', "alt", "Team")}
{cta()}''' + footer()

# ---------------- SERVICES ----------------
def services():
    rows = ""
    for i, (a, b, c, d, bl) in enumerate(SV):
        li = "".join(f'<li>{ic("check")}<span>{x}</span></li>' for x in bl)
        msg = wa(f"Hello, I would like help with {c.replace('&amp;', '&')}.")
        rows += f'''<section class="sec{" alt" if i % 2 == 0 else ""}" id="{a}"><div class="wrap split{" rev" if i % 2 else ""}"><div>{ph(c.replace("&amp;", "&") + " image", "4/3")}</div><div>
<span class="ib big"{r()}>{ic(b)}</span><h2{r(1)}>{c}</h2><p class="body"{r(2)}>{d}</p><ul class="tick"{r(3)}>{li}</ul>
<div class="bt"{r(4)}>{btn("Ask on WhatsApp", msg, "wa", "wa", True)}{btn("Contact us", "contact.html", "o", "")}</div></div></div></section>'''
    return head("Services | Ansari &amp; Associates", "Company registration, licences, GST, tax, HR, compliance, GeM and technology services in Mumbra, Thane.") + header("services.html") + phero("Our services", "Registration, licences, tax, compliance, HR and technology support.", "Services") + rows + sec("Not sure what you need?", "Tell us about your situation and we will point you in the right direction.", f'<div class="center"{r()}>{btn("Describe your case on WhatsApp", wa(), "wa", "wa", True)}</div>', "", "") + footer()

# ---------------- INFORMATION ----------------
def information():
    docs = {
     "Individuals": ["PAN and Aadhaar", "Form 16 or salary slips", "Bank statements and interest certificates", "Investment and insurance proofs", "Rent receipts or home loan statements"],
     "GST registration": ["PAN of proprietor or entity", "Aadhaar and photograph", "Business address proof", "Bank account details", "Partnership deed or incorporation papers, if applicable"],
     "Company registration": ["Director photographs", "PAN and Aadhaar or identity proof", "Address proof", "Recent electricity bill", "No-objection certificate, where applicable"],
     "PF registration": ["Authorised signatory identity details", "PAN", "Bank proof or cancelled cheque", "Registered office electricity bill", "Business licence documents, where applicable"],
     "Business filing": ["Sales and purchase invoices", "Bank statements", "Previous returns and GST login details", "Expense bills and vouchers", "Loan and asset details"]}
    tabs = "".join(f'<button class="tb{" on" if i == 0 else ""}" data-t="t{i}">{k}</button>' for i, k in enumerate(docs))
    pan = "".join(f'<ul class="tick tpn{" on" if i == 0 else ""}" id="t{i}">' + "".join(f'<li>{ic("check")}<span>{x}</span></li>' for x in v) + '</ul>' for i, v in enumerate(docs.values()))
    dl = [("GSTR-1", "Outward supplies", "11th of next month (monthly filers)"), ("GSTR-3B", "Summary return and tax payment", "20th of next month (monthly filers)"),
          ("Advance tax", "Instalments for eligible taxpayers", "15 Jun, 15 Sep, 15 Dec, 15 Mar"), ("ITR (non-audit)", "Individuals without audit", "31 July after the financial year")]
    rowsd = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in dl)
    tips = [("book", "Keep records organised", "Save invoices, bank statements and proofs by month to make filing quicker."), ("bell", "Track due dates", "Late filing can lead to fees and interest, so note dates early."),
            ("shield", "Verify before you file", "Check AIS/26AS and GST data matches your own records.")]
    tp = "".join(f'<div class="card flat"{r(i)}><span class="ib">{ic(a)}</span><h3>{b}</h3><p>{c}</p></div>' for i, (a, b, c) in enumerate(tips))
    return head("Information | Ansari &amp; Associates", "Document checklists, key due dates and tax tips from Ansari & Associates.") + header("information.html") + phero("Helpful business &amp; tax information", "Checklists, key dates and practical tips in plain language.", "Information") + f'''
{sec("Documents checklist", "Choose what you need to file and see what to keep ready.", f'<div class="tabs"{r()}><div class="tl" role="tablist">{tabs}</div>{pan}</div>', "narrow", "Be Prepared")}
{sec("Key due dates", "Common deadlines. Dates can change through government notifications, so confirm with us before you file.", f'<div class="tw"{r()}><table><thead><tr><th>Filing</th><th>What it covers</th><th>Usual due date</th></tr></thead><tbody>{rowsd}</tbody></table></div>', "alt", "Deadlines")}
{sec("Smart habits", "", f'<div class="grid g3">{tp}</div>', "", "Tips")}
{sec("Common questions", "", acc(FAQ), "narrow alt", "FAQ")}
{cta("Have a question that is not covered here?", "Ask us directly on WhatsApp and we will reply with clear next steps.")}''' + footer()

# ---------------- CONTACT ----------------
def contact():
    cards = [*[("phone", "Call us", n, f"tel:{t}") for t, n in PHONES], ("mail", "Email", MAIL, f"mailto:{MAIL}"), ("pin", "Visit our office", ADDR, "https://www.google.com/maps?q=Guru+Krupa+Apartment+Mumbra+Thane+400612")]
    cc = "".join(f'<a class="card flat ci" href="{h}"{r(i)}><span class="ib">{ic(a)}</span><div><h3>{b}</h3><p>{c}</p></div></a>' for i, (a, b, c, h) in enumerate(cards))
    cc = f'<a class="card flat ci" href="{wa()}" target="_blank" rel="noopener"{r(0)}><span class="ib wi">{WAI}</span><div><h3>WhatsApp</h3><p>Chat with us for a quick reply</p></div></a>' + cc
    opts = "".join(f"<option>{c.replace('&amp;', '&')}</option>" for _, _, c, _, _ in SV) + "<option>Other</option>"
    return head("Contact Us | Ansari &amp; Associates", "Contact Ansari & Associates in Mumbra, Thane by WhatsApp, phone, email or visit our office.") + header("contact.html") + phero("Contact Us", "Message us on WhatsApp, call, or visit our Mumbra office.", "Contact Us") + f'''
<section class="sec"><div class="wrap split top"><div class="ccol">{cc}</div>
<form class="form card flat" id="wf" novalidate{r(1,"l")}><h2>Send us a message</h2><p class="fs">Your details open in WhatsApp so you can send them to us in one tap.</p>
<label>Your name<input name="name" autocomplete="name" required placeholder="Full name"></label>
<label>Mobile number<input name="phone" type="tel" inputmode="tel" autocomplete="tel" required placeholder="10-digit mobile number"></label>
<label>Service needed<select name="service">{opts}</select></label>
<label>Message<textarea name="msg" rows="4" placeholder="Tell us briefly how we can help"></textarea></label>
<p class="err" id="fe" role="alert"></p>
<button class="btn wa" type="submit"><span>Send on WhatsApp</span>{WAI}</button></form></div></section>
<section class="sec alt"><div class="wrap"><div class="map"{r(0,"z")}><iframe title="Office location map" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=Guru+Krupa+Apartment+Mumbra+Thane+400612&amp;output=embed"></iframe></div></div></section>''' + footer()

def e404():
    return head("Page not found | Ansari &amp; Associates", "Page not found") + header("") + f'''<section class="sec"><div class="wrap center"><h1{r()}>Page not found</h1><p class="sub"{r(1)}>The page you are looking for does not exist.</p><div{r(2)}>{btn("Back to home", "index.html")}</div></div></section>''' + footer()

LOGO = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 52" role="img" aria-label="Ansari &amp; Associates">
<polygon points="4,48 20,4 38,4 22,48" fill="#6aa81f"/>
<text x="48" y="27" font-family="Arial Narrow,Arial,Helvetica,sans-serif" font-weight="700" font-size="26" fill="#1d2266" textLength="248" lengthAdjust="spacingAndGlyphs">ANSARI &amp; ASSOCIATES</text>
<text x="49" y="45" font-family="Arial,Helvetica,sans-serif" font-weight="600" font-size="10" fill="#33385f" textLength="246" lengthAdjust="spacing">INCOME TAX &amp; GST CONSULTANTS</text></svg>'''
HERO = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#eef4e4"/><stop offset="1" stop-color="#d9e2f3"/></linearGradient></defs>
<rect width="1600" height="900" fill="url(#g)"/><circle cx="1250" cy="300" r="320" fill="#fff" opacity=".45"/><circle cx="1480" cy="720" r="240" fill="#b9d58a" opacity=".35"/><circle cx="900" cy="760" r="180" fill="#fff" opacity=".35"/></svg>'''

os.makedirs("assets/img", exist_ok=True)
open("assets/logo.svg", "w").write(LOGO)
open("assets/img/hero-bg.svg", "w").write(HERO)
for n, f in [("index", home), ("about", about), ("services", services), ("information", information), ("contact", contact), ("404", e404)]:
    open(f"{n}.html", "w", encoding="utf-8").write(f())
print("built v" + V)
