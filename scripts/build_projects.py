"""Write a page for every project (projects/<id>.html) and the full list (more.html).

The front page (index.html) is written by hand; it links to these pages.
Edit a project's words below, then run from the repository root:

    python3 scripts/build_projects.py

Text fields are HTML. A word wrapped in <a class="term" href="#g-...">
gets its explanation from GLOSSARY at the bottom of the page it lands on.
"""

from html import escape
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://mdsherinoff.github.io/"

# Order matters: the main projects first (as on the front page), then the smaller ones.
PROJECTS = [
    {
        "id": "openministry", "name": "openMinistry", "kicker": "Cover story", "meta": "Founder · static demo",
        "title": "A public record of what Kerala's ministers say",
        "summary": "600+ checked statements from 140 public representatives, searchable and open to everyone.",
        "problem": ["Nobody was keeping track of what politicians said in public. If you wanted to know what a Kerala minister or MLA had said about something, there was no trustworthy place to look it up."],
        "did": [
            "Before any code, the question was what should count. A statement had to be a direct quote, dated, sourced and tied to one person, and nothing could go public until a person had checked it.",
            'From there the process was clear: the system reads Kerala\'s newspapers, an <a class="term" href="#g-ai">AI model</a> picks out what each minister or MLA said, and a moderator approves or rejects it before it reaches the site. Approved statements go to a searchable website and an open <a class="term" href="#g-api">API</a>, so journalists and researchers can reuse the data. I designed and built all of it, from the review workflow to the servers.',
        ],
        "outcome": ["More than 600 checked statements from 140 public representatives, searchable and open to everyone. The full platform is offline for now because hosting costs money, but a static demo with a sample of the archive is still up."],
        "stack": ["python", "nextjs", "postgresql", "docker"],
        "demo": {"src": "https://www.openministry.live", "kind": "live", "url": "openministry.live", "tag": "Static demo", "caption": "A static demo with a sample of the archive. Press play to browse it inside the page."},
        "shot": "openministry.jpg", "alt": "openMinistry's statements page with verified quotes, topic tags and sources",
        "links": [("openministry.live ↗", "https://openministry.live"), ("Source ↗", "https://github.com/mdsherinoff/openMinistry")],
    },
    {
        "id": "complyqatar", "name": "ComplyQatar", "kicker": "In development", "meta": "In development",
        "title": "Every licence, permit and contract a company holds, with a warning before any of them lapse",
        "summary": "One place for a company's trade licences, permits and contracts, across every site.",
        "problem": ["Companies in Qatar keep track of trade licences, permits and contracts across several sites, and a lapsed one can mean fines."],
        "did": ["ComplyQatar gives each company one place for all of them: red, amber and green status by location, renewal reminders, and somewhere to keep the documents."],
        "outcome": ['It will be free to start, with a first rollout planned at Transind Holding. The app is still being built and is private, but its home page is up. <a href="../#contact">Ask me for a walkthrough</a> of the app itself.'],
        "stack": ["nextjs", "typescript", "postgresql"],
        "still": {"href": "https://complyqatar.netlify.app", "url": "complyqatar.netlify.app", "tag": "Home page", "caption": "The app is private for now. The home page opens in a new tab."},
        "shot": "complyqatar.jpg", "alt": "ComplyQatar's home page with a compliance health chart and the documents due for renewal this week, using demo data",
        "links": [("complyqatar.netlify.app ↗", "https://complyqatar.netlify.app")],
    },
    {
        "id": "manglish", "name": "Manglish Keyboard", "kicker": "Language", "meta": "On the Raycast Store",
        "title": "Type namaskaram, get Malayalam script",
        "title_html": 'Type <i>namaskaram</i>, get <span lang="ml">നമസ്കാരം</span>',
        "summary": "There was no way to type Malayalam in Raycast, so I wrote one, and it passed the store review.",
        "problem": ['There was no way to type Malayalam in <a class="term" href="#g-raycast">Raycast</a>, the Mac launcher.'],
        "did": ["So I wrote one. You type Malayalam words the way they sound in English letters and get Malayalam script, ready to paste into whatever app you're in."],
        "outcome": ['It passed the store review and is <a href="https://www.raycast.com/mohammed_sherin_mohammed/manglish-keyboard" target="_blank" rel="noopener">on the Raycast Store</a>. The demo runs the extension\'s own code against the same Google service, so what you type here is what you\'d get in Raycast.'],
        "stack": ["typescript", "react"],
        "demo": {"src": "../demos/manglish/", "kind": "real", "url": "Raycast · Type in Manglish", "tag": "Real code", "caption": "Try <i>mazha</i> (rain) or <i>enthu vishesham</i> (what's up)."},
        "shot": "manglish.jpg", "alt": "A Raycast-style window turning namaskaram into Malayalam",
        "links": [("Install on Raycast ↗", "https://www.raycast.com/mohammed_sherin_mohammed/manglish-keyboard"), ("Source ↗", "https://github.com/mdsherinoff/manglish-keyboard")],
    },
    {
        "id": "wc-pool", "name": "World Cup Prediction Pool", "kicker": "Sport", "meta": "20 players · 104 matches",
        "title": "Twenty friends, 104 matches, one leaderboard",
        "summary": "A prediction league I built and ran for friends and family through the 2026 World Cup.",
        "problem": ["Twenty friends and family wanted one prediction league for the 2026 World Cup, and before anyone could play, they had to agree on how it would be scored."],
        "did": [
            "Getting twenty people to agree on the rules came first. Group matches score only on the exact scoreline; knockouts pay a point for the winner and two more for the score, with a bracket and awards on top.",
            "Results came in automatically from a football data service, with a manual fallback for the days it failed.",
        ],
        "outcome": ["It ran through the whole tournament with daily standings and charts. The demo runs the app's real scoring code with simulated results and a made-up group chat."],
        "stack": ["nextjs", "typescript", "postgresql"],
        "demo": {"src": "../demos/wc-pool/", "kind": "real", "url": "WC26 Prediction Pool", "tag": "Real scoring", "caption": "Call the scores, then play the matches out."},
        "shot": "wc-pool.jpg", "alt": "Scoreline predictions entered for five World Cup matches",
        "links": [("Source ↗", "https://github.com/mdsherinoff/wc-prediction-game")],
    },
    {
        "id": "dearyou", "name": "Dear You", "kicker": "Post", "meta": "100+ clicks from Google search",
        "title": "An airmail postcard, made in a minute",
        "summary": "Pick a front, write a note on the back, add a stamp and postmark, and download both sides to send.",
        "problem": ["I wanted sending a card to feel like more than a text, without needing an app or an account."],
        "did": [
            "You pick a front, write a note on the back, add a stamp and postmark, and download both sides to send on WhatsApp or by email. There are templates for birthdays, Eid, Diwali and more, photos and emoji you drag into place, and handwriting fonts for the message, with Arabic set right to left.",
            "The whole card is drawn in the browser, so the preview is exactly what you download and your photos never leave your device.",
        ],
        "outcome": ["It's live at dearyou.fun and has had more than 100 clicks from Google search so far, and the number keeps growing."],
        "stack_text": "HTML · CSS · JavaScript",
        "demo": {"src": "https://dearyou.fun", "kind": "live", "url": "dearyou.fun", "tag": "Live site", "caption": "Live. Make a card and flip it over."},
        "shot": "dearyou.jpg", "alt": "Dear You's editor with an airmail postcard reading Hello from here, beside a list of occasions and templates",
        "links": [("dearyou.fun ↗", "https://dearyou.fun")],
    },
    {
        "id": "voyalana", "name": "Voyalana", "kicker": "Opens 31 December", "meta": "Waitlist open",
        "title": "Log every place you travel, and see where your friends have been",
        "summary": "A travel log with a page for every place and a map of everywhere you've been.",
        "problem": ["Trips end up scattered across camera rolls and group chats. They're hard to look back on, there's no easy way to keep up with where friends have been, and nowhere to show your own travels."],
        "did": [
            "Voyalana gives every country, city, landmark and hotel its own page, more than half a million places from open map data. You log a visit with a rating and a note, build up a map of where you've been, and see what your friends thought.",
            "I'm building it on my own, on free hosting, so the only cost so far is the domain.",
        ],
        "outcome": ["It opens on 31 December 2026, and the waitlist is open now."],
        "stack": ["javascript", "cloudflare", "python"],
        "demo": {"src": "https://voyalana.com", "kind": "live", "url": "voyalana.com", "tag": "Live site", "caption": "The waitlist page, live."},
        "shot": "voyalana.jpg", "alt": "Voyalana's waitlist page: Log every place you travel, over a globe with friends' trips drawn from Doha",
        "links": [("Join the waitlist at voyalana.com ↗", "https://voyalana.com")],
    },
    {
        "id": "bingely", "name": "Bingely", "kicker": "Film", "meta": "Live site", "small": True,
        "title": "Stop wondering when you'll finish a show",
        "summary": "Search a film, series or anime, say how much time you have, and get a viewing schedule.",
        "problem": ["People like me start <em>One Piece</em> with no idea how long it'll take to finish."],
        "did": ['Search a film, series or anime, say how much time you have, and get a viewing schedule built around your week. It looks up each title and its running time in <a class="term" href="#g-tmdb">TMDB</a>, a public film catalogue, and fits the watching around the free time you give it.'],
        "outcome": ["It's live at bingeplan.vercel.app. Try planning a series."],
        "stack": ["nextjs", "typescript", "postgresql"],
        "demo": {"src": "https://bingeplan.vercel.app", "kind": "live", "url": "bingeplan.vercel.app", "tag": "Live site", "caption": "Live. Try planning a series."},
        "shot": "bingely.jpg", "alt": "Bingely's home page: a search box beside a Breaking Bad plan that finishes on Tue 19 Jan",
        "links": [("bingeplan.vercel.app ↗", "https://bingeplan.vercel.app"), ("Source ↗", "https://github.com/mdsherinoff/bingely")],
    },
    {
        "id": "areyoufreeyet", "name": "AreYouFreeYet", "kicker": "Scheduling", "meta": "Live site", "small": True,
        "title": "Find the hour when everyone is actually free",
        "summary": "Add your week, add your friends, and see where everyone overlaps, even across time zones.",
        "problem": ["Finding an hour when a group of friends is actually free, especially when they're spread across time zones."],
        "did": [
            "You add your week, add your friends or send them a link, and see where everyone overlaps. Block out classes by hand or import a calendar file, and everyone's plans line up on one grid in whichever time zone you're viewing from.",
            "There are no accounts to create and nothing is stored on a server: the whole plan travels inside the share link.",
        ],
        "outcome": ["It's live. The demo isn't a demo version: it's the live app, opening on a sample plan with four people in Doha, India and London."],
        "stack": ["nextjs", "typescript"],
        "demo": {"src": "https://areyoufreeyet.vercel.app/#s=eJyVk81uwjAQhF8F7dmIOAkp5MaBVhU_VdXeKg5uskEWiR3ZThFFvHvllIpgQ2mP2dj7zc6s96BRay7FYw4p1FKZQpZc9nOsJBCoUdYlQvq2B24P2HKfAgHBKoQUFggEDK_wUwr7PdGcDZ6ZYQoI4AcKo53LYXvB2KawRLOVaqN7JWamUW2vXW3_KMwapbhYA4Gc7WyTgIQrAtowZV55Cw-GaRBYjsh_KiNbOZAuMOoAX2RhtkxhbyrWXCAeCdehlEQOlAYulIZp5ELjDnTGxVr3Fkxx8fuEiTtf4qHidr7VOWx4yuOeKa7_G0nSETtn7zdSoCT0TAnGnlLqJ3HX4Tzsqr9wSEyGxPWFernTpI3A8WV08mVSVc0FW2ay3DDDrhkz7gh-Kgqe3drQo2bXndiqu7Ayjl4anAQvWc7ZueJpo2SNg7kUuRTXJFPaDfP7Welb78pX7OcZHTdvdfgCbIBILA", "kind": "live", "url": "areyoufreeyet.vercel.app", "tag": "Live site", "caption": "Opens on a shared plan. Switch to Friends to add yourself."},
        "shot": "areyoufreeyet.jpg", "alt": "AreYouFreeYet's results heatmap showing when four people across three time zones are free",
        "links": [("areyoufreeyet.vercel.app ↗", "https://areyoufreeyet.vercel.app/"), ("Source ↗", "https://github.com/mdsherinoff/areyoufreeyet")],
    },
    {
        "id": "telefin", "name": "telefin", "kicker": "Home media", "meta": "Simulation", "small": True,
        "title": "Forward a film on Telegram. Watch it on the TV.",
        "summary": "Adding a film to my home library, made as easy as forwarding a message.",
        "problem": ["I wanted adding a film to my home library to be as easy as forwarding a message."],
        "did": ['telefin signs in as a regular Telegram account rather than a bot, which lifts the file limit from 20 MB to 4 GB, then files each download so <a class="term" href="#g-jellyfin">Jellyfin</a> picks it up.'],
        "outcome": ["It keeps my home film library stocked. The demo is a simulation using its real rules and messages."],
        "stack": ["python", "docker"],
        "demo": {"src": "../demos/telefin/", "kind": "sim", "url": "Telegram → Jellyfin", "tag": "Simulation", "caption": "Forward a film and watch it land in the library."},
        "shot": "telefin.jpg", "alt": "A Telegram chat downloading a film beside a server log",
        "links": [("Source ↗", "https://github.com/mdsherinoff/telefin")],
    },
    {
        "id": "odins-garden", "name": "Odin's Garden", "kicker": "Gardening", "meta": "Live data", "small": True,
        "title": "A diary for your plants, a dictionary for the rest",
        "summary": "A phone app for logging plants with photos and notes, and looking up the rest.",
        "problem": ["I wanted one place to keep track of my plants, with photos and dated notes, and to look up how to care for new ones."],
        "did": ['A phone app for logging plants with photos and dated notes. Its dictionary looks plants up in <a class="term" href="#g-gbif">GBIF</a> and reads Wikipedia for care tips, pests and whether they\'re toxic.'],
        "outcome": ["The demo is the app's Dictionary tab rebuilt for the web, with the same lookups and the same rules."],
        "stack": ["flutter"],
        "demo": {"src": "../demos/odins-garden/", "kind": "real", "url": "Odin's Garden · Dictionary", "tag": "Live data", "caption": "Look up a plant, say Monstera."},
        "shot": "odins-garden.jpg", "alt": "The Monstera deliciosa page in Odin's Garden's dictionary",
        "links": [("Source ↗", "https://github.com/mdsherinoff/odins-garden")],
    },
]

# Coursework and team projects, listed on more.html only.
BRIEF = [
    ('<a href="https://github.com/mdsherinoff/cmps350-project" target="_blank" rel="noopener"><b>Course Management System.</b></a>', "A team project: one system for students, instructors and admins, each seeing what their role needs."),
    ('<a href="https://github.com/mdsherinoff/SalesPipelineCRM" target="_blank" rel="noopener"><b>Sales Pipeline CRM.</b></a>', 'A <a class="term" href="#g-crm">CRM</a> for tracking sales deals, built during my Mannai internship.'),
    ("<b>Timeflict 3D.</b>", "A game made by a team of three. I did the gameplay and the scripted events."),
]

GLOSSARY = {
    "ai": ("AI model", "Software trained on huge amounts of text that can read an article and pull out who said what. Here it does the first pass, and a person makes the final call."),
    "api": ("API", "A way for other software to ask for the data directly, so journalists and researchers can build on it without copying from the website."),
    "cloudflare": ("Cloudflare", "A company that serves websites from data centres around the world. Its free tier runs Voyalana's pages, server code and database."),
    "crm": ("CRM", "Customer relationship management: a system for tracking customers and sales deals from first contact to signed contract."),
    "docker": ("Docker", "A way to package an app with everything it needs, so it runs the same on any server."),
    "flutter": ("Flutter", "Google's toolkit for building one app that runs on both iPhone and Android."),
    "gbif": ("GBIF", "The Global Biodiversity Information Facility, an open database of the world's plant and animal species."),
    "jellyfin": ("Jellyfin", "Free software that turns a home computer into your own Netflix, streaming the films and shows you keep on it to any screen in the house."),
    "javascript": ("JavaScript", "The programming language every web browser runs."),
    "nextjs": ("Next.js", "A popular framework for building websites and web apps, used by companies like Netflix and TikTok."),
    "postgresql": ("PostgreSQL", "A widely used database: where an app keeps its records so they stay safe, consistent and searchable."),
    "python": ("Python", "A general-purpose programming language, common for servers, automation and working with data."),
    "raycast": ("Raycast", "A launcher for the Mac: press a shortcut, type what you want, and it does it. Anyone can publish extensions to its store after a review."),
    "react": ("React", "A widely used library for building interactive screens out of reusable pieces."),
    "tmdb": ("TMDB", "The Movie Database, a free, community-built catalogue of films and series that apps can look things up in."),
    "typescript": ("TypeScript", "JavaScript, the language of the web, with checks that catch many mistakes before the code runs."),
}


def head(title, description, canonical, image, css):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(description)}">
<meta name="color-scheme" content="light dark">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="article">
<meta property="og:url" content="{canonical}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:image" content="{image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{css}assets/avatar.png">
<link rel="apple-touch-icon" href="{css}assets/avatar.png">
<link rel="stylesheet" href="{css}news.css">
<script>try{{var t=localStorage.getItem("theme");if(t==="dark"||t==="light")document.documentElement.dataset.theme=t}}catch(e){{}}</script>
</head>
<body>
<a class="skip" href="#content">Skip to content</a>
"""


def masthead(up):
    return f"""<header class="wrap" id="top">
  <div class="top">
    <div><div class="top__date" id="issue-date">December 2026</div><div class="top__place">Doha, Qatar</div></div>
    <div class="top__actions">
      <button type="button" class="edition" aria-pressed="false" hidden><span aria-hidden="true">☾</span>Night edition</button>
      <a class="btn" href="mailto:mohammedsherinofficial@gmail.com"><span class="btn__long">Hiring for 2027?&nbsp;</span>Email me</a>
      <a class="plain" href="{up}assets/mohammed-sherin-cv.pdf" target="_blank" rel="noopener">CV</a>
    </div>
  </div>
  <a class="nameplate" href="{up or './'}"><b>Mohammed Sherin</b><span class="tagline">Business analysis &amp; consulting, with a developer's toolkit</span></a>
  <nav class="sections" aria-label="Sections"><a href="{up or './'}#projects">Projects</a><a href="{up or './'}#experience">Experience</a><a href="{up or './'}#writing">Writing</a><a href="{up}blog/">Blog</a><a href="{up or './'}#profile">Profile</a><a href="{up or './'}#contact">Contact</a></nav>
  <div class="double"></div>
</header>
"""


def footer(up):
    return f"""<footer class="wrap colophon">
  <p>Set in Helvetica. Printed in Doha on no paper at all.</p>
  <p><a href="{up or './'}">Back to the front page ↑</a></p>
</footer>
<script src="{up}main.js"></script>
</body>
</html>
"""


def glossary(html):
    used = sorted(set(re.findall(r'href="#g-([a-z]+)"', html)))
    if not used:
        return ""
    rows = "\n".join(f'    <div id="g-{k}"><dt>{GLOSSARY[k][0]}</dt><dd>{GLOSSARY[k][1]}</dd></div>' for k in used)
    return f'<section class="glossary" hidden aria-label="Glossary">\n  <dl>\n{rows}\n  </dl>\n</section>\n'


def stack(p):
    if "stack_text" in p:
        return p["stack_text"]
    return " · ".join(f'<a class="term" href="#g-{k}">{GLOSSARY[k][0]}</a>' for k in p["stack"])


def figure(p):
    shot = f'../assets/shots/{p["shot"]}'
    alt = escape(p["alt"])
    if "demo" in p:
        d = p["demo"]
        return f"""<figure class="demo" data-src="{escape(d['src'])}" data-kind="{d['kind']}" data-title="{escape(p['name'])}">
  <div class="demo__chrome"><span class="url">{escape(d['url'])}</span><span class="tag">{d['tag']}</span></div>
  <div class="demo__stage"><img src="{shot}" alt="{alt}" width="1280" height="800"><button class="play">Try it here</button></div>
  <figcaption>{d['caption']}</figcaption>
</figure>"""
    s = p["still"]
    return f"""<figure class="demo demo--still">
  <div class="demo__chrome"><span class="url">{escape(s['url'])}</span><span class="tag">{s['tag']}</span></div>
  <div class="demo__stage"><a href="{s['href']}" target="_blank" rel="noopener"><img src="{shot}" alt="{alt}" width="1280" height="800"></a></div>
  <figcaption>{s['caption']}</figcaption>
</figure>"""


def paras(items):
    return "\n".join(f"  <p>{t}</p>" for t in items)


def project_page(p):
    others = [o for o in PROJECTS if o["id"] != p["id"]][:6]
    more = "\n".join(
        f'    <a class="story" href="{o["id"]}.html"><span class="hl hl--m">{o.get("title_html", escape(o["title"]))}</span><span class="meta">{escape(o["name"])}</span></a>'
        for o in others
    )
    links = " ".join(
        f'<a class="solid" href="{u}" target="_blank" rel="noopener">{escape(t)}</a>' if i == 0 else f'<a href="{u}" target="_blank" rel="noopener">{escape(t)}</a>'
        for i, (t, u) in enumerate(p["links"])
    )
    body = f"""<main id="content" class="wrap" tabindex="-1">
<article class="article">
<a class="back" href="../">← Back to the front page</a>
<p class="kicker kicker--red">{escape(p['kicker'])} <span>· {escape(p['name'])}</span></p>
<h1>{p.get('title_html', escape(p['title']))}</h1>
<p class="deck">{p['summary']}</p>
<p class="byline">By Mohammed Sherin · <span>{escape(p['meta'])}</span></p>
{figure(p)}
<div class="body">
  <h2>The problem</h2>
{paras(p['problem'])}
  <h2>What I did</h2>
{paras(p['did'])}
  <h2>The outcome</h2>
{paras(p['outcome'])}
</div>
<p class="built">Built with {stack(p)}</p>
<p class="actions">{links}</p>
<section class="next" aria-labelledby="next-h">
  <h2 id="next-h">More from the front page</h2>
{more}
</section>
</article>
"""
    body += glossary(body) + "</main>\n"
    title = f"{p['name']}: {p['title']} · Mohammed Sherin"
    return head(title, p["summary"], f"{SITE}projects/{p['id']}.html", f"{SITE}assets/shots/{p['shot']}", "../") + masthead("../") + body + footer("../")


def list_page():
    rows = "\n".join(
        f"""  <a class="story row" href="projects/{p['id']}.html">
    <span><span class="kicker">{escape(p['kicker'])} <span>· {escape(p['name'])}</span></span><span class="hl hl--l">{p.get('title_html', escape(p['title']))}</span><span class="sum">{p['summary']}</span><span class="meta">{escape(p['meta'])}</span></span>
    <img src="assets/shots/{p['shot']}" alt="" loading="lazy" width="1280" height="800">
  </a>"""
        for p in PROJECTS
    )
    brief = "\n".join(f"    <li>{a} {b}</li>" for a, b in BRIEF)
    body = f"""<main id="content" class="wrap list" tabindex="-1">
<h1 class="section-h" style="font-size: 28px; letter-spacing: -.02em; padding-top: 4px">All projects</h1>
<p>Everything I've built, the main projects first. Each one opens with the problem, what I did and how it turned out, and most have a demo you can try.</p>
{rows}
<section class="rail-box" aria-labelledby="brief-h">
  <h2 id="brief-h">Coursework and team projects</h2>
  <ul class="brief">
{brief}
  </ul>
</section>
"""
    body += glossary(body) + "</main>\n"
    return head("All projects · Mohammed Sherin", "Every project by Mohammed Sherin: the problem, the work and the outcome, with a demo to try.", f"{SITE}more.html", f"{SITE}assets/shots/openministry.jpg", "") + masthead("") + body + footer("")


def main():
    out = ROOT / "projects"
    out.mkdir(exist_ok=True)
    for p in PROJECTS:
        (out / f"{p['id']}.html").write_text(project_page(p), encoding="utf-8")
    (ROOT / "more.html").write_text(list_page(), encoding="utf-8")
    print(f"Wrote {len(PROJECTS)} project pages and more.html")


if __name__ == "__main__":
    main()
