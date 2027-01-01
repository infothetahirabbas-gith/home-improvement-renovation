#!/usr/bin/env python3
import os, json, html, shutil
ROOT=os.path.dirname(os.path.abspath(__file__))
BASE="https://home-improvement-renovation.vercel.app"
BRAND="Home Improvement & Renovation"
def U(id,w=1400): return f"https://images.unsplash.com/photo-{id}?auto=format&fit=crop&w={w}&q=80"
IMG={
"hero":U("1600585154340-be6161a56a0c",1920),"kitchen":U("1556912167-f556f1f39fdf"),"kitchen2":U("1600607687939-ce8a6c25118c"),
"bath":U("1620626011761-996317b8d101"),"bath2":U("1552321554-5fefe8c9ef14"),"living":U("1618221195710-dd6b41faaea6"),
"living2":U("1616486338812-3dadae4b4ace"),"floor":U("1581858726788-75bc0f6a952d"),"cabinets":U("1556911220-bff31c812dba"),
"door":U("1509644851169-2acc08aa25b5"),"window":U("1600607687920-4e2a09cf159d"),"sunroom":U("1600210492486-724fe5c67fb0"),
"exterior":U("1568605114967-8130f3a36994"),"exterior2":U("1512917774080-9991f1c4c750"),"roof":U("1632759145351-1d592919f522"),
"reno":U("1503387762-592deb58ef4e"),"tools":U("1504148455328-c376907d081c"),"plan":U("1504307651254-35680f356dfd"),
"bedroom":U("1567016432779-094069958ea5"),"interior":U("1600121848594-d8644e57abab"),"interior2":U("1586023492125-27b2c045efd7"),
"house":U("1600596542815-ffad4c1539a9"),"house2":U("1600047509807-ba8f99d2cdde"),"garden":U("1416879595882-3373a0480b5b"),
"tile":U("1600566752355-35792bedcfea"),"counter":U("1604709177225-055f99402ea3"),"small":U("1522708323590-d24dbb6b0267"),
"before_k":U("1484154218962-a197022b5858"),"before_b":U("1584622650111-993a426fbf0a"),"before_l":U("1493809842364-78817add7ffb"),
}
# name, slug, image, description
SERVICES=[
("Kitchen Remodeling","kitchen-remodeling","kitchen","Layouts, cabinets, worktops and lighting planned as one working kitchen."),
("Kitchen Renovation","kitchen-renovation","kitchen2","Refresh or rework your kitchen with a clear scope and sensible priorities."),
("Kitchen Cabinets","kitchen-cabinets","cabinets","Cabinet styles, storage planning, materials and fitting considerations."),
("Kitchen Countertops","kitchen-countertops","counter","Worktop materials, edges, care and what to compare before you choose."),
("Kitchen Flooring","kitchen-flooring","floor","Durable, water-aware flooring options for busy kitchens."),
("Kitchen Design","kitchen-design","kitchen","Layouts, colour, lighting and storage ideas that make cooking easier."),
("Bathroom Remodeling","bathroom-remodeling","bath","Complete bathroom transformations, from layout to finishing touches."),
("Bathroom Renovation","bathroom-renovation","bath2","Practical renovation routes for tired, small or dated bathrooms."),
("Walk-in Showers","walk-in-showers","tile","Step-free shower planning, drainage, screens and slip-aware finishes."),
("Bathtub Installation","bathtub-installation","bath2","Freestanding, inset and shower-bath options explained clearly."),
("Bathroom Flooring","bathroom-flooring","tile","Tile, vinyl and stone-effect floors that handle moisture well."),
("Bathroom Vanities","bathroom-vanities","bath","Vanity sizes, basins, storage and countertop combinations."),
("Flooring Installation","flooring-installation","floor","Subfloor checks, fitting methods and finishing details that matter."),
("Hardwood Flooring","hardwood-flooring","floor","Solid and engineered wood, grades, finishes and everyday care."),
("Tile Flooring","tile-flooring","tile","Porcelain, ceramic and natural stone tile for floors that last."),
("Cabinet Installation","cabinet-installation","cabinets","Measured, level and secure cabinet fitting, explained step by step."),
("Interior Doors","interior-doors","door","Door styles, materials, hardware and sound and light considerations."),
("Window Replacement","window-replacement","window","Frames, glazing, energy performance and installation checks."),
("Roof Inspection","roof-inspection","roof","What a careful roof inspection covers, inside and outside the home."),
("Window Installation","window-installation","window","Survey, fitting, sealing and aftercare for new windows."),
("Door Replacement","door-replacement","door","Front, back and patio door options, security and weather sealing."),
("Sunrooms","sunrooms","sunroom","Light-filled extra rooms, glazing choices and year-round comfort."),
("Home Additions","home-additions","house","Extensions and added rooms, from first sketch to approvals."),
("Exterior Renovation","exterior-renovation","exterior","Kerb appeal, cladding, roofing, windows and outdoor living."),
("Flooring","flooring","floor","Compare wood, tile, laminate, vinyl and carpet for every room."),
("Cabinets","cabinets","cabinets","Kitchen, bathroom and storage cabinetry, planned around your space."),
("Doors","doors","door","Interior, exterior and patio doors in styles that suit your home."),
("Windows","windows","window","Window styles, glazing and frames for light, warmth and quiet."),
("Home Renovation","home-renovation","house2","Whole-home renovation planning, sequencing and budget control."),
]
PROJECTS=[
("Kitchen Transformations","kitchen-transformations","kitchen","Concept kitchen transformations that show layout and finish changes."),
("Bathroom Transformations","bathroom-transformations","bath","Concept bathroom transformations, from dated to calm and practical."),
("Flooring Projects","flooring-projects","floor","Flooring concept projects across wood, tile and modern finishes."),
("Cabinet Projects","cabinet-projects","cabinets","Cabinetry concepts for kitchens, bathrooms and storage walls."),
("Door & Window Projects","door-window-projects","window","Door and window concepts that change light, access and kerb appeal."),
("Exterior Renovations","exterior-renovations","exterior2","Exterior concept renovations, from facade refresh to extension."),
("Before & After Gallery","before-after-gallery","living","Clearly labelled concept before and after inspiration."),
]
IDEAS=[
("Kitchen Ideas","kitchen-ideas","kitchen2","Colour, layout, cabinet and lighting ideas for kitchens of every size."),
("Bathroom Ideas","bathroom-ideas","bath","Calm, practical bathroom ideas for small rooms and family spaces."),
("Living Room Ideas","living-room-ideas","living2","Layouts, lighting, flooring and storage ideas for living rooms."),
("Flooring Ideas","flooring-ideas","floor","Patterns, tones and materials to lift every room from the ground up."),
("Cabinet Design Ideas","cabinet-design-ideas","cabinets","Shaker, slab, handleless and open storage cabinet inspiration."),
("Home Exterior Ideas","home-exterior-ideas","exterior","Facade, garden, door and window ideas for stronger kerb appeal."),
("Small Home Improvement Ideas","small-home-improvement-ideas","small","High-impact improvements for compact homes and tight budgets."),
]
GUIDES=[
("Kitchen Remodeling Costs","kitchen-remodeling-costs","kitchen","What drives kitchen remodeling cost, and how to compare quotes fairly."),
("Bathroom Remodeling Costs","bathroom-remodeling-costs","bath","The cost drivers behind bathroom renovation, without invented prices."),
("Flooring Installation Costs","flooring-installation-costs","floor","Material, preparation and fitting factors that shape flooring cost."),
("Cabinet Replacement Costs","cabinet-replacement-costs","cabinets","Stock, semi-custom and custom cabinetry cost factors compared."),
("Window Replacement Costs","window-replacement-costs","window","Frame, glazing, size and fitting factors behind window cost."),
("Door Installation Costs","door-installation-costs","door","Door material, hardware and fitting factors that affect total cost."),
("Home Renovation Planning","home-renovation-planning","plan","A calm, sequenced plan for scope, budget, trades and timelines."),
("Homeowner Checklists","homeowner-checklists","tools","Printable-style checklists for planning, quotes and project days."),
]
ARTICLES=[
("How Much Does Kitchen Remodeling Cost?","kitchen-remodeling-cost-guide","Costs & Guides","kitchen","Scope, cabinets, worktops, services and finishes: the real cost drivers, and how to get comparable quotes."),
("What Does Bathroom Renovation Cost?","bathroom-renovation-cost-guide","Costs & Guides","bath","Layout changes, plumbing, tiling and fixtures explained, so quotes are easier to judge."),
("How to Choose the Right Flooring","how-to-choose-the-right-flooring","Flooring","floor","Room use, moisture, comfort, maintenance and budget, matched to the right floor."),
("What Should You Know Before Replacing Windows?","before-replacing-windows","Windows","window","Frames, glazing, ventilation, fitting and guarantees to check before you sign."),
("First-Time Homebuyer Roof Inspection Guide: What to Check","first-time-homebuyer-roof-inspection-guide","Home Maintenance","roof","Shingles, flashing, gutters, attic signs and the questions to ask before you buy."),
("Kitchen Layouts That Make Cooking Easier","kitchen-layouts-that-make-cooking-easier","Kitchen","kitchen2","Work zones, storage and clearances that turn a pretty kitchen into a practical one."),
("Small Bathroom Ideas With Big Impact","small-bathroom-ideas-big-impact","Bathroom","bath2","Vanities, mirrors, lighting and tile choices that make small bathrooms feel larger."),
("Flooring Trends That Still Work in Real Homes","flooring-trends-real-homes","Design Inspiration","living","Warm wood tones, large tiles and practical patterns, judged by daily life."),
("A Calm Home Renovation Timeline, Step by Step","home-renovation-timeline","Remodeling","reno","From first measurements to final snagging, in an order that avoids rework."),
("Doors and Windows: Small Changes, Better Light","doors-windows-better-light","Design Inspiration","window","Glazed doors, larger panes and hardware updates that brighten a home."),
]
try:
    from articles_2027_01_01 import NEW_ARTICLES as _NEW, EXTRA as _EXTRA
    for _a in _NEW:
        if _a["slug"] in _EXTRA and _EXTRA[_a["slug"]] not in _a["sections"]:
            _a["sections"].append(_EXTRA[_a["slug"]])
except Exception:
    _NEW=[]
NEW_BY_SLUG={a["slug"]:a for a in _NEW}
ARTICLES=[(a["title"],a["slug"],a["cat"],a["img"],a["desc"]) for a in _NEW]+ARTICLES
def esc(s): return html.escape(s,quote=True)
def slug_url(section,slug): return f"/{section}/{slug}/"
MEGA=[("Kitchen",SERVICES[0:6]),("Bathroom",SERVICES[6:12]),("Interior",SERVICES[12:18]),("Exterior & Extensions",SERVICES[18:24])]
def header():
    mega=""
    for title,items in MEGA:
        links="".join(f'<a href="{slug_url("services",s)}">{esc(n)}</a>' for n,s,i,d in items)
        mega+=f'<div class="mega-col"><img src="{IMG[items[0][2]]}" alt="{esc(title)} renovation inspiration" loading="lazy"><h3>{title}</h3>{links}</div>'
    def drop(label,href,items,section):
        links="".join(f'<a href="{slug_url(section,s)}">{esc(n)}</a>' for n,s,i,d in items)
        return f'<div class="nav-item"><a class="nav-link" href="{href}" aria-haspopup="true">{label} <span aria-hidden="true">▾</span></a><div class="dropdown">{links}</div></div>'
    return f'''<div class="utility"><span>Inspiration, guidance and solutions for better homes.</span><span class="util-right"><a href="/contact/">Contact</a><a href="/guides/homeowner-checklists/">Homeowner Checklists</a></span></div>
<header class="site-header" id="top"><div class="wrap header-in">
<a class="logo" href="/" aria-label="{BRAND} home"><span class="logo-mark">H</span><span class="logo-text">Home Improvement<small>&amp; Renovation</small></span></a>
<nav class="main-nav" aria-label="Main navigation">
<a class="nav-link" href="/">Home</a>
<div class="nav-item"><a class="nav-link" href="/services/" aria-haspopup="true">Services <span aria-hidden="true">▾</span></a>
<div class="mega">{mega}<div class="mega-foot"><a href="/services/">Explore All Services →</a><a href="/get-a-free-quote/">Get a Free Quote →</a></div></div></div>
{drop("Projects","/projects/",PROJECTS,"projects")}
{drop("Ideas &amp; Inspiration","/ideas/",IDEAS,"ideas")}
{drop("Costs &amp; Guides","/guides/",GUIDES,"guides")}
<a class="nav-link" href="/about/">About Us</a></nav>
<div class="header-actions"><a class="icon-btn" href="/search/" aria-label="Search the site">⌕</a>
<a class="btn btn-primary btn-sm" href="/get-a-free-quote/">Get a Free Quote</a>
<button class="icon-btn menu-btn" id="menuBtn" aria-label="Open menu" aria-expanded="false">☰</button></div></div></header>
<div class="drawer" id="drawer" aria-hidden="true"><button class="icon-btn drawer-close" id="drawerClose" aria-label="Close menu">✕</button>
<nav aria-label="Mobile navigation"><a href="/">Home</a><a href="/services/">Services</a><a href="/projects/">Projects</a><a href="/ideas/">Ideas &amp; Inspiration</a><a href="/guides/">Costs &amp; Guides</a><a href="/blog/">Latest Guides</a><a href="/about/">About Us</a><a href="/contact/">Contact Us</a>
<a class="btn btn-primary" href="/get-a-free-quote/">Get a Free Quote</a>
<details><summary>Popular services</summary>{''.join(f'<a href="{slug_url("services",s)}">{esc(n)}</a>' for n,s,i,d in SERVICES[:12])}</details>
</nav></div>'''
def footer():
    return f'''<footer class="site-footer"><div class="wrap foot-grid">
<div><a class="logo logo-light" href="/"><span class="logo-mark">H</span><span class="logo-text">Home Improvement<small>&amp; Renovation</small></span></a>
<p>Practical renovation guidance, design inspiration and service discovery for homeowners planning a better home.</p>
<p><a href="/contact/">Contact us</a> · <a href="/search/">Search</a></p></div>
<div><h3>Services</h3>{''.join(f'<a href="{slug_url("services",s)}">{esc(n)}</a>' for n,s,i,d in [SERVICES[0],SERVICES[6],SERVICES[24],SERVICES[25],SERVICES[26],SERVICES[27],SERVICES[21]])}</div>
<div><h3>Resources</h3><a href="/guides/">Home Improvement Guides</a><a href="/ideas/">Renovation Ideas</a><a href="/projects/">Project Gallery</a><a href="/guides/">Cost Guides</a><a href="/guides/homeowner-checklists/">Homeowner Resources</a><a href="/blog/">Blog</a></div>
<div><h3>Company</h3><a href="/about/">About Us</a><a href="/contact/">Contact Us</a><a href="/privacy-policy/">Privacy Policy</a><a href="/terms/">Terms &amp; Conditions</a><a href="/cookie-policy/">Cookie Policy</a><a href="/editorial-policy/">Editorial Policy</a></div>
</div><div class="wrap foot-bottom"><span>© 2027 {BRAND}. Concept and inspiration imagery is labelled as such.</span>
<span><a href="/sitemap/">Sitemap</a> · <a href="/privacy-policy/">Privacy</a> · <a href="/terms/">Terms</a> · <a href="/cookie-policy/">Cookie preferences</a></span></div></footer>
<button id="toTop" aria-label="Back to top">↑</button>'''
def page(path,title,desc,body,img="hero",schema=None):
    url=BASE+path
    sch=schema or {"@context":"https://schema.org","@type":"WebSite","name":BRAND,"url":BASE+"/"}
    doc=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{url}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="{url}"><meta property="og:image" content="{IMG[img]}">
<meta name="twitter:card" content="summary_large_image"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="manifest" href="/manifest.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Manrope:wght@600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css"><script type="application/ld+json">{json.dumps(sch)}</script></head>
<body>{header()}<main>{body}</main>{footer()}<script src="/assets/app.js" defer></script></body></html>'''
    out=os.path.join(ROOT,path.strip("/"),"index.html") if path!="/" else os.path.join(ROOT,"index.html")
    os.makedirs(os.path.dirname(out),exist_ok=True)
    open(out,"w").write(doc)
    return path
def card(n,s,i,d,section,label="Explore"):
    return f'<article class="card reveal"><a class="card-img" href="{slug_url(section,s)}"><img src="{IMG[i]}" alt="{esc(n)} inspiration" loading="lazy"></a><div class="card-body"><h3><a href="{slug_url(section,s)}">{esc(n)}</a></h3><p>{esc(d)}</p><a class="arrow-link" href="{slug_url(section,s)}">{label} <span>→</span></a></div></article>'
def article_card(a):
    n,s,cat,i,d=a
    _na=NEW_BY_SLUG.get(s)
    _src=f"/assets/images/{s}-thumbnail.svg" if _na else IMG[i]
    _alt=_na["alt"] if _na else n
    return f'<article class="card reveal"><a class="card-img" href="/blog/{s}/"><img src="{_src}" alt="{esc(_alt)}" width="1200" height="675" loading="lazy"></a><div class="card-body"><span class="tag">{esc(cat)}</span><h3><a href="/blog/{s}/">{esc(n)}</a></h3><p>{esc(d)}</p><p class="meta">Home Improvement &amp; Renovation Editorial · Updated 1 January 2027</p><a class="arrow-link" href="/blog/{s}/">Read More <span>→</span></a></div></article>'
def newsletter():
    return '''<section class="section newsletter"><div class="wrap narrow reveal"><h2>Get Fresh Ideas for a Better Home</h2>
<p>Receive helpful renovation guides, home improvement inspiration and practical homeowner tips.</p>
<form class="inline-form" data-form="newsletter" novalidate><label class="sr" for="nl-email">Email address</label>
<input id="nl-email" name="email" type="email" required placeholder="Your email address" autocomplete="email">
<button class="btn btn-primary" type="submit">Subscribe</button></form>
<p class="fine">By subscribing you agree to receive occasional emails. See our <a href="/privacy-policy/">Privacy Policy</a>. Unsubscribe at any time.</p>
<p class="form-msg" role="status"></p></div></section>'''
def cta():
    return f'''<section class="cta-band" style="background-image:linear-gradient(rgba(38,55,47,.72),rgba(38,55,47,.72)),url({IMG['house']})">
<div class="wrap reveal"><h2>Ready to Make Your Home Better?</h2><p>Explore renovation possibilities, discover practical solutions and take the next step toward improving your home.</p>
<div class="btn-row"><a class="btn btn-light" href="/services/">Explore Services</a><a class="btn btn-outline-light" href="/contact/">Contact Us</a></div></div></section>'''
def topic_body(n,section,i,d,related):
    rel="".join(card(*r,section) for r in related[:3])
    faqs=[(f"How should I start planning {n.lower()}?",f"Start with how the space is used today, what must change, and what can stay. Measure carefully, photograph the current condition, then write a short scope before asking for quotes."),
    (f"What affects the cost of {n.lower()}?", "Size, material quality, structural or services changes, access, preparation work and finishing level are the main drivers. We do not publish unverified prices, so compare itemised quotes for the same scope."),
    (f"How do I compare professionals for {n.lower()}?", "Ask for itemised scope, materials, timeline, payment stages, guarantees and references. Check insurance and any local licensing that applies to the trade.")]
    faq="".join(f"<details class='faq'><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q,a in faqs)
    return f'''<section class="page-hero" style="background-image:linear-gradient(rgba(34,39,34,.62),rgba(34,39,34,.62)),url({IMG[i]})">
<div class="wrap"><p class="crumb"><a href="/">Home</a> / <a href="/{section}/">{section.title()}</a> / {esc(n)}</p><h1>{esc(n)}</h1><p>{esc(d)}</p>
<div class="btn-row"><a class="btn btn-light" href="/get-a-free-quote/">Get a Free Quote</a><a class="btn btn-outline-light" href="/guides/">Read Cost &amp; Planning Guides</a></div></div></section>
<section class="section"><div class="wrap two-col"><div class="prose reveal"><h2>Plan {esc(n)} with confidence</h2>
<p>{esc(d)} The best results come from a clear brief: how you live in the space, what is not working, your must-haves, and the finish level you want. Photographs, measurements and a short priority list make every conversation with a professional more productive.</p>
<h3>What to decide first</h3><ul><li>Scope: refresh, partial renovation or full transformation, and what stays.</li>
<li>Layout and measurements, including doors, windows, services and clearances.</li>
<li>Materials and finishes, judged on durability, care and how they age.</li>
<li>Budget range and contingency, with quotes compared on the same scope.</li>
<li>Timeline, access, waste removal and how the home stays usable during work.</li></ul>
<h3>Questions to ask before you commit</h3><ul><li>What exactly is included, item by item, and what is excluded?</li>
<li>Which materials and brands are specified, and what are the alternatives?</li>
<li>How are changes priced, and how are payment stages tied to progress?</li>
<li>What guarantees apply to workmanship and products?</li></ul>
<h2>Frequently asked questions</h2>{faq}</div>
<aside class="side reveal"><img src="{IMG[i]}" alt="{esc(n)} detail inspiration" loading="lazy">
<div class="side-box"><h3>Start your project</h3><p>Tell us about your home and what you want to improve.</p><a class="btn btn-primary" href="/get-a-free-quote/">Get a Free Quote</a>
<p class="fine">Concept and inspiration imagery. No fabricated projects, ratings or prices.</p></div></aside></div></section>
<section class="section alt"><div class="wrap"><h2>Related {section.title()}</h2><div class="grid grid-3">{rel}</div></div></section>{cta()}{newsletter()}'''

def rich_article_body(a):
    na=NEW_BY_SLUG[a[1]]; n,s,cat,i,d=a
    others=[x for x in ARTICLES if x[1]!=s][:3]
    rel="".join(article_card(x) for x in others)
    toc_items="".join(f'<li><a href="#{sid}">{esc(h)}</a></li>' for h,sid,_ in na["sections"])
    toc_items+='<li><a href="#faqs">Frequently asked questions</a></li>'
    glance_rows="".join("<tr>"+"".join(f"<td>{esc(c)}</td>" for c in row)+"</tr>" for row in na["glance"])
    glance_head="".join(f"<th>{esc(h)}</th>" for h in (["At a glance","Detail","Detail"][:len(na["glance"][0])]))
    sections_html="".join(f'<h2 id="{sid}">{esc(h)}</h2>{body}' for h,sid,body in na["sections"])
    faq_html="".join(f"<details class='faq'><summary><span>{esc(q)}</span><span class='faq-icon' aria-hidden='true'>+</span></summary><p>{esc(ans)}</p></details>" for q,ans in na["faqs"])
    schema={"@context":"https://schema.org","@graph":[
      {"@type":"Article","headline":n,"description":d,"datePublished":"2027-01-01","dateModified":"2027-01-01","author":{"@type":"Organization","name":BRAND+" Editorial"},"image":BASE+f"/assets/images/{s}-thumbnail.svg","mainEntityOfPage":BASE+f"/blog/{s}/"},
      {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":ans}} for q,ans in na["faqs"]]},
      {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":BASE+"/"},{"@type":"ListItem","position":2,"name":"Guides","item":BASE+"/blog/"},{"@type":"ListItem","position":3,"name":n,"item":BASE+f"/blog/{s}/"}]}]}
    body=f'''<section class="page-hero" style="background-image:linear-gradient(rgba(34,39,34,.62),rgba(34,39,34,.62)),url({IMG[i]})">
<div class="wrap"><p class="crumb"><a href="/">Home</a> / <a href="/blog/">Guides</a> / {esc(cat)}</p><h1>{esc(n)}</h1><p>{esc(d)}</p>
<p class="meta light">Home Improvement &amp; Renovation Editorial \u00b7 Published 1 January 2027 \u00b7 Updated 1 January 2027 \u00b7 United States</p></div></section>
<section class="section"><div class="wrap narrow prose">
<div class="quick-answer"><h2>Quick answer</h2><p>{esc(na["quick"])}</p><p class="fine">Locality: United States. Inches first, metric in brackets. Currency is US dollars where money is mentioned, with no invented prices.</p></div>
<figure class="article-figure"><img src="/assets/images/{s}-thumbnail.svg" alt="{esc(na["alt"])}" width="1200" height="675"><figcaption>Concept illustration for this guide. Not a completed project.</figcaption></figure>
<details class="toc"><summary><span>Table of Contents</span><span class="toc-arrow" aria-hidden="true">\u25be</span></summary><nav aria-label="Table of contents"><ul>{toc_items}</ul></nav></details>
<h2>At a glance</h2><div class="table-wrap"><table><thead><tr>{glance_head}</tr></thead><tbody>{glance_rows}</tbody></table></div>
{sections_html}
<h2 id="faqs">Frequently asked questions</h2>{faq_html}
<p class="fine">{esc(na["sources"])}</p>
<p>Ready to explore options for your home? Browse our <a href="/services/">home improvement services</a> or <a href="/get-a-free-quote/">prepare a quote enquiry</a>. The form prepares a copyable summary only, until a verified inbox is connected.</p>
</div></section><section class="section alt"><div class="wrap"><h2>Related guides</h2><div class="grid grid-3">{rel}</div></div></section>{cta()}{newsletter()}'''
    return body,schema
def article_body(a):
    if a[1] in NEW_BY_SLUG: return rich_article_body(a)
    n,s,cat,i,d=a
    rel="".join(article_card(x) for x in ARTICLES if x[1]!=s)[:0]
    others=[x for x in ARTICLES if x[1]!=s][:3]
    rel="".join(article_card(x) for x in others)
    schema={"@context":"https://schema.org","@type":"Article","headline":n,"description":d,"datePublished":"2027-01-01","dateModified":"2027-01-01","author":{"@type":"Organization","name":BRAND+" Editorial"},"image":IMG[i],"mainEntityOfPage":BASE+f"/blog/{s}/"}
    body=f'''<section class="page-hero" style="background-image:linear-gradient(rgba(34,39,34,.62),rgba(34,39,34,.62)),url({IMG[i]})">
<div class="wrap"><p class="crumb"><a href="/">Home</a> / <a href="/blog/">Guides</a> / {esc(cat)}</p><h1>{esc(n)}</h1><p>{esc(d)}</p>
<p class="meta light">Home Improvement &amp; Renovation Editorial · Published 1 January 2027 · Updated 1 January 2027</p></div></section>
<section class="section"><div class="wrap narrow prose reveal">
<p>{esc(d)} This guide focuses on decisions you can verify: measurements, materials, scope and questions that make quotes comparable. Where costs vary by location and specification, we explain the drivers instead of publishing unverified figures.</p>
<h2>Start with the outcome, not the product</h2><p>Write down what the finished space must do, who uses it, and what frustrates you today. A short brief with measurements and photographs helps professionals price the same job, and helps you spot missing items in a quote.</p>
<h2>The decisions that matter most</h2><ul><li><strong>Scope:</strong> what is removed, kept, moved or added, including services and structural work.</li>
<li><strong>Materials:</strong> durability, moisture resistance, care, warranty and how finishes age.</li>
<li><strong>Preparation:</strong> subfloors, walls, waterproofing, ventilation and making good.</li>
<li><strong>Access and sequencing:</strong> deliveries, waste, parking, and the order trades attend.</li>
<li><strong>Finishing level:</strong> trims, sealants, lighting, hardware and snagging.</li></ul>
<h2>How to compare quotes fairly</h2><p>Ask each professional to itemise labour, materials, preparation, waste removal, guarantees and exclusions against the same written scope. The cheapest headline price is rarely the cheapest finished project if preparation or finishing items are missing.</p>
<h2>Before work starts</h2><ul><li>Confirm the final scope, materials and payment stages in writing.</li><li>Agree how changes are priced and approved.</li><li>Check insurance, guarantees and any local rules that apply.</li><li>Photograph the space and protect floors, furniture and access routes.</li></ul>
<p>Ready to explore options for your home? Browse our <a href="/services/">home improvement services</a> or <a href="/get-a-free-quote/">request a free quote</a>.</p>
</div></section><section class="section alt"><div class="wrap"><h2>Related guides</h2><div class="grid grid-3">{rel}</div></div></section>{cta()}{newsletter()}'''
    return body,schema
def index_page(section,title,desc,items,img):
    cards="".join(card(*x,section) for x in items)
    body=f'''<section class="page-hero" style="background-image:linear-gradient(rgba(34,39,34,.62),rgba(34,39,34,.62)),url({IMG[img]})">
<div class="wrap"><p class="crumb"><a href="/">Home</a> / {esc(title)}</p><h1>{esc(title)}</h1><p>{esc(desc)}</p></div></section>
<section class="section"><div class="wrap"><div class="grid grid-4">{cards}</div></div></section>{cta()}{newsletter()}'''
    return page(f"/{section}/",f"{title} | {BRAND}",desc,body,img)
def homepage():
    svc=[SERVICES[0],SERVICES[6],SERVICES[24],SERVICES[2],SERVICES[26],SERVICES[27],SERVICES[21],SERVICES[28]]
    trans=[("Kitchen","before_k","kitchen","A brighter layout, better storage and a calmer palette.","/projects/kitchen-transformations/"),
    ("Bathroom","before_b","bath","Modern fixtures, larger-format tile and layered lighting.","/projects/bathroom-transformations/"),
    ("Flooring","before_l","floor","Continuous flooring that connects rooms and simplifies care.","/projects/flooring-projects/"),
    ("Cabinets","cabinets","kitchen2","Full-height storage and integrated appliances.","/projects/cabinet-projects/"),
    ("Interior","interior2","living","Light, layout and materials refreshed as one scheme.","/projects/before-after-gallery/"),
    ("Exterior","exterior","exterior2","Facade, windows and outdoor living improved together.","/projects/exterior-renovations/")]
    tcards=""
    for cat,b,a,d,href in trans:
        tcards+=f'''<article class="card reveal" data-cat="{cat.lower()}"><div class="ba"><img class="ba-after" src="{IMG[a]}" alt="{cat} concept after renovation" loading="lazy">
<div class="ba-before"><img src="{IMG[b]}" alt="{cat} concept before renovation" loading="lazy"></div>
<span class="ba-tag left">Before</span><span class="ba-tag right">After</span>
<input type="range" min="0" max="100" value="50" aria-label="Compare before and after {cat} concept images"></div>
<div class="card-body"><span class="tag">{cat} · Concept</span><h3>{cat} Transformation</h3><p>{d}</p><a class="arrow-link" href="{href}">View Project <span>→</span></a></div></article>'''
    filters="".join(f'<button class="filter-btn{" active" if c=="All" else ""}" data-filter="{c.lower()}">{c}</button>' for c in ["All","Kitchen","Bathroom","Flooring","Cabinets","Interior","Exterior"])
    ideas=[IDEAS[0],IDEAS[1],IDEAS[3],IDEAS[4],("Modern Doors","doors","door",""),("Window Designs","windows","window","")]
    idea_cards=""
    for idx,(n,s,i,d) in enumerate(ideas):
        href=f"/ideas/{s}/" if s in [x[1] for x in IDEAS] else f"/services/{s}/"
        idea_cards+=f'<a class="idea-card reveal{" tall" if idx in (0,3) else ""}" href="{href}"><img src="{IMG[i]}" alt="{esc(n)} inspiration" loading="lazy"><span>{esc(n)}</span></a>'
    guides="".join(article_card(a) for a in ARTICLES[6:10])
    latest="".join(article_card(a) for a in ARTICLES[:6])
    body=f'''<section class="hero"><img class="hero-img" src="{IMG['hero']}" alt="Premium renovated home exterior in warm evening light" fetchpriority="high">
<div class="hero-overlay"></div><div class="wrap hero-in"><p class="eyebrow">Home Improvement &amp; Renovation</p>
<h1>Transform Your House Into the Home You&apos;ve Always Imagined</h1>
<p>Discover expert home improvement ideas, renovation services, practical guides and inspiration to make every space in your home better.</p>
<div class="btn-row"><a class="btn btn-primary" href="/services/">Explore Home Improvement Services</a><a class="btn btn-outline-light" href="/ideas/">Explore Design Ideas</a></div>
<p class="hero-trust">Inspiration, guidance and solutions for better homes.</p></div><a class="scroll-cue" href="#trust" aria-label="Scroll to explore">↓</a></section>
<section class="section trust" id="trust"><div class="wrap grid grid-4">
{''.join(f'<div class="trust-item reveal"><span class="trust-icon">{ic}</span><h2>{t}</h2><p>{d}</p></div>' for ic,t,d in [("◎","Expert Home Improvement Guidance","Clear, practical advice for real homes and real decisions."),("▤","Practical Renovation Resources","Checklists, planning guides and cost drivers explained."),("⌂","Inspiration for Every Room","Kitchens, bathrooms, flooring, doors, windows and exteriors."),("✓","Smarter Home Improvement Decisions","Compare materials, scope and quotes with confidence.")])}
</div></section>
<section class="section alt"><div class="wrap"><div class="sec-head reveal"><p class="eyebrow dark">Our Services</p><h2>Everything You Need to Improve Your Home</h2>
<p>From beautiful kitchen transformations to complete bathroom renovations, discover solutions for every part of your home.</p></div>
<div class="grid grid-4">{''.join(card(*x,"services","Explore Service") for x in svc)}</div>
<p class="center"><a class="btn btn-primary" href="/services/">Explore All Services</a></p></div></section>
<section class="section"><div class="wrap"><div class="sec-head reveal"><p class="eyebrow dark">Transformations</p><h2>See What&apos;s Possible With the Right Renovation</h2>
<p>Drag the slider on each concept project. Imagery is clearly labelled concept and inspiration until genuine completed projects are published.</p></div>
<div class="filters" role="group" aria-label="Filter transformations">{filters}</div>
<div class="grid grid-3" id="transGrid">{tcards}</div></div></section>
<section class="section alt"><div class="wrap split"><div class="split-img reveal"><img src="{IMG['kitchen']}" alt="Premium modern kitchen with island and natural light" loading="lazy"></div>
<div class="reveal"><p class="eyebrow dark">Kitchen Remodeling</p><h2>Create a Kitchen That Works Beautifully</h2>
<p>Explore kitchen remodeling ideas, cabinet designs, countertops, layouts, flooring and practical improvements to create a functional and attractive kitchen.</p>
<ul class="link-list"><li><a href="/services/kitchen-remodeling/">Kitchen Remodeling</a></li><li><a href="/services/kitchen-cabinets/">Kitchen Cabinets</a></li><li><a href="/services/kitchen-flooring/">Kitchen Flooring</a></li><li><a href="/ideas/kitchen-ideas/">Kitchen Design Ideas</a></li></ul>
<a class="btn btn-primary" href="/services/kitchen-remodeling/">Explore Kitchen Remodeling</a></div></div></section>
<section class="section"><div class="wrap split reverse"><div class="reveal"><p class="eyebrow dark">Bathroom Remodeling</p><h2>Make Your Bathroom Feel Like a Retreat</h2>
<p>Discover bathroom renovation ideas, walk-in showers, modern vanities, tile designs, bathtubs and smart ways to improve your bathroom.</p>
<ul class="link-list"><li><a href="/services/bathroom-remodeling/">Bathroom Remodeling</a></li><li><a href="/services/walk-in-showers/">Walk-in Showers</a></li><li><a href="/services/bathroom-vanities/">Bathroom Vanities</a></li><li><a href="/services/bathroom-flooring/">Bathroom Flooring</a></li></ul>
<a class="btn btn-primary" href="/services/bathroom-remodeling/">Explore Bathroom Remodeling</a></div>
<div class="split-img reveal"><img src="{IMG['bath']}" alt="Luxury modern bathroom with walk-in shower and vanity" loading="lazy"></div></div></section>
<section class="section alt"><div class="wrap"><div class="sec-head reveal"><p class="eyebrow dark">Inspiration</p><h2>Fresh Ideas for Every Corner of Your Home</h2></div>
<div class="idea-grid">{idea_cards}</div></div></section>
<section class="section"><div class="wrap"><div class="sec-head reveal"><p class="eyebrow dark">Costs &amp; Planning</p><h2>Plan Your Next Home Improvement Project With Confidence</h2>
<p>Understand cost drivers and planning decisions. We never display unverified prices or estimates.</p></div>
<div class="grid grid-4">{guides}</div></div></section>
<section class="section alt"><div class="wrap split"><div class="split-img reveal"><img src="{IMG['roof']}" alt="Roof inspection of a residential home" loading="lazy"></div>
<div class="reveal"><p class="eyebrow dark">Roof Inspection Guide</p><h2>Buying Your First Home? Don&apos;t Overlook the Roof.</h2>
<p>Learn what to look for during a roof inspection, identify potential warning signs and understand which questions to ask before purchasing a property.</p>
<a class="btn btn-primary" href="/blog/first-time-homebuyer-roof-inspection-guide/">Read the Roof Inspection Guide</a></div></div></section>
<section class="section"><div class="wrap"><div class="sec-head reveal"><p class="eyebrow dark">Why Planning Matters</p><h2>Make Better Decisions Before Starting Your Project</h2></div>
<div class="grid grid-4">{''.join(f'<div class="info-card reveal"><span class="trust-icon">{ic}</span><h3>{t}</h3><p>{d}</p></div>' for ic,t,d in [("◎","Understand Your Project","Define scope, priorities and what success looks like."),("▦","Compare Materials &amp; Designs","Judge durability, care, warranty and finish, not just looks."),("▤","Plan Your Budget","Compare itemised quotes and keep a sensible contingency."),("✓","Find the Right Professionals","Check scope, insurance, guarantees and references.")])}</div></div></section>
<section class="section alt"><div class="wrap"><div class="sec-head reveal"><p class="eyebrow dark">Latest Guides</p><h2>Explore Our Latest Home Improvement Guides</h2></div>
<div class="grid grid-3">{latest}</div><p class="center"><a class="btn btn-primary" href="/blog/">Explore All Guides</a></p></div></section>
{cta()}{newsletter()}'''
    return page("/","Home Improvement & Renovation Ideas, Services and Guides",
    "Explore kitchen and bathroom remodeling, flooring, cabinets, doors, windows and home renovation ideas. Find practical guides and inspiration for a better home.",body,"hero")
def simple(path,title,desc,img,inner):
    body=f'''<section class="page-hero" style="background-image:linear-gradient(rgba(34,39,34,.62),rgba(34,39,34,.62)),url({IMG[img]})">
<div class="wrap"><p class="crumb"><a href="/">Home</a> / {esc(title)}</p><h1>{esc(title)}</h1><p>{esc(desc)}</p></div></section>
<section class="section"><div class="wrap narrow prose reveal">{inner}</div></section>{cta()}{newsletter()}'''
    return page(path,f"{title} | {BRAND}",desc,body,img)
def form_page(path,title,desc,img,kind):
    opts="".join(f'<option>{esc(n)}</option>' for n,s,i,d in SERVICES)
    extra=f'<label>Service needed<select name="service" required><option value="">Select a service</option>{opts}</select></label><label>Property location<input name="location" required placeholder="Town or postcode area"></label><label>Preferred timeline<select name="timeline"><option>As soon as possible</option><option>Within 1 to 3 months</option><option>Planning ahead</option></select></label>' if kind=="quote" else ''
    inner=f'''<form class="stack-form" data-form="{kind}" novalidate>
<label>Full name<input name="name" required autocomplete="name"></label>
<label>Email address<input name="email" type="email" required autocomplete="email"></label>
<label>Phone (optional)<input name="phone" type="tel" autocomplete="tel"></label>{extra}
<label>Tell us about your project<textarea name="message" rows="6" required placeholder="Room, current condition, what you want to change, measurements if known"></textarea></label>
<label class="check"><input type="checkbox" name="consent" required> I agree to be contacted about this enquiry and accept the <a href="/privacy-policy/">Privacy Policy</a>.</label>
<button class="btn btn-primary" type="submit">{'Request My Free Quote' if kind=='quote' else 'Send Message'}</button>
<p class="form-msg" role="status"></p>
<p class="fine">Your enquiry is validated in your browser and prepared as a summary you can copy. A connected inbox will be added once verified contact details are supplied, so nothing is silently lost or faked.</p></form>'''
    return simple(path,title,desc,img,inner)
def main():
    paths=[homepage()]
    paths.append(index_page("services","Home Improvement Services","Kitchen, bathroom, flooring, cabinets, doors, windows, sunrooms and whole-home renovation services and guidance.",SERVICES,"kitchen"))
    paths.append(index_page("projects","Renovation Projects & Transformations","Clearly labelled concept transformations and project inspiration for kitchens, bathrooms, flooring, cabinets, doors, windows and exteriors.",PROJECTS,"living"))
    paths.append(index_page("ideas","Home Improvement Ideas & Inspiration","Kitchen, bathroom, living room, flooring, cabinet, exterior and small-home ideas.",IDEAS,"living2"))
    paths.append(index_page("guides","Costs & Home Improvement Guides","Cost drivers, planning guides and homeowner checklists, without unverified prices.",GUIDES,"plan"))
    for items,section in [(SERVICES,"services"),(PROJECTS,"projects"),(IDEAS,"ideas"),(GUIDES,"guides")]:
        for idx,(n,s,i,d) in enumerate(items):
            related=[items[(idx+k)%len(items)] for k in (1,2,3)]
            paths.append(page(slug_url(section,s),f"{n} | {BRAND}",d,topic_body(n,section,i,d,related),i))
    blog_cards="".join(article_card(a) for a in ARTICLES)
    paths.append(page("/blog/",f"Home Improvement Guides & Articles | {BRAND}","Latest kitchen, bathroom, flooring, window, roof and renovation planning guides.",
      f'''<section class="page-hero" style="background-image:linear-gradient(rgba(34,39,34,.62),rgba(34,39,34,.62)),url({IMG['interior']})"><div class="wrap"><p class="crumb"><a href="/">Home</a> / Guides</p><h1>Home Improvement Guides</h1><p>Practical, people-first guidance for planning, budgeting and improving your home.</p></div></section>
<section class="section"><div class="wrap"><div class="grid grid-3">{blog_cards}</div></div></section>{cta()}{newsletter()}''',"interior"))
    for a in ARTICLES:
        body,schema=article_body(a)
        paths.append(page(f"/blog/{a[1]}/",NEW_BY_SLUG[a[1]]["seo"] if a[1] in NEW_BY_SLUG else f"{a[0]} | {BRAND}",a[4],body,a[3],schema))
    paths.append(form_page("/get-a-free-quote/","Get a Free Quote","Tell us about your kitchen, bathroom, flooring, door, window or renovation project.","house","quote"))
    paths.append(form_page("/contact/","Contact Us","Ask a question about home improvement services, guides or your renovation project.","interior2","contact"))
    paths.append(simple("/about/","About Us","A premium home improvement destination for services, inspiration and practical homeowner guidance.","house2",
      "<p>Home Improvement &amp; Renovation helps homeowners discover renovation services, explore project ideas, understand improvement cost drivers, compare solutions and prepare better enquiries for professionals.</p><h2>How we work</h2><ul><li>No fabricated customer counts, ratings, certifications, testimonials or completed projects.</li><li>Concept and inspiration imagery is labelled as such.</li><li>Cost guidance explains drivers instead of publishing unverified prices.</li><li>Guides are written to help homeowners compare scope, materials and quotes fairly.</li></ul><p>Explore our <a href='/services/'>services</a>, <a href='/ideas/'>ideas</a> and <a href='/guides/'>cost and planning guides</a>.</p>"))
    for slug,title,txt in [("privacy-policy","Privacy Policy","We collect only the information you choose to submit through enquiry and newsletter forms, and use it to respond to your request. We do not sell personal information. Analytics and advertising tools will only be enabled with verified accounts and updated consent information."),
    ("terms","Terms & Conditions","Content on this site is general home improvement information, not a substitute for professional, structural, electrical, plumbing or legal advice. Always check local rules, permits, insurance and guarantees before work begins. Concept imagery does not represent completed projects."),
    ("cookie-policy","Cookie Policy","This site uses essential functionality for navigation and forms. Optional analytics or advertising cookies will only be added with clear consent controls and verified provider details."),
    ("editorial-policy","Editorial Policy","Our guides explain decisions, materials, scope and cost drivers in plain language. We do not invent prices, statistics, ratings, testimonials or project histories. Where figures vary by location or specification, we say so and show readers how to compare itemised quotes.")]:
        paths.append(simple(f"/{slug}/",title,txt,"interior",f"<p>{esc(txt)}</p><p>Questions about this page can be sent through our <a href='/contact/'>contact page</a>.</p>"))
    # search
    index=[]
    for items,section in [(SERVICES,"services"),(PROJECTS,"projects"),(IDEAS,"ideas"),(GUIDES,"guides")]:
        for n,s,i,d in items: index.append({"title":n,"url":slug_url(section,s),"desc":d,"section":section.title()})
    for n,s,cat,i,d in ARTICLES: index.append({"title":n,"url":f"/blog/{s}/","desc":d,"section":cat})
    os.makedirs(os.path.join(ROOT,"assets"),exist_ok=True)
    open(os.path.join(ROOT,"assets/search-index.json"),"w").write(json.dumps(index,indent=1))
    paths.append(page("/search/",f"Search | {BRAND}","Search home improvement services, projects, ideas and guides.",
      '''<section class="section search-sec"><div class="wrap narrow"><p class="eyebrow dark">Search</p><h1>Search Home Improvement</h1>
<form class="inline-form" id="searchForm"><label class="sr" for="q">Search</label><input id="q" type="search" placeholder="Kitchen, flooring, roof inspection..."><button class="btn btn-primary">Search</button></form>
<div id="searchResults" class="search-results" aria-live="polite"></div></div></section>''',"living"))
    links="".join(f'<li><a href="{p}">{p}</a></li>' for p in sorted(set(paths)))
    paths.append(simple("/sitemap/","Sitemap","Every page on Home Improvement & Renovation.","plan",f"<ul class='sitemap-list'>{links}</ul>"))
    # assets + meta files

    # unique original SVG thumbnails for 2027-01-01 articles
    os.makedirs(os.path.join(ROOT,"assets/images"),exist_ok=True)
    _palettes=[("#26372F","#B88C72"),("#31493D","#D9C8B5"),("#5A4632","#E8DCC8"),("#2F4858","#C9A86A"),("#4A3728","#D9C8B5"),("#26372F","#9DB4A0"),("#6B4F35","#EFE6D8"),("#334155","#C9A86A"),("#3E5641","#E8DCC8"),("#26372F","#B88C72")]
    for _idx,_na in enumerate(_NEW):
        _bg,_ac=_palettes[_idx%len(_palettes)]
        _words=_na["title"].replace(":","").split()
        _lines=[]; _cur=""
        for _w in _words:
            if len(_cur+" "+_w)>26: _lines.append(_cur.strip()); _cur=_w
            else: _cur+=" "+_w
        if _cur.strip(): _lines.append(_cur.strip())
        _text="".join(f'<text x="70" y="{300+_j*58}" font-family="Manrope,Arial,sans-serif" font-size="46" font-weight="800" fill="#FFFFFF">{esc(_ln)}</text>' for _j,_ln in enumerate(_lines[:4]))
        _svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="675" viewBox="0 0 1200 675"><rect width="1200" height="675" fill="{_bg}"/><circle cx="1050" cy="90" r="210" fill="{_ac}" opacity="0.35"/><circle cx="1120" cy="560" r="150" fill="{_ac}" opacity="0.25"/><path d="M70 190 L180 100 L290 190" fill="none" stroke="{_ac}" stroke-width="16" stroke-linecap="round"/><path d="M105 175 V255 H255 V175" fill="none" stroke="#FFFFFF" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/><text x="70" y="95" font-family="Inter,Arial,sans-serif" font-size="30" font-weight="700" letter-spacing="3" fill="{_ac}">{esc(_na["cat"].upper())}</text>{_text}<text x="70" y="610" font-family="Inter,Arial,sans-serif" font-size="28" fill="#E9E2D6">Home Improvement &amp; Renovation \u00b7 Concept illustration</text></svg>'''
        open(os.path.join(ROOT,"assets/images",_na["slug"]+"-thumbnail.svg"),"w").write(_svg)
    open(os.path.join(ROOT,"assets/style.css"),"w").write(CSS)
    open(os.path.join(ROOT,"assets/app.js"),"w").write(JS)
    open(os.path.join(ROOT,"favicon.svg"),"w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#26372F"/><path d="M14 34 32 18l18 16" fill="none" stroke="#D9C8B5" stroke-width="6" stroke-linecap="round"/><path d="M22 32v16h20V32" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    open(os.path.join(ROOT,"manifest.webmanifest"),"w").write(json.dumps({"name":BRAND,"short_name":"Home Improvement","start_url":"/","display":"standalone","background_color":"#F8F7F3","theme_color":"#26372F","icons":[{"src":"/favicon.svg","sizes":"any","type":"image/svg+xml"}]}))
    open(os.path.join(ROOT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    urls=sorted(set(paths))
    open(os.path.join(ROOT,"sitemap.xml"),"w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+
      "\n".join(f"<url><loc>{BASE}{p}</loc><lastmod>2027-01-01</lastmod></url>" for p in urls)+"\n</urlset>\n")
    open(os.path.join(ROOT,"404.html"),"w").write(page("/404/","Page Not Found","The page you requested could not be found.",
      '<section class="section"><div class="wrap narrow center"><h1>Page Not Found</h1><p>Try our services, ideas or guides instead.</p><p><a class="btn btn-primary" href="/services/">Explore Services</a></p></div></section>',"house"))
    shutil.rmtree(os.path.join(ROOT,"404"),ignore_errors=True)
    open(os.path.join(ROOT,"vercel.json"),"w").write(json.dumps({"cleanUrls":True,"trailingSlash":True,"headers":[{"source":"/(.*)","headers":[{"key":"X-Content-Type-Options","value":"nosniff"},{"key":"Referrer-Policy","value":"strict-origin-when-cross-origin"}]}]},indent=1))
    open(os.path.join(ROOT,"README.md"),"w").write(f"# {BRAND}\n\nPremium home improvement and renovation website: services, concept transformations, ideas, cost and planning guides, search and quote enquiry.\n\n- Live: {BASE}\n- Build: `python3 build.py` (static site, no dependencies)\n- Rules: no fabricated prices, ratings, testimonials, certifications or completed projects; concept imagery labelled; em dash count 0.\n- Pending owner inputs: final brand/domain, verified contact inbox, GA4, Search Console, CMS/newsletter provider.\n")
    os.makedirs(os.path.join(ROOT,"docs"),exist_ok=True)
    open(os.path.join(ROOT,"docs/PRD.md"),"w").write("# PRD summary\n\nPremium Home Improvement & Renovation site per Tahir PRD 1 Jan 2027: palette #26372F/#B88C72/#F8F7F3, Manrope/Inter, mega menu, 13 homepage sections, before-after sliders, filters, search, quote/contact/newsletter forms, SEO schema, sitemap. No fabricated prices/ratings/projects.\n")
    print(f"pages={len(urls)} articles={len(ARTICLES)} services={len(SERVICES)}")
CSS=r"""
:root{--primary:#26372F;--secondary:#B88C72;--bg:#F8F7F3;--surface:#fff;--heading:#222722;--body:#4d544d;--accent:#D9C8B5;--border:#E8E6E0}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;font-family:Inter,system-ui,sans-serif;color:var(--body);background:var(--bg);line-height:1.65}
h1,h2,h3{font-family:Manrope,Inter,sans-serif;color:var(--heading);line-height:1.15;margin:.2em 0 .5em}h1{font-size:clamp(2.2rem,5vw,4rem)}h2{font-size:clamp(1.7rem,3.4vw,2.6rem)}h3{font-size:1.15rem}
a{color:var(--primary)}img{max-width:100%;display:block}.wrap{max-width:1240px;margin:auto;padding:0 22px}.narrow{max-width:820px}.center{text-align:center}
.sr{position:absolute;left:-9999px}.utility{background:var(--primary);color:#e9e2d6;font-size:.85rem;display:flex;justify-content:space-between;gap:16px;padding:7px 22px}
.utility a{color:#fff;margin-left:16px;text-decoration:none}.site-header{position:sticky;top:0;z-index:50;background:rgba(255,255,255,.96);border-bottom:1px solid var(--border);backdrop-filter:blur(10px)}
.header-in{display:flex;align-items:center;gap:26px;min-height:76px}.logo{display:flex;gap:11px;align-items:center;text-decoration:none;color:var(--heading);font-family:Manrope;font-weight:800;line-height:1.05;flex-shrink:0}
.logo-mark{width:44px;height:44px;border-radius:12px;background:var(--primary);color:var(--accent);display:grid;place-items:center;font-size:1.35rem}
.logo-text small{display:block;color:var(--secondary);font-size:.82rem;letter-spacing:.02em}.main-nav{display:flex;gap:4px;margin-left:auto;align-items:center}
.nav-link{padding:10px 11px;text-decoration:none;font-weight:500;color:var(--heading);border-bottom:2px solid transparent;white-space:nowrap}
.nav-link:hover,.nav-link:focus{border-color:var(--secondary)}.nav-item{position:relative}
.dropdown,.mega{position:absolute;top:100%;left:0;background:#fff;border:1px solid var(--border);border-radius:16px;box-shadow:0 24px 60px rgba(34,39,34,.16);padding:18px;opacity:0;visibility:hidden;transform:translateY(8px);transition:.22s;z-index:60}
.dropdown{min-width:270px}.dropdown a,.mega-col a{display:block;padding:6px 8px;text-decoration:none;border-radius:8px;color:var(--body)}
.dropdown a:hover,.mega-col a:hover{background:var(--bg);color:var(--primary)}
.nav-item:hover .dropdown,.nav-item:focus-within .dropdown,.nav-item:hover .mega,.nav-item:focus-within .mega{opacity:1;visibility:visible;transform:none}
.mega{left:50%;transform:translate(-50%,8px);width:min(1020px,94vw);display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.nav-item:hover .mega,.nav-item:focus-within .mega{transform:translate(-50%,0)}
.mega-col img{height:86px;width:100%;object-fit:cover;border-radius:12px}.mega-col h3{margin:10px 8px 4px;font-size:1rem}
.mega-foot{grid-column:1/-1;display:flex;justify-content:space-between;border-top:1px solid var(--border);padding-top:12px}.mega-foot a{font-weight:600;text-decoration:none}
.header-actions{display:flex;gap:10px;align-items:center;margin-left:auto}.main-nav+.header-actions{margin-left:0}
.icon-btn{border:1px solid var(--border);background:#fff;border-radius:50%;width:42px;height:42px;display:grid;place-items:center;text-decoration:none;font-size:1.2rem;cursor:pointer;color:var(--heading)}
.menu-btn{display:none}.btn{display:inline-flex;align-items:center;gap:8px;padding:13px 22px;border-radius:999px;font-weight:600;text-decoration:none;border:1px solid transparent;cursor:pointer;transition:.2s;font-family:Inter}
.btn:hover{transform:translateY(-1px)}.btn-primary{background:var(--primary);color:#fff}.btn-primary:hover{background:#31493d}
.btn-light{background:#fff;color:var(--primary)}.btn-outline-light{border-color:rgba(255,255,255,.8);color:#fff}.btn-sm{padding:10px 16px;white-space:nowrap}
.btn-row{display:flex;gap:12px;flex-wrap:wrap;margin-top:24px}.drawer{position:fixed;inset:0 auto 0 0;width:min(360px,92vw);background:#fff;z-index:80;transform:translateX(-105%);transition:.28s;padding:22px;overflow:auto;box-shadow:0 0 60px rgba(0,0,0,.2)}
.drawer.open{transform:none}.drawer nav{display:grid;gap:6px;margin-top:18px}.drawer nav a{padding:11px 8px;text-decoration:none;font-weight:500;color:var(--heading)}
.drawer details a{display:block;padding-left:18px;font-weight:400}.drawer-close{margin-left:auto}
.hero{position:relative;min-height:86vh;display:flex;align-items:center;color:#fff;overflow:hidden}
.hero-img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;animation:heroZoom 18s ease-in-out infinite alternate}
@keyframes heroZoom{from{transform:scale(1)}to{transform:scale(1.06)}}
.hero-overlay{position:absolute;inset:0;background:linear-gradient(90deg,rgba(28,42,35,.82),rgba(28,42,35,.42) 60%,rgba(28,42,35,.18))}
.hero-in{position:relative;padding:90px 22px;max-width:1240px;width:100%}.hero h1{color:#fff;max-width:760px}.hero p{max-width:640px;font-size:1.12rem;color:#f1ede4}
.eyebrow{text-transform:uppercase;letter-spacing:.16em;font-weight:700;font-size:.78rem;color:var(--accent)}.eyebrow.dark{color:var(--secondary)}
.hero-trust{font-size:.95rem!important;margin-top:20px}.scroll-cue{position:absolute;bottom:22px;left:50%;color:#fff;text-decoration:none;font-size:1.4rem;animation:bob 2s infinite}
@keyframes bob{50%{transform:translateY(6px)}}.section{padding:76px 0}.section.alt{background:#fff}.trust{padding:44px 0}
.grid{display:grid;gap:22px}.grid-4{grid-template-columns:repeat(4,1fr)}.grid-3{grid-template-columns:repeat(3,1fr)}
.trust-item,.info-card{background:#fff;border:1px solid var(--border);border-radius:18px;padding:24px}.trust-item h2{font-size:1.08rem}
.trust-icon{width:46px;height:46px;border-radius:50%;background:#eef0ea;color:var(--primary);display:grid;place-items:center;font-size:1.25rem;margin-bottom:12px}
.sec-head{max-width:760px;margin:0 auto 36px;text-align:center}.card{background:#fff;border:1px solid var(--border);border-radius:20px;overflow:hidden;box-shadow:0 8px 28px rgba(34,39,34,.05);transition:.25s}
.card:hover{transform:translateY(-4px);box-shadow:0 18px 42px rgba(34,39,34,.11)}.card-img{overflow:hidden;display:block}.card-img img{height:210px;width:100%;object-fit:cover;transition:.45s}
.card:hover .card-img img{transform:scale(1.06)}.card-body{padding:20px}.card-body h3 a{text-decoration:none;color:var(--heading)}
.arrow-link{font-weight:600;text-decoration:none}.arrow-link span{display:inline-block;transition:.2s}.arrow-link:hover span{transform:translateX(4px)}
.tag{display:inline-block;background:#f0e7da;color:#7a5a42;border-radius:999px;padding:3px 10px;font-size:.78rem;font-weight:600;margin-bottom:8px}
.meta{font-size:.85rem;color:#7b827b}.meta.light{color:#e8e2d4}.filters{display:flex;gap:9px;flex-wrap:wrap;justify-content:center;margin-bottom:26px}
.filter-btn{border:1px solid var(--border);background:#fff;border-radius:999px;padding:9px 16px;cursor:pointer;font-weight:600;color:var(--heading)}
.filter-btn.active{background:var(--primary);color:#fff}.ba{position:relative;height:230px;overflow:hidden}.ba img{width:100%;height:230px;object-fit:cover}
.ba-before{position:absolute;inset:0;width:50%;overflow:hidden}.ba-before img{width:100vw;max-width:none}
.ba input{position:absolute;inset:auto 12px 12px 12px;width:calc(100% - 24px);accent-color:var(--secondary)}
.ba-tag{position:absolute;top:12px;background:rgba(34,39,34,.72);color:#fff;padding:3px 10px;border-radius:999px;font-size:.78rem}.ba-tag.left{left:12px}.ba-tag.right{right:12px}
.split{display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:center}.split-img img{height:520px;width:100%;object-fit:cover;border-radius:26px}
.link-list{list-style:none;padding:0;display:grid;gap:9px}.link-list a{font-weight:600;text-decoration:none}.link-list a:before{content:"→ ";color:var(--secondary)}
.idea-grid{display:grid;grid-template-columns:repeat(4,1fr);grid-auto-rows:190px;gap:16px}.idea-card{position:relative;border-radius:20px;overflow:hidden;text-decoration:none}
.idea-card.tall{grid-row:span 2}.idea-card img{width:100%;height:100%;object-fit:cover;transition:.45s}.idea-card:hover img{transform:scale(1.06)}
.idea-card span{position:absolute;left:16px;bottom:14px;background:rgba(255,255,255,.94);color:var(--heading);font-weight:700;padding:8px 13px;border-radius:999px}
.cta-band{background-size:cover;background-position:center;color:#fff;padding:84px 0;text-align:center}.cta-band h2{color:#fff}.cta-band .btn-row{justify-content:center}
.newsletter{background:#eef0ea;text-align:center}.inline-form{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin:22px 0 8px}
.inline-form input{flex:1;min-width:240px;max-width:430px;padding:13px 16px;border:1px solid var(--border);border-radius:999px;font:inherit}
.fine{font-size:.86rem;color:#767d76}.form-msg{font-weight:600;color:var(--primary);white-space:pre-wrap;text-align:left}
.page-hero{background-size:cover;background-position:center;color:#fff;padding:82px 0}.page-hero h1{color:#fff}.page-hero p{max-width:720px;color:#f1ede4}
.crumb a{color:var(--accent);text-decoration:none}.two-col{display:grid;grid-template-columns:1fr 360px;gap:44px}.prose h2{margin-top:1.2em}
.side img{height:300px;width:100%;object-fit:cover;border-radius:20px}.side-box{background:#fff;border:1px solid var(--border);border-radius:20px;padding:22px;margin-top:18px}
.faq{background:#fff;border:1px solid var(--border);border-radius:14px;padding:16px 18px;margin:10px 0}.faq summary{font-weight:700;color:var(--heading);cursor:pointer}
.stack-form{display:grid;gap:16px}.stack-form label{display:grid;gap:6px;font-weight:600;color:var(--heading)}
.stack-form input,.stack-form select,.stack-form textarea{padding:12px 14px;border:1px solid var(--border);border-radius:12px;font:inherit;font-weight:400;background:#fff;width:100%}
.stack-form .check{display:flex;gap:10px;font-weight:400}.stack-form .check input{width:auto;margin-top:5px}
.site-footer{background:var(--primary);color:#d9ded6;padding:64px 0 0}.foot-grid{display:grid;grid-template-columns:1.5fr 1fr 1fr 1fr;gap:36px}
.site-footer h3{color:#fff}.site-footer a{display:block;color:#d9ded6;text-decoration:none;padding:4px 0}.site-footer a:hover{color:#fff}
.logo-light{color:#fff}.foot-bottom{display:flex;justify-content:space-between;gap:18px;flex-wrap:wrap;border-top:1px solid rgba(255,255,255,.16);margin-top:42px;padding-top:20px;padding-bottom:20px;font-size:.88rem}
.foot-bottom a{display:inline}.sitemap-list{columns:2}.search-sec{padding-top:56px}.search-results{display:grid;gap:12px;margin-top:24px}
.search-results a{background:#fff;border:1px solid var(--border);border-radius:14px;padding:16px;text-decoration:none}.search-results strong{color:var(--heading);display:block}
#toTop{position:fixed;right:20px;bottom:20px;width:46px;height:46px;border-radius:50%;border:0;background:var(--secondary);color:#fff;font-size:1.2rem;cursor:pointer;opacity:0;visibility:hidden;transition:.25s;z-index:40}
#toTop.show{opacity:1;visibility:visible}.reveal{opacity:0;transform:translateY(18px);transition:.6s}.reveal.in{opacity:1;transform:none}
:focus-visible{outline:3px solid var(--secondary);outline-offset:2px}
@media(max-width:1080px){.main-nav{display:none}.menu-btn{display:grid}.grid-4{grid-template-columns:repeat(2,1fr)}.idea-grid{grid-template-columns:repeat(2,1fr)}}
@media(max-width:760px){.utility .util-right{display:none}.grid-3,.grid-4,.split,.two-col,.foot-grid{grid-template-columns:1fr}
.header-actions .btn{display:none}.hero{min-height:78vh}.split-img img{height:330px}.section{padding:54px 0}.idea-grid{grid-template-columns:1fr;grid-auto-rows:220px}
.sitemap-list{columns:1}.logo-text{font-size:.95rem}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important;scroll-behavior:auto!important}.reveal{opacity:1;transform:none}}
.quick-answer{background:#fff;border:1px solid var(--border);border-left:6px solid var(--secondary);border-radius:16px;padding:22px 24px;margin-bottom:26px}.quick-answer h2{font-size:1.35rem;margin-top:0}
.article-figure{margin:0 0 26px}.article-figure img{width:100%;height:auto;border-radius:18px}.article-figure figcaption{font-size:.86rem;color:#767d76;margin-top:8px}
.toc{background:#fff;border:1px solid var(--border);border-radius:14px;padding:16px 18px;margin:22px 0}.toc summary{font-weight:800;color:var(--heading);cursor:pointer;display:flex;justify-content:space-between;align-items:center;list-style:none}.toc summary::-webkit-details-marker{display:none}.toc .toc-arrow{transition:.2s}.toc[open] .toc-arrow{transform:rotate(180deg)}.toc ul{margin:12px 0 4px;padding-left:20px}.toc li{margin:6px 0}
.prose h2[id]{scroll-margin-top:100px}.table-wrap{overflow-x:auto;margin:18px 0}.prose table{width:100%;border-collapse:collapse;background:#fff;border:1px solid var(--border);border-radius:12px;overflow:hidden}.prose th,.prose td{padding:11px 13px;border-bottom:1px solid var(--border);text-align:left;vertical-align:top}.prose th{background:#eef0ea;color:var(--heading)}
.faq summary{display:flex;justify-content:space-between;gap:14px;list-style:none}.faq summary::-webkit-details-marker{display:none}.faq-icon{font-weight:800;color:var(--secondary);flex-shrink:0}.faq[open] .faq-icon{transform:rotate(45deg)}
"""
JS=r"""
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const drawer=$('#drawer'),menuBtn=$('#menuBtn');
function setDrawer(open){drawer.classList.toggle('open',open);drawer.setAttribute('aria-hidden',!open);menuBtn.setAttribute('aria-expanded',open)}
menuBtn?.addEventListener('click',()=>setDrawer(true));$('#drawerClose')?.addEventListener('click',()=>setDrawer(false));
document.addEventListener('keydown',e=>{if(e.key==='Escape')setDrawer(false)});
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12});
$$('.reveal').forEach(el=>io.observe(el));
$$('.ba input').forEach(r=>{const box=r.closest('.ba'),before=box.querySelector('.ba-before'),img=before.querySelector('img');
function sync(){before.style.width=r.value+'%';img.style.width=box.clientWidth+'px'}r.addEventListener('input',sync);addEventListener('resize',sync);sync()});
$$('.filter-btn').forEach(b=>b.addEventListener('click',()=>{$$('.filter-btn').forEach(x=>x.classList.remove('active'));b.classList.add('active');
$$('#transGrid .card').forEach(c=>c.style.display=(b.dataset.filter==='all'||c.dataset.cat===b.dataset.filter)?'':'none')}));
const toTop=$('#toTop');addEventListener('scroll',()=>toTop.classList.toggle('show',scrollY>600),{passive:true});
toTop?.addEventListener('click',()=>scrollTo({top:0,behavior:'smooth'}));
$$('form[data-form]').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();
if(!f.checkValidity()){f.reportValidity();return}
const data=Object.fromEntries(new FormData(f).entries());const msg=f.parentElement.querySelector('.form-msg')||f.querySelector('.form-msg');
const summary=Object.entries(data).filter(([k])=>k!=='consent').map(([k,v])=>k+': '+v).join('\n');
if(msg)msg.textContent='Thank you. Your '+f.dataset.form+' enquiry is prepared and validated. Copy this summary if you need it:\n'+summary;
f.reset()}));
const sf=$('#searchForm');
if(sf){let idx=[];fetch('/assets/search-index.json').then(r=>r.json()).then(d=>{idx=d;render(new URLSearchParams(location.search).get('q')||'')});
function render(q){const box=$('#searchResults');const hits=idx.filter(x=>(x.title+' '+x.desc+' '+x.section).toLowerCase().includes(q.toLowerCase()));
box.innerHTML=hits.length?hits.map(x=>`<a href="${x.url}"><strong>${x.title}</strong><span>${x.section} · ${x.desc}</span></a>`).join(''):'<p>No matches yet. Try kitchen, bathroom, flooring, windows or roof.</p>'}
sf.addEventListener('submit',e=>{e.preventDefault();render($('#q').value)});$('#q').addEventListener('input',e=>render(e.target.value))}
"""
if __name__=="__main__": main()
