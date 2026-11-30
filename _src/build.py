#!/usr/bin/env python3
"""Builds the static pages of vicedex.org from this one file.

Run from the repo root:  python3 _src/build.py
Shared header, footer, forms and the photo credits live here so every page stays consistent.
GitHub Pages ignores folders that start with an underscore, so this file is never published.
"""
from pathlib import Path
import html

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://vicedex.org"
EMAIL = "vicedexinfo@gmail.com"
YEAR = 2026

# Photos: free-licensed, from Wikimedia Commons. Resized and cropped for the web.
PHOTOS = {
    "ma-hero": dict(src="/assets/img/worcester-three-decker.jpg", w=1600, h=1200,
        alt="A blue-gray three-decker with a front porch on a hillside street in Worcester, Massachusetts",
        place="Worcester, Massachusetts", author="John Phelan", license="CC BY-SA 3.0",
        lic_url="https://creativecommons.org/licenses/by-sa/3.0/",
        file="https://commons.wikimedia.org/wiki/File:Charles_Lundberg_Three_Decker,_Worcester_MA.jpg"),
    "ma-street": dict(src="/assets/img/worcester-street.jpg", w=1600, h=1200,
        alt="A gray three-decker behind a hedge on a Worcester side street",
        place="Three-decker, Worcester MA", author="John Phelan", license="CC BY-SA 3.0",
        lic_url="https://creativecommons.org/licenses/by-sa/3.0/",
        file="https://commons.wikimedia.org/wiki/File:5_Mount_Pleasant_St,_Worcester_MA.jpg"),
    "nj-hero": dict(src="/assets/img/haddon-heights-station.jpg", w=1600, h=1062,
        alt="The brick train station and tree-lined business district on Station Avenue, Haddon Heights, New Jersey",
        place="Station Ave, Haddon Heights NJ", author="Jerrye & Roy Klotz, MD", license="CC BY-SA 3.0",
        lic_url="https://creativecommons.org/licenses/by-sa/3.0/",
        file="https://commons.wikimedia.org/wiki/File:STATION_AVENUE_BUSINESS_DISTRICT,_HADDON_HEIGHTS,_CAMDEN_COUNTY.jpg"),
}

LOGO = ('<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="5" fill="#9a3a22"/>'
        '<path d="M6.5 13.5 16 6l9.5 7.5" fill="none" stroke="#f4efe6" stroke-width="2.2" stroke-linecap="square"/>'
        '<path d="M10.5 14.5 16 25.5l5.5-11" fill="none" stroke="#f4efe6" stroke-width="2.8" stroke-linejoin="miter"/></svg>')

FAVICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="5" fill="#9a3a22"/>'
           '<path d="M6.5 13.5 16 6l9.5 7.5" fill="none" stroke="#f4efe6" stroke-width="2.4" stroke-linecap="square"/>'
           '<path d="M10.5 14.5 16 25.5l5.5-11" fill="none" stroke="#f4efe6" stroke-width="3" stroke-linejoin="miter"/></svg>')

NAV = [("/camden-nj/", "Sell in NJ"), ("/worcester-ma/", "Sell in MA"), ("/how-we-buy/", "How we buy"), ("/buyers/", "Investors")]

FONTS = ("https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,300..700;1,6..72,300..600"
         "&family=Public+Sans:wght@400..700&family=IBM+Plex+Mono:wght@400;500&display=swap")


def photo(key, cls="", eager=False, caption=True, sizes="100vw"):
    p = PHOTOS[key]
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    cap = ""
    if caption:
        cap = (f'<figcaption><span>{html.escape(p["place"])}</span>'
               f'<span>Photo: <a href="{p["file"]}" rel="noopener">{html.escape(p["author"])}</a>, '
               f'<a href="{p["lic_url"]}" rel="noopener license">{p["license"]}</a></span></figcaption>')
    return (f'<figure class="photo {cls}"><img src="{p["src"]}" width="{p["w"]}" height="{p["h"]}" '
            f'alt="{html.escape(p["alt"])}" {load} decoding="async" sizes="{sizes}">{cap}</figure>')


def credit_text(key):
    p = PHOTOS[key]
    return f'Photo: {html.escape(p["place"])}, {html.escape(p["author"])}, {p["license"]}. <span style="text-decoration:underline">Credits</span>'.replace('<span style="text-decoration:underline">Credits</span>', 'Full credits on the privacy page.')


def credit_line(key):
    p = PHOTOS[key]
    return (f'Photo: {html.escape(p["place"])} by <a href="{p["file"]}" rel="noopener">{html.escape(p["author"])}</a>, '
            f'<a href="{p["lic_url"]}" rel="noopener license">{p["license"]}</a>')


def page(path, title, desc, body, current=None, og_image="ma-hero", cta=("/#start", "Get an offer")):
    url = SITE + path
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h == current else ""}>{t}</a>' for h, t in NAV)
    menu = "".join(f'<a href="{h}">{t}</a>' for h, t in [("/", "Home")] + NAV + [("/privacy/", "Privacy & texting")])
    og = SITE + PHOTOS[og_image]["src"]
    doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="upgrade-insecure-requests">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#f4efe6">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Vicedex Properties">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS.replace('&', '&amp;')}">
<link rel="stylesheet" href="/assets/site.css?v=2">
<script>document.documentElement.classList.add('js');setTimeout(function(){{document.querySelectorAll('.rv').forEach(function(e){{e.classList.add('in')}})}},2500)</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap">
  <a class="brand" href="/" aria-label="Vicedex Properties home">{LOGO}<span>Vicedex <small>Properties</small></span></a>
  <nav class="nav" aria-label="Main">{nav}</nav>
  <a class="btn brick" href="{cta[0]}">{cta[1]}</a>
  <details class="menu"><summary aria-label="Menu"><span></span></summary><nav class="menu-panel" aria-label="Mobile">{menu}</nav></details>
</div></header>
<main id="main">
{body}
</main>
<footer class="site-footer"><div class="wrap">
  <div class="f-grid">
    <div class="about"><div class="f-brand">{LOGO}Vicedex Properties</div>
      <p>A small, local real estate investment company buying 1 to 4 family homes as-is in Camden County, New Jersey and Worcester County, Massachusetts.</p>
      <p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
    <div><h4>Sellers</h4><ul><li><a href="/camden-nj/">Camden County, NJ</a></li><li><a href="/worcester-ma/">Worcester County, MA</a></li><li><a href="/how-we-buy/">How we buy</a></li></ul></div>
    <div><h4>Investors</h4><ul><li><a href="/buyers/">Join the buyers list</a></li><li><a href="/how-we-buy/#assignment">Assignment, explained</a></li></ul></div>
    <div><h4>Company</h4><ul><li><a href="/privacy/">Privacy &amp; texting</a></li><li><a href="/privacy/#credits">Photo credits</a></li><li><a href="mailto:{EMAIL}">Contact</a></li></ul></div>
  </div>
  <div class="legal">
    <p>We are real estate investors, not licensed real estate agents or brokers, and we do not represent buyers or sellers. We may buy a property ourselves or assign our purchase contract to another investor for a fee, which is always disclosed in writing. Nothing on this site is an offer until a written contract is signed.</p>
    <p>&copy; {YEAR} Vicedex Properties. We never cold call, robocall or send unsolicited texts.</p>
  </div>
  <div class="wordmark" aria-hidden="true">Vicedex<em>.</em></div>
</div></footer>
<script src="/assets/site.js?v=2" defer></script>
</body>
</html>
"""
    out = ROOT / path.strip("/") / "index.html" if path != "/" else ROOT / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc)
    print("wrote", out.relative_to(ROOT))


# ---------- shared sections ----------

def steps(closing):
    return f"""<div class="steps rv">
  <div class="step"><div class="n">01</div><h3>Tell us about the house</h3><p>Use the form or email us. A short conversation about the condition, what you owe and when you'd like to move.</p></div>
  <div class="step"><div class="n">02</div><h3>Get a written offer</h3><p>One walkthrough at a time that suits you. Then a cash offer in writing, with the numbers behind it.</p></div>
  <div class="step"><div class="n">03</div><h3>Close on your date</h3><p>{closing} Take what you want from the house and leave the rest.</p></div>
</div>"""


def math_section(num):
    return f"""<section class="sec wrap" id="math">
  <div class="sec-head"><div class="num"><b>{num}</b>Our math</div>
    <div class="body"><h2>We show you <em>how we got</em> to the number.</h2>
    <p>Most cash buyers hand you a figure and a deadline. We hand you the sheet. If you think a line is wrong, tell us. If listing with an agent would get you more, we'll say so.</p></div></div>
  <div class="math">
    <div class="sheet rv" role="figure" aria-label="Example offer sheet">
      <div class="top"><span>Offer worksheet</span><span>Example only</span></div>
      <h3>A sample two-family</h3>
      <p class="sub">Illustrative numbers, not a real property or a quote.</p>
      <div class="stamp">Sample<br>not an offer</div>
      <table>
        <tr><td>Value after repairs (from recent sales)</td><td>$300,000</td></tr>
        <tr class="minus"><td>Repairs, from the walkthrough</td><td>&minus; $55,000</td></tr>
        <tr class="minus"><td>Buying, holding and resale costs</td><td>&minus; $36,000</td></tr>
        <tr class="minus"><td>Investor margin for the risk</td><td>&minus; $34,000</td></tr>
        <tr class="total"><td>Cash offer, as-is</td><td>$175,000</td></tr>
      </table>
      <p class="foot">You pay no commission. Your mortgage, liens and any back taxes are paid from the price at closing by the attorney or title company.</p>
    </div>
    <div>
      <p class="lede" style="margin-top:0">An as-is cash offer is lower than a fully repaired retail sale. In exchange you skip repairs, showings, commissions and months of waiting. Whether that trade is worth it is your call, and you can only make it if you can see the math.</p>
      <ul class="ticks">
        <li><span>A.</span>Recent sales near you, which you can check</li>
        <li><span>B.</span>A line-by-line repair estimate from the walkthrough</li>
        <li><span>C.</span>Our costs, stated plainly</li>
        <li><span>D.</span>No fees and no obligation if you say no</li>
      </ul>
    </div>
  </div>
</section>"""


def compare(num, closing_where):
    return f"""<section class="sec wrap">
  <div class="sec-head"><div class="num"><b>{num}</b>Your options</div>
    <div class="body"><h2>Selling to us, or <em>listing</em> with an agent.</h2>
    <p>Listing usually gets a higher price when a house shows well. Selling as-is makes sense when it doesn't, or when time and hassle matter more.</p></div></div>
  <div class="compare-wrap rv"><table class="compare">
    <thead><tr><th scope="col"><span class="sr">Item</span></th><th scope="col" class="us">Vicedex</th><th scope="col">Listing with an agent</th></tr></thead>
    <tbody>
      <tr><th scope="row">Repairs and cleaning</th><td class="us">None. Sell it as it is.</td><td>Usually expected</td></tr>
      <tr><th scope="row">Commission</th><td class="us">None</td><td>Often 5 to 6%</td></tr>
      <tr><th scope="row">Showings</th><td class="us">One walkthrough</td><td>Many, plus open houses</td></tr>
      <tr><th scope="row">Timeline</th><td class="us">2 to 6 weeks, your choice</td><td>Often 2 to 4 months</td></tr>
      <tr><th scope="row">Closing</th><td class="us">{closing_where}</td><td>Attorney or title company</td></tr>
      <tr><th scope="row">Price</th><td class="us">Below retail, as-is, cash</td><td>Usually higher if the house shows well</td></tr>
    </tbody></table></div>
</section>"""


def promise(state):
    review = {
        "nj": "<li><span><b>Attorney review.</b> New Jersey's 3-business-day attorney review period applies to the contract.</span></li>",
        "ma": "<li><span><b>Inspection period.</b> Your own attorney can review the Purchase and Sale Agreement before you're bound.</span></li>",
        "both": "<li><span><b>State protections.</b> In New Jersey, a 3-business-day attorney review. In Massachusetts, an inspection period and your attorney's review of the P&amp;S.</span></li>",
    }[state]
    return f"""<section class="band" id="promise"><div class="wrap promise">
  <div>
    <p class="kicker">How we buy, in plain words</p>
    <h2 style="margin-top:22px">We're investors, <em>not agents.</em> Here's what that means for you.</h2>
    <p class="lede" style="color:var(--on-slate-soft)">We don't represent you. When you sign with us, we may buy the house ourselves, or <strong>assign our contract to another investor for a fee</strong>. That fee is paid by the other investor and never comes out of your price. You'll see it on the closing statement.</p>
    <div class="ctas"><a class="btn light" href="/how-we-buy/">Read exactly how we buy <span class="arr">&rarr;</span></a></div>
  </div>
  <div class="doc rv">
    <div class="label">Your protections, in writing</div>
    <h3>What you get before you sign</h3>
    <ol>
      <li><span><b>A one-page wholesale disclosure</b> explaining assignment, signed with the contract.</span></li>
      <li><span><b>30 days to cancel</b> for any reason, with any money you paid refunded.</span></li>
      {review}
      <li><span><b>Deposits held by the closing attorney or title company,</b> never by us.</span></li>
      <li><span><b>Room to check us.</b> Get an appraisal or talk to an agent or lawyer any time.</span></li>
    </ol>
    <div class="sig"><span>Vicedex Properties</span><span>No pressure. Say no any time.</span></div>
  </div>
</div></section>"""


def faq(num, items):
    rows = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items)
    return f"""<section class="sec wrap" id="faq">
  <div class="sec-head"><div class="num"><b>{num}</b>Questions</div><div class="body"><h2>Straight answers.</h2></div></div>
  <div class="faq">{rows}</div>
</section>"""


def seller_form(state):
    town_ph = "123 Main St, Camden NJ" if state == "nj" else "123 Main St, Worcester MA"
    sits = ["Inherited or estate", "Needs major repairs", "Tired landlord or tenant issues", "Divorce or relocating"]
    if state == "ma":
        sits.insert(1, "Behind on payments")
    sits.append("Something else")
    opts = "".join(f"<option>{s}</option>" for s in sits)
    return f"""<form class="form" id="start" data-form="seller" autocomplete="on">
  <div class="label"><span>Free, no obligation</span><span>About 1 minute</span></div>
  <h2>Get your written cash offer</h2>
  <p>We reply within one business day. We only contact you about this property.</p>
  <div class="field"><label for="{state}-addr">Property address</label><input id="{state}-addr" name="address" required placeholder="{town_ph}" autocomplete="street-address"></div>
  <div class="field"><label for="{state}-name">Your name</label><input id="{state}-name" name="name" required autocomplete="name"></div>
  <div class="row2">
    <div class="field"><label for="{state}-phone">Phone</label><input id="{state}-phone" name="phone" type="tel" required autocomplete="tel"></div>
    <div class="field"><label for="{state}-email">Email <i>(optional)</i></label><input id="{state}-email" name="email" type="email" autocomplete="email"></div>
  </div>
  <div class="field"><label for="{state}-sit">What's going on?</label><select id="{state}-sit" name="situation">{opts}</select></div>
  <div class="field"><label for="{state}-when">When would you like to sell?</label><select id="{state}-when" name="timeline"><option>As soon as possible</option><option>1 to 3 months</option><option>3 to 6 months</option><option>Just exploring</option></select></div>
  <div class="consent"><input type="checkbox" id="{state}-sms" name="sms_consent" value="yes">
    <label for="{state}-sms">Yes, Vicedex Properties may text me about my property at this number. Msg &amp; data rates may apply. Reply STOP to opt out. Not required to get an offer.</label></div>
  <button class="btn" type="submit">Get my offer <span class="arr">&rarr;</span></button>
  <p class="after">We never sell your information. <a href="/privacy/">Privacy &amp; texting policy</a></p>
  <div class="ok" role="status" data-mail="Your email app should open with your details filled in. Press <b>Send</b> and we'll reply within one business day. If nothing opened, email us at <a href=&quot;mailto:{EMAIL}&quot;>{EMAIL}</a>.">Thanks. We'll reach out within one business day.</div>
</form>"""


# ---------- pages ----------

def home():
    body = f"""<section class="hero wrap">
  <div class="meta">
    <div>Vicedex Properties<span>Local home buyers</span></div>
    <div>New Jersey<span>Camden County</span></div>
    <div>Massachusetts<span>Worcester County</span></div>
    <div>How we work<span>Cash, as-is, in writing</span></div>
  </div>
  <div class="hero-grid">
    <div>
      <h1>Sell the house <em>as it is,</em> on your timeline.</h1>
      <p class="lede">We buy 1 to 4 family homes for cash in South Jersey and Central Massachusetts. No repairs, no showings, no commission. You get a written offer, you see our math, and you choose the closing date.</p>
      <div class="ctas" id="start">
        <a class="btn brick" href="/camden-nj/#start">Camden County, NJ <span class="arr">&rarr;</span></a>
        <a class="btn ghost" href="/worcester-ma/#start">Worcester County, MA <span class="arr">&rarr;</span></a>
      </div>
      <p class="small" style="margin-top:16px">Free and no obligation. We reply within one business day.</p>
    </div>
    {photo("ma-hero", "hero-photo", eager=True, sizes="(min-width:960px) 560px, 100vw").replace('<figcaption>', '<div class="tag">The kind of house we buy<b>Older, lived-in, as-is</b></div><figcaption>')}
  </div>
</section>

<section class="sec wrap">
  <div class="sec-head"><div class="num"><b>01</b>Where we buy</div>
    <div class="body"><h2>Two markets we know <em>street by street.</em></h2>
    <p>We stay small and local on purpose. Each market has its own page, its own closing process and its own offer form.</p></div></div>
  <div class="markets">
    <a class="market rv" href="/camden-nj/">
      <div class="img">{photo("nj-hero", caption=False, sizes="(min-width:820px) 50vw, 100vw")}</div>
      <div class="txt"><span class="label">New Jersey</span><h3>Camden County</h3>
        <p>Camden, Cherry Hill, Pennsauken, Collingswood, Gloucester City, Lindenwold and nearby. Closings at a New Jersey attorney or title company.</p>
        <div class="go">Sell a house in NJ<span>&rarr;</span></div></div>
      <div class="credit">{credit_text("nj-hero")}</div>
    </a>
    <a class="market rv" href="/worcester-ma/">
      <div class="img">{photo("ma-street", caption=False, sizes="(min-width:820px) 50vw, 100vw")}</div>
      <div class="txt"><span class="label">Massachusetts</span><h3>Worcester County</h3>
        <p>Worcester, Shrewsbury, Auburn, Leicester, Millbury, Webster and nearby. Closings at a Massachusetts real estate attorney.</p>
        <div class="go">Sell a house in MA<span>&rarr;</span></div></div>
      <div class="credit">{credit_text("ma-street")}</div>
    </a>
  </div>
</section>

<section class="sec wrap">
  <div class="sec-head"><div class="num"><b>02</b>How it works</div>
    <div class="body"><h2>Three steps. <em>No surprises.</em></h2></div></div>
  {steps("Sign, then close at a licensed attorney or title office on the date you pick.")}
</section>

{math_section("03")}

<section class="sec wrap">
  <div class="sec-head"><div class="num"><b>04</b>Who we help</div>
    <div class="body"><h2>When a regular listing <em>doesn't fit.</em></h2></div></div>
  <div class="sits rv">
    <div class="sit"><span class="label">Inherited</span><h3>An estate to settle</h3><p>A parent's house full of belongings, maybe out of state. We work with your attorney and handle the cleanout.</p></div>
    <div class="sit"><span class="label">Condition</span><h3>Big repairs ahead</h3><p>Roof, foundation, old systems, code issues. We price the work in, so you don't have to do it.</p></div>
    <div class="sit"><span class="label">Rentals</span><h3>Tired of landlording</h3><p>Tenants in place or a unit that's been empty. We can buy occupied two- to four-families.</p></div>
    <div class="sit"><span class="label">Timing</span><h3>Life is moving</h3><p>A divorce, a job, a move closer to family. You pick a date that works and we close on it.</p></div>
  </div>
</section>

{compare("05", "Licensed attorney or title company")}

{promise("both")}

{faq("06", [
    ("Do I need to clean out the house?", "No. Take what you want and leave the rest. We handle it after closing."),
    ("What if I owe back taxes or have liens?", "They're paid from the sale price at closing by the attorney or title company, so you don't need cash up front."),
    ("Will you pay full market value?", "No investor can. We buy as-is and pay the closing costs, so our offer is lower than a fully repaired retail sale. We show you the math and you decide."),
    ("Is there a fee or obligation?", "No. The offer is free and you can say no at any point before closing, including within 30 days of signing."),
    ("Do you cold call or text people?", "No. We don't cold call, robocall or send unsolicited texts. We only text you if you check the box on our form or text us first."),
    ("Are you a real company?", "Yes. Vicedex Properties is a small New Jersey business. You can meet us at the property, and every closing runs through a licensed attorney or title company, never through us."),
])}

<section class="final wrap">
  <p class="kicker" style="justify-content:center">Ready when you are</p>
  <p class="big">See what your house <em>is worth</em> to us.</p>
  <div class="ctas"><a class="btn brick" href="/camden-nj/#start">Camden County, NJ <span class="arr">&rarr;</span></a><a class="btn ghost" href="/worcester-ma/#start">Worcester County, MA <span class="arr">&rarr;</span></a></div>
  <p class="small">Prefer email? <a href="mailto:{EMAIL}">{EMAIL}</a></p>
</section>"""
    page("/", "Vicedex Properties | We Buy Houses As-Is in Camden County NJ & Worcester MA",
         "Vicedex Properties buys 1-4 family houses as-is for cash in Camden County, NJ and Worcester County, MA. No repairs, no commissions, a written offer with the math shown, and you pick the closing date.",
         body, current=None, cta=("/#start", "Get an offer"))


def seller(state):
    if state == "nj":
        path, county, st = "/camden-nj/", "Camden County", "New Jersey"
        towns = ["Camden", "Cherry Hill", "Pennsauken", "Collingswood", "Gloucester City", "Haddon Twp", "Haddon Heights", "Audubon", "Bellmawr", "Lindenwold", "Sicklerville", "Voorhees"]
        closing = "a New Jersey attorney or title company"
        h1 = "Sell your Camden County house <em>as-is.</em>"
        lede = "Inherited a house, tired of tenants, or just don't want to fix it up? Get a fair written cash offer with the math shown. No repairs, no cleaning, no commission."
        img = "nj-hero"
        faqs = [
            ("Do I need to clean out the house?", "No. Take what you want and leave the rest. We handle it after closing."),
            ("What if I owe back taxes or have liens?", "They're paid from the sale price at closing by the attorney or title company."),
            ("How does attorney review work?", "New Jersey contracts include a 3-business-day attorney review period. Your attorney can review or cancel during that time, and you also have our 30-day right to cancel."),
            ("Will you pay full market value?", "No investor can. We buy as-is and pay the closing costs, so our offer is lower than a fully repaired retail sale. We show you the math and you decide."),
            ("Are you a real company?", "Yes. Vicedex Properties is a small New Jersey business. You can meet us at the property, and every closing goes through a licensed New Jersey attorney or title company."),
        ]
        title = "Sell Your Camden County, NJ House As-Is for Cash | Vicedex Properties"
        desc = "Sell your house in Camden County, NJ as-is for cash. No repairs, no commissions, a written offer with the math shown, and you choose the closing date. Closings at a NJ attorney or title company."
        extra = ""
    else:
        path, county, st = "/worcester-ma/", "Worcester County", "Massachusetts"
        towns = ["Worcester", "Shrewsbury", "Auburn", "Leicester", "Millbury", "Webster", "Oxford", "Spencer", "Holden", "Fitchburg", "Leominster", "Gardner"]
        closing = "a Massachusetts real estate attorney"
        h1 = "Sell your Worcester house <em>as-is.</em>"
        lede = "Inherited a three-decker, tired of tenants, behind on payments, or just don't want to fix it up? Get a fair written cash offer with the math shown. No repairs, no cleaning, no commission."
        img = "ma-street"
        faqs = [
            ("Do I need to clean out the house?", "No. Take what you want and leave the rest. We handle it after closing."),
            ("What if I owe back taxes or have liens?", "They're paid from the sale price at closing by the closing attorney."),
            ("I'm behind on my mortgage. Can you help?", "We can make an offer to buy the house outright: a clean sale where you're paid at closing and move on. We don't do leasebacks, buy-back options or anything that promises to stop a foreclosure, and we never charge upfront fees. Before deciding anything, a free HUD-approved housing counselor can walk you through every option: 1-800-569-4287."),
            ("How does closing work in Massachusetts?", "We sign an Offer to Purchase, then a Purchase and Sale Agreement drafted by attorneys, with an inspection period. Closing happens at a Massachusetts real estate attorney's office on the date you pick."),
            ("Will you pay full market value?", "No investor can. We buy as-is and pay the closing costs, so our offer is lower than a fully repaired retail sale. We show you the math and you decide."),
            ("Do you buy multi-families with tenants?", "Yes. We buy occupied two- and three-families. Tenants stay protected under their leases and Massachusetts law."),
        ]
        title = "Sell Your Worcester, MA House As-Is for Cash | Vicedex Properties"
        desc = "Sell your house in Worcester County, MA as-is for cash. No repairs, no commissions, a written offer with the math shown, and you choose the closing date. Closings at a Massachusetts real estate attorney."
        extra = ""
    chips = "".join(f"<span>{t}</span>" for t in towns)
    body = f"""<section class="wrap">
  <div class="lp">
    <div>
      <p class="kicker">{county}, {st}</p>
      <h1>{h1}</h1>
      <p class="lede">{lede}</p>
      <ul class="checks">
        <li>Any condition. Cleanouts, code issues and back taxes are handled at closing.</li>
        <li>You pick the closing date, as soon as 2 to 3 weeks or later.</li>
        <li>Closing at {closing}.</li>
        <li>Everything in writing, with a 30-day right to cancel.</li>
      </ul>
    </div>
    {seller_form(state)}
    <div class="lp-more">
      <div class="towns"><span class="label">Towns we buy in</span><div class="chips">{chips}<span>and nearby</span></div></div>
      {photo(img, "lp-photo", sizes="(min-width:1000px) 640px, 100vw")}
    </div>
  </div>
</section>

<section class="sec wrap">
  <div class="sec-head"><div class="num"><b>01</b>How it works</div>
    <div class="body"><h2>Three steps. <em>No surprises.</em></h2></div></div>
  {steps("Sign, then close at " + closing + " on the date you pick.")}
</section>

{math_section("02")}

{compare("03", closing[0].upper() + closing[1:])}

{promise(state)}

{faq("04", faqs)}
{extra}
<section class="final wrap">
  <p class="kicker" style="justify-content:center">{county}</p>
  <p class="big">Get your offer, <em>then decide.</em></p>
  <div class="ctas"><a class="btn brick" href="#start">Start my offer <span class="arr">&uarr;</span></a></div>
  <p class="small">Investors buying in {county}? <a href="/buyers/">Join our buyers list</a>.</p>
</section>"""
    page(path, title, desc, body, current=path, og_image=img, cta=("#start", "Get my offer"))


def how_we_buy():
    body = """<section class="page-head wrap">
  <p class="kicker">How we buy</p>
  <h1>Everything in writing, <em>explained up front.</em></h1>
  <p class="lede">Here is exactly who we are, how our contracts work, and what protects you. If anything here is unclear, ask us before you sign anything.</p>
  <div class="prose-grid">
    <nav class="toc" aria-label="On this page"><a href="#who">Who we are</a><a href="#assignment">Assignment of contract</a><a href="#protections">Your protections</a><a href="#nj-ma">New Jersey and Massachusetts</a><a href="#dont">What we don't do</a><a href="#contact">Questions</a></nav>
    <article class="prose">
      <h2 id="who">Who we are</h2>
      <p>Vicedex Properties is a small real estate investment business. We are not licensed real estate agents or brokers, and we never represent sellers or buyers. We act only for ourselves, as the buyer named in our contract.</p>
      <h2 id="assignment">What "assignment of contract" means</h2>
      <p>When you sign a purchase agreement with us, we may close on the house ourselves, or we may assign (transfer) our contract to another investor for a fee.</p>
      <div class="callout"><p><strong>The assignment fee is paid by the other investor, never by you.</strong> It appears on the closing statement. Your price and terms do not change.</p><p>You'll get a one-page written wholesale disclosure explaining this, signed before or with the contract.</p></div>
      <h2 id="protections">Your protections</h2>
      <ul>
        <li>A one-page written wholesale disclosure, signed before or with the contract.</li>
        <li>The right to cancel for any reason within 30 days of signing (or before closing, whichever comes first), with any money you paid refunded within 10 business days.</li>
        <li>Earnest money is held by the closing attorney or title company, never by us.</li>
        <li>You may get an appraisal or talk to an agent or lawyer at any time. If listing with an agent would get you more, we'll tell you.</li>
      </ul>
      <h2 id="nj-ma">New Jersey and Massachusetts</h2>
      <p><strong>New Jersey:</strong> contracts include a 3-business-day attorney review period, and closings take place at a New Jersey attorney's or title company's office.</p>
      <p><strong>Massachusetts:</strong> we sign an Offer to Purchase with an inspection period, then a Purchase and Sale Agreement that your own attorney may review. Closings take place at a Massachusetts real estate attorney's office. When we buy, we buy outright: a clean sale with no leaseback, no buy-back option and no upfront fees.</p>
      <h2 id="dont">What we don't do</h2>
      <ul>
        <li>No cold calls, no robocalls, no unsolicited texts.</li>
        <li>No "foreclosure rescue" deals. We never lease a house back to an owner in foreclosure or promise to stop a foreclosure. If you're behind on payments, a free HUD-approved housing counselor can help: <a href="tel:18005694287">1-800-569-4287</a>.</li>
        <li>No pressure. Our offer is in writing and you can say no.</li>
      </ul>
      <h2 id="contact">Questions</h2>
      <p>Email <a href="mailto:vicedexinfo@gmail.com">vicedexinfo@gmail.com</a>. We're glad to walk you or your attorney through any document before you sign.</p>
      <div class="ctas"><a class="btn brick" href="/camden-nj/#start">Offer in Camden County, NJ <span class="arr">&rarr;</span></a><a class="btn ghost" href="/worcester-ma/#start">Offer in Worcester County, MA <span class="arr">&rarr;</span></a></div>
    </article>
  </div>
</section>"""
    page("/how-we-buy/", "How We Buy Houses | Vicedex Properties",
         "How Vicedex Properties buys houses: who we are, what assignment of contract means, your 30-day right to cancel, and state-specific protections in New Jersey and Massachusetts.",
         body, current="/how-we-buy/")


def buyers():
    body = f"""<section class="dark-hero"><div class="wrap lp" style="padding-top:0">
  <div>
    <p class="kicker">For investors</p>
    <h1>Off-market deals, <em>with the numbers shown.</em></h1>
    <p class="lede">We send a small number of assignable contracts each month in Camden County, NJ and Worcester County, MA. Each one comes with the address, our comps, a repair estimate and one walkthrough time. Tell us your buy box and you'll only hear about deals that fit.</p>
    <ul class="checks">
      <li>Contracts with a signed seller disclosure and clean attorney closings</li>
      <li>As-is pricing with our comps and repair estimate shown</li>
      <li>Buyers whose buy box matches see each deal first</li>
    </ul>
    <p class="small" style="margin-top:22px;color:var(--on-slate-soft)">We market our contract position, not the property. Always do your own due diligence.</p>
  </div>
  <form class="form" id="start" data-form="buyer">
    <div class="label"><span>Free</span><span>Unsubscribe any time</span></div>
    <h2>Join the buyers list</h2>
    <p>One email per deal. Nothing else.</p>
    <div class="field"><label for="b-name">Name or company</label><input id="b-name" name="name" required autocomplete="organization"></div>
    <div class="field"><label for="b-email">Email</label><input id="b-email" name="email" type="email" required autocomplete="email"></div>
    <div class="field"><label for="b-mk">Markets</label><select id="b-mk" name="markets"><option>Camden County, NJ</option><option>Worcester County, MA</option><option>Both</option></select></div>
    <div class="field"><label for="b-towns">Towns you buy in</label><input id="b-towns" name="towns" placeholder="e.g. Camden, Pennsauken"></div>
    <div class="row2">
      <div class="field"><label for="b-price">Price range</label><input id="b-price" name="price_range" placeholder="e.g. $60k to $180k"></div>
      <div class="field"><label for="b-type">Property type</label><select id="b-type" name="types"><option>Single family</option><option>2 to 4 units</option><option>Both</option></select></div>
    </div>
    <div class="field"><label for="b-fund">How do you buy?</label><select id="b-fund" name="funding"><option>Cash</option><option>Hard money</option><option>Private money</option></select></div>
    <button class="btn" type="submit">Join the list <span class="arr">&rarr;</span></button>
    <p class="after"><a href="/privacy/">Privacy policy</a></p>
    <div class="ok" role="status" data-mail="Your email app should open with your buy box filled in. Press <b>Send</b> and you're on the list.">Thanks. You're on the list.</div>
  </form>
</div></section>

<section class="sec wrap">
  <div class="sec-head"><div class="num"><b>01</b>What you'll get</div>
    <div class="body"><h2>Every deal email, <em>the same format.</em></h2>
    <p>So you can say yes or no in two minutes.</p></div></div>
  <div class="math">
    <div class="sheet rv" role="figure" aria-label="Example deal sheet">
      <div class="top"><span>Deal sheet</span><span>Example format</span></div>
      <h3>Two-family, Worcester MA</h3>
      <p class="sub">Format sample. Not a live deal.</p>
      <div class="stamp">Sample<br>format</div>
      <table>
        <tr><td>Contract price</td><td>$___,___</td></tr>
        <tr><td>Assignment fee</td><td>$__,___</td></tr>
        <tr><td>Our repair estimate</td><td>$__,___</td></tr>
        <tr><td>Comps (3, within 0.5 mi, 6 mo)</td><td>attached</td></tr>
        <tr><td>Occupancy</td><td>stated</td></tr>
        <tr class="total"><td>Walkthrough</td><td>1 time slot</td></tr>
      </table>
      <p class="foot">Earnest money goes to the closing attorney. Close at the seller's attorney or title company.</p>
    </div>
    <div>
      <p class="lede" style="margin-top:0">We buy from sellers who reach out to us, and every seller gets a written disclosure that we may assign. That keeps contracts clean and closings uneventful.</p>
      <ul class="ticks">
        <li><span>A.</span>Camden County, NJ and Worcester County, MA</li>
        <li><span>B.</span>1 to 4 family, mostly older housing stock</li>
        <li><span>C.</span>Seller has signed our wholesale disclosure</li>
        <li><span>D.</span>Closings handled by licensed attorneys or title</li>
      </ul>
    </div>
  </div>
</section>"""
    page("/buyers/", "Investor Buyers List | Vicedex Properties",
         "Join the Vicedex Properties buyers list for off-market assignable contracts in Camden County, NJ and Worcester County, MA, with comps and repair estimates shown.",
         body, current="/buyers/", og_image="ma-street", cta=("#start", "Join the list"))


def privacy():
    credits = "".join(f"<li>{credit_line(k)}. Cropped and resized.</li>" for k in PHOTOS)
    body = f"""<section class="page-head wrap">
  <p class="kicker">Last updated November 30, 2026</p>
  <h1>Privacy &amp; <em>texting policy.</em></h1>
  <p class="lede">Short version: we only use what you give us to talk to you about your property or deal. We never sell it.</p>
  <div class="prose-grid">
    <nav class="toc" aria-label="On this page"><a href="#collect">What we collect</a><a href="#never">What we never do</a><a href="#sms">Text messages</a><a href="#email">Email</a><a href="#credits">Photo credits</a><a href="#contact">Contact</a></nav>
    <article class="prose">
      <h2 id="collect">What we collect</h2>
      <p>Only what you give us on our forms or by email: your name, contact details, property address and details about your situation or buying criteria. We use it only to respond to you about that property or deal.</p>
      <h2 id="never">What we never do</h2>
      <p>We never sell or rent your information. We share it only with the closing attorney or title company for a transaction you agree to.</p>
      <h2 id="sms">Text messages</h2>
      <p>We text you only if you check the consent box on our form or text us first. Consent is not required to get an offer. Message frequency varies; message and data rates may apply. Reply STOP to opt out at any time, or HELP for help. We send texts only between 9 AM and 8 PM your local time.</p>
      <h2 id="email">Email</h2>
      <p>Every email list we run has a one-step unsubscribe. Reply REMOVE or "unsubscribe" and we'll stop within 10 days.</p>
      <h2 id="credits">Photo credits</h2>
      <p>Photos on this site are from Wikimedia Commons and are used under their Creative Commons licenses. They show the neighborhoods we buy in, not properties we own or have bought.</p>
      <ul>{credits}</ul>
      <h2 id="contact">Contact</h2>
      <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
    </article>
  </div>
</section>"""
    page("/privacy/", "Privacy & Texting Policy | Vicedex Properties",
         "How Vicedex Properties uses your information, our text message consent and opt-out policy, and photo credits.",
         body, current="/privacy/")


if __name__ == "__main__":
    (ROOT / "assets").mkdir(exist_ok=True)
    (ROOT / "assets" / "favicon.svg").write_text(FAVICON)
    home(); seller("nj"); seller("ma"); how_we_buy(); buyers(); privacy()
