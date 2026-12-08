#!/usr/bin/env python3
"""Build the portfolio versions from src/.

src/ holds the source pages (the startup version). It is not deployed (.vercelignore).
The site root shows a blank page; each version lives in a folder with a random code,
so nobody can find one version from another. Run after any change in src/:
    python3 tools/build_versions.py
"""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'src')
PAGES = ['index', 'homefans', 'grow-by-mia', 'katalysta', 'vitesse-running', 'geegee', 'ahoy-connect',
         'luxe-lips', 'plantsnap', 'story-of-lola', 'learnify', 'drops-of-emotions', 'mymultisport']

# Wording used on several pages (titles also appear in homepage cards and next-project cards).
ENT_ALL = [
    ('Scaling an AI-driven EdTech platform in a new market', 'Launching an AI-driven EdTech platform in a new market'),
    ('Planning and building social content for a B2B community platform', 'Building a scalable B2B content engine for a SaaS platform'),
    ('A last-minute Black Friday campaign on a small budget', 'Doubling Black Friday sales with a staged paid-social campaign'),
    ('Leading marketing for a football travel marketplace, with AI built into the workflow',
     'Leading growth marketing for a football travel marketplace, with AI-enabled workflows'),
]

ENT_PAGE = {
 'index': [
  ("Homefans · current role", "Homefans · Consulting engagement"),
  ("AI-first growth marketing", "Full-funnel growth, scaled with AI"),
  ('<span style="display: block; margin-top: 14px; font-family: \'Figtree\', sans-serif; font-style: italic; font-weight: 400; font-size: max(24px, 0.5em); line-height: 1.2; letter-spacing: -0.01em; color: #2A2530">with a designer\'s touch</span>', ""),
  ("I'm Kristina, a growth marketing manager with 10+ years in startups and hands-on UX training. I lead teams, run paid, email and funnels, and use AI to design, build and ship faster.",
   "I'm Kristina, a growth marketing manager with 10+ years across EdTech, mobile apps, SaaS and marketplaces. I own paid media, lifecycle and conversion, and build AI-enabled workflows that make marketing faster and more measurable."),
  ("Growth work, measured in revenue and retention", "Measurable impact across acquisition, conversion and retention"),
  ("Running the social and PPC teams, owning Meta Ads and email, and connecting Claude to the marketing stack.",
   "As a consultant, leading the social and PPC teams and setting up their processes, owning Meta Ads and lifecycle email, and aligning campaigns with sales and supply."),
  ("Lead magnets, email flows and paid ads that turned cold leads into buyers of a €5,000 flagship program.",
   "A full-funnel system of lead magnets, lifecycle email and paid media that converted cold audiences into buyers of a €5,000 program."),
  ("Fear-specific lead magnets, concrete career messaging and behavior-based emails that turned a 0.7% conversion launch in Georgia into a profitable engine.",
   "Market entry in Georgia: audience research, outcome-focused messaging and behaviour-based lifecycle email that lifted conversion from 0.7% to 1.8% and made the market profitable."),
  ("Performance marketing across Google UAC, Apple Search Ads and Meta, optimized for real runs instead of installs.",
   "Performance marketing across Google UAC, Apple Search Ads and Meta, measured on activation (real runs), not installs."),
  ("Research and positioning, then paid acquisition across TikTok, Snapchat and Meta in New Zealand, Australia and the UK.",
   "Research-led positioning, then multi-channel paid acquisition across three markets, with cost per install down 77%."),
  ("Six content pillars, a weekly calendar across LinkedIn, Twitter and Facebook, and LinkedIn ads with retargeting.",
   "A repeatable content system with six pillars, a cross-channel calendar and LinkedIn retargeting for a B2B data-intelligence platform."),
  ("Shorter paid-media engagements for e-commerce and app brands.", "Focused paid-media engagements for e-commerce and app brands."),
  ("Claude, connected to the marketing stack", "AI-enabled marketing operations"),
  ("Instead of exporting data and switching between tabs, I connect Claude directly to the tools I use. It does the legwork, and I make the calls.",
   "I connect Claude directly to the ad platforms, analytics, CRM and design tools, so reporting, segmentation and creative production are faster and more consistent. I review and approve every change, and nothing goes live without my sign-off."),
  ("The full funnel, not just one channel", "End-to-end ownership of the growth funnel"),
  ("Automations, nurture flows and copy that move subscribers from first signup to repeat purchase.",
   "Automated journeys, segmentation and consent-aware email programs that move customers from first signup to repeat purchase."),
  ("Meta Ads for cold and warm audiences, with creative testing and budgets tied to cost per lead and ROAS.",
   "Meta and Google campaigns with structured creative testing and budgets managed against CAC, CPA and ROAS."),
  ("Landing pages, webinars and lead magnets, plus the UX fixes that lift conversion on the product side.",
   "Landing pages, webinars and lead magnets, plus UX improvements that lift conversion across the customer journey."),
  ("User research, personas and messaging that give content and social a clear, consistent voice.",
   "Customer research, personas and messaging frameworks that keep every channel consistent."),
  ("UX case studies that sharpen how I spot and fix conversion problems inside the product.",
   "UX case studies showing how I use research and design to diagnose and fix conversion problems inside the product."),
  ("Looking for someone to own growth across email, paid and funnels? I'd like to hear about it.",
   "Looking for someone to own growth across paid media, lifecycle and conversion, and to bring AI into how your team works? I'd like to hear about it."),
 ],
 'homefans': [
  ("Team lead &amp; hands-on growth", "Team leadership · consulting"),
  ("Homefans · Marketing Lead · Football travel marketplace", "Homefans · Growth Lead (consultant) · Football travel marketplace"),
  ("Marketing Lead: team of 4, plus hands-on", "Growth lead (consultant): team of 4, plus hands-on"),
  ("At Homefans I run two teams, social media and PPC, and own Meta Ads and email myself. I work closely with host onboarding on supply and with sales on joint campaigns. Claude is connected to most of the stack, so a small team covers a lot of ground.",
   "As a consultant, I took the lead of the social media and PPC teams at Homefans and set up the processes they run on: planning, prioritisation and reporting. I also own Meta Ads and lifecycle email, working across host onboarding, sales and engineering. With Claude connected to most of the stack, a small team covers a lot of ground."),
 ],
 'grow-by-mia': [
  ("a full funnel of lead magnets, webinars, email flows and Meta Ads that sold a €5,000 flagship program to 100+ women.",
   "a full-funnel system of lead magnets, webinars, lifecycle email and Meta Ads that sold a €5,000 flagship program to 100+ customers."),
 ],
 'katalysta': [
  ("How fear-specific lead magnets, concrete career messaging and behavior-based emails turned a 0.7% conversion launch in Georgia into a profitable, scalable engine within 12 months.",
   "Market entry in Georgia: targeted lead magnets, outcome-focused career messaging and behaviour-based email turned a 0.7% conversion launch into a profitable, scalable market within 12 months."),
 ],
 'geegee': [
  ("Research, positioning and paid acquisition for a Gen Z MicroSports app. After defining who it was for and what to say, I ran install campaigns across five channels over five months, cutting the cost of an install by 77% along the way.",
   "Research-led positioning and multi-channel paid acquisition for a Gen Z sports app: five channels, three markets and a 77% lower cost per install in five months."),
 ],
 'ahoy-connect': [
  ("A content system for AhoyConnect, a data intelligence platform for community managers: six content pillars, a weekly cross-channel calendar, and LinkedIn ads that tested what got community builders to click.",
   "A repeatable content system for AhoyConnect, a data-intelligence SaaS platform for community managers: six content pillars, a weekly cross-channel calendar and LinkedIn campaigns that tested what drove engagement."),
 ],
 'story-of-lola': [
  ("Build an audience, warm it up, then sell: a three-stage Black Friday campaign for a small fashion brand, plus a homepage fix that took store conversion from 0.1% to 1.13%.",
   "A three-stage campaign (build the audience, warm it up, convert) for a fashion e-commerce brand, plus a homepage fix that lifted store conversion from 0.1% to 1.13%."),
 ],
}


H = "font-family: 'Schibsted Grotesk', sans-serif"
LEAD_CARDS = [
    ('Team and process', 'Took the lead of a four-person social media and PPC team and set up how work is planned, prioritised and tracked on monday.com, while staying hands-on in Meta Ads and email.'),
    ('Reporting to leadership', 'A weekly update to the founders with the week’s numbers and what was delivered, and task status kept current on monday.com, so priorities and progress are visible at any time.'),
    ('Working across teams', 'Joint campaigns with sales, new destinations launched with host onboarding, and clear briefs to developers for landing pages and tracking.'),
]
def lead_block(cards=None, title='How I lead', sub='How I run a team and keep leadership in the loop.'):
    cards = ''.join(f'''<div style="background: #FFFDFA; border: 1px solid #E9E2D6; border-radius: 20px; padding: 28px; display: flex; flex-direction: column; gap: 12px">
<h4 style="margin: 0; {H}; font-weight: 700; font-size: 21px; line-height: 1.25; letter-spacing: -0.015em">{t}</h4>
<p style="margin: 0; font-size: 17px; line-height: 1.55; color: #5C5762">{b}</p></div>''' for t, b in (cards or LEAD_CARDS))
    return f'''
<div style="display: flex; flex-direction: column; gap: 32px">
<div style="display: flex; flex-direction: column; gap: 8px; padding-top: 16px">
<h3 style="margin: 0; {H}; font-weight: 700; font-size: clamp(24px, 2.2vw, 28px); letter-spacing: -0.02em">{title}</h3>
<p style="margin: 0; font-size: 18px; line-height: 1.55; color: #5C5762">{sub}</p>
</div>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 24px">
{cards}
</div>
</div>
'''

AI_CARDS = [
    ('Claude + Meta Ads', 'Faster campaign launches', ['Meta campaigns and ads set up with Claude', 'Every change reviewed before it goes live']),
    ('Claude + Google Ads &amp; Analytics', 'Faster reporting', ['Weekly reporting in about 5 minutes, down from 1–2 hours', 'Tracking checked and set up', 'Data turned into decisions']),
    ('Claude + Klaviyo', 'Sharper lifecycle targeting', ['Segments built and checked', 'Products matched to the right audiences', 'Email campaigns designed faster']),
    ('Claude + Figma', 'Creative at scale', ['Reusable design components', 'Social posts and ad images, fast']),
    ('Claude Design', 'Landing pages without a dev queue', ['Design systems', 'Landing pages and a blog', 'Club pages for Google Ads traffic']),
    ('Building with Claude', 'Shipping without engineering', ['A live e-commerce store in days', 'Stripe checkout, courier API, custom admin']),
]
CHIP = 'align-self: flex-start; font-size: 14px; font-weight: 700; padding: 6px 12px; border-radius: 999px; background: #FFFDFA; border: 1px solid #E9E2D6">'
def enterprise_post(p, t, base='/90563/', cv='/assets/e/', lead=None):
    t = t.replace('/assets/Kristina_Gaytandzhieva_CV_2026.pdf', cv + 'Kristina_Gaytandzhieva_CV_2026.pdf')
    if p == 'index':
        start = t.index('\n<div style="display: flex; flex-direction: column; gap: 32px">\n<div style="display: flex; flex-direction: column; gap: 8px; padding-top: 16px">')
        end = t.index('</section>', start)
        t = t[:start] + (lead or lead_block()) + t[end:]
        for tool, title, items in AI_CARDS:
            old_start = t.index(CHIP + tool + '</span>')
            ul_end = t.index('</ul>', old_start) + 5
            lis = ''.join(f'<li>{i}</li>' for i in items)
            new = (CHIP + title + '</span><span style="font-size: 14px; color: #5C5762; font-weight: 500; margin-top: -6px">' + tool + '</span>'
                   + '<ul style="margin: 0; padding-left: 20px; display: flex; flex-direction: column; gap: 8px; font-size: 17px; line-height: 1.5; color: #2A2530">' + lis + '</ul>')
            t = t[:old_start] + new + t[ul_end:]
    if p == 'ahoy-connect':
        for a, b in [(f'href="{base}luxe-lips.html"', f'href="{base}learnify.html"'),
                     ('Lowering the cost per purchase for a beauty brand on Google and Meta', 'Helping motivated learners finish what they start'),
                     ('Luxe Lips · Consultancy project', 'Learnify Academy · UX case study')]:
            assert a in t, a
            t = t.replace(a, b)
    return t

# Product version: the enterprise version, reworded for a move into AI product roles.
# Built as a standalone site in sites/product/ (links start at /), deployed by a second
# Vercel project (portfolio-kristina-alpha.vercel.app, Root Directory = sites/product). Hidden.
PRODUCT_DOMAIN = 'portfolio-kristina-alpha.vercel.app'
PRODUCT_CARDS = [
    ('Start with the problem', 'Talking to users before designing: five interviews shaped Learnify’s new course builder and checkout. On MyMultiSport, looking back at v1 led to a v2 that cut booking to three steps.'),
    ('Prototype and test', 'Clickable prototypes in Figma and Claude Design to test ideas early, from Learnify’s mobile and desktop flows to Homefans club pages built for Google Ads traffic.'),
    ('Question the AI', 'Claude does the legwork, I make the calls: I review every change before it goes live and push back on output that looks off. That’s how I shipped a live store with Claude: Stripe checkout, courier API, custom admin.'),
]
PRODUCT_ALL = [  # applied to every page after the enterprise wording
    ("Looking for someone to own growth across email, paid and funnels? I'd like to hear about it.",
     "Looking for someone who understands growth and wants to build AI products? I'd like to hear about it."),
    ("Looking for someone to own growth across paid media, lifecycle and conversion, and to bring AI into how your team works? I'd like to hear about it.",
     "Looking for someone who understands growth and wants to build AI products? I'd like to hear about it."),
]
PRODUCT_INDEX = [
    ('>Full-funnel growth, scaled with AI</h1>', '>Growth marketer, moving into AI products</h1>'),
    ("I'm Kristina, a growth marketing manager with 10+ years across EdTech, mobile apps, SaaS and marketplaces. I own paid media, lifecycle and conversion, and build AI-enabled workflows that make marketing faster and more measurable.",
     "I'm Kristina, a growth marketer with UX training. I now design and build with AI: from research and prototypes to a live store built with Claude. I'm looking to move into product and go deeper into building AI products."),
    ("I connect Claude directly to the ad platforms, analytics, CRM and design tools, so reporting, segmentation and creative production are faster and more consistent. I review and approve every change, and nothing goes live without my sign-off.",
     "Claude is connected to my tools through MCP connectors (the ad platforms, analytics, CRM and design tools), so it works with live data, not copy-paste. Reporting, segmentation and creative production are faster, and I review and approve every change before anything goes live."),
    ("UX case studies showing how I use research and design to diagnose and fix conversion problems inside the product.",
     "Product and UX case studies: research, flows, prototypes and a shipped build."),
]
def product_post(p, t):
    t = enterprise_post(p, t, base='/', cv='/assets/p/',
                        lead=lead_block(PRODUCT_CARDS, 'How I work on product', 'How I take a problem from research to something people can use.'))
    for a, b in PRODUCT_ALL:
        t = t.replace(a, b)
    if p == 'index':
        for a, b in PRODUCT_INDEX:
            assert a in t, 'product map: ' + a[:70]
            t = t.replace(a, b)
    assert "Looking for someone to own" not in t, p
    return t

def build_product():
    import shutil
    out = os.path.join(ROOT, 'sites', 'product')
    shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
    skip = VERSIONS['90563'][4]
    html = []
    for p in PAGES:
        if p in skip:
            continue
        t = open(os.path.join(SRC, p + '.html'), encoding='utf-8').read()
        for a, b in ENT_ALL:
            t = t.replace(a, b)
        for a, b in ENT_PAGE.get(p, []):
            t = t.replace(a, b)
        t = product_post(p, paths(t, ''))
        t = t.replace('<meta name="viewport"', '<meta name="robots" content="noindex, nofollow">\n<meta name="viewport"', 1)
        open(os.path.join(out, p + '.html'), 'w', encoding='utf-8').write(t)
        html.append(t)
    shutil.copytree(os.path.join(ROOT, 'prototypes'), os.path.join(out, 'prototypes'))
    for f in ['favicon.svg', '404.html']:
        shutil.copy(os.path.join(ROOT, f), out)
    for root, _, files in os.walk(os.path.join(out, 'prototypes')):
        html += [open(os.path.join(root, f), encoding='utf-8').read() for f in files if f.endswith('.html')]
    used = set(re.findall(r'(?:/|\.\./\.\./)assets/([^"\'()\s?#]+)', '\n'.join(html)))
    for a in sorted(used):
        os.makedirs(os.path.dirname(os.path.join(out, 'assets', a)), exist_ok=True)
        shutil.copy(os.path.join(ROOT, 'assets', a), os.path.join(out, 'assets', a))
    open(os.path.join(out, 'vercel.json'), 'w').write(
        '{\n  "cleanUrls": true,\n  "trailingSlash": false,\n  "headers": [{"source": "/(.*)", "headers": [{"key": "X-Robots-Tag", "value": "noindex, nofollow"}]}]\n}\n')
    open(os.path.join(out, 'robots.txt'), 'w').write('User-agent: *\nDisallow:\n')
    print(f'sites/product (product, {PRODUCT_DOMAIN}) built, {len(used)} assets')

# Design version: a standalone site for product/UX design roles, built into sites/design/
# (links start at /), deployed by a third Vercel project (Root Directory = sites/design). Hidden.
# Only the design case studies; its own homepage (big cards, parallax) and the Homefans design
# case study live in src/design/, with their own assets (src/design/assets/) and prototypes.
DESIGN_DOMAIN = 'kristina-design-portfolio.vercel.app'  # the third Vercel project (name it kristina-design-portfolio); the CV links here
DESIGN_SRC = os.path.join(SRC, 'design')
DESIGN_CHAIN = [  # page, title, label: the order of the next-project loop and the Work menu
    ('homefans-design', 'Helping fans find the matchday that fits their trip', 'Homefans · Design system and concepts'),
    ('drops-of-emotions', 'From redesign to a live online shop for a handmade brand', 'Drops of Emotions · Brand, design &amp; build'),
    ('learnify', 'Helping motivated learners finish what they start', 'Learnify Academy · UX case study'),
    ('mymultisport', 'Adding activity scheduling, then making it better', 'MyMultiSport · UX case study'),
]
DESIGN_CLOSING = "Looking for a product designer who understands growth? I'd like to hear about it."

def design_header(home):
    pre = '' if home else '/'
    logo = '#top' if home else '/'
    dd = ''.join(f'<a class="nav-dd-item" href="/{p}" style="text-decoration: none; color: #040005; padding: 12px 14px; border-radius: 10px; display: flex; flex-direction: column; gap: 2px"><span style="font-weight: 600">{l.split(" · ")[0]}</span><span style="font-size: 14px; color: #5C5762">{l.split(" · ")[1]}</span></a>\n' for p, t, l in DESIGN_CHAIN)
    mob = ''.join(f'<a class="nav-m-link" href="/{p}" style="color: #5C5762; text-decoration: none; padding: 10px 0 10px 16px; border-left: 2px solid #E9E2D6; font-weight: 500; font-size: 17px">{l.split(" · ")[0]}</a>\n' for p, t, l in DESIGN_CHAIN)
    return (f'<header style="position: sticky; top: 0; z-index: 10; background: rgba(255,253,250,0.92); backdrop-filter: blur(8px); border-bottom: 1px solid #E9E2D6">\n'
f'<nav aria-label="Main" style="max-width: 1200px; margin: 0 auto; padding: 18px 24px; display: flex; align-items: center; justify-content: space-between; gap: 16px; position: relative">\n'
f'<a href="{logo}" style="font-family: \'Schibsted Grotesk\', sans-serif; font-weight: 800; font-size: 22px; text-decoration: none; color: #040005; letter-spacing: -0.02em">Kristina G.</a>\n'
f'<div class="nav-desktop" style="display: flex; align-items: center; gap: 28px; font-size: 16px; font-weight: 500">\n'
f'<div class="nav-dd" style="position: relative">\n'
f'<a class="navlink nav-dd-trigger" href="{pre}#work" aria-haspopup="true" style="color: #5C5762; text-decoration: none; display: inline-flex; align-items: center; gap: 6px; padding: 12px 0">Work<svg aria-hidden="true" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9l6 6 6-6"></path></svg></a>\n'
f'<div class="nav-dd-menu" style="position: absolute; top: 100%; left: -14px; min-width: 270px; background: #FFFDFA; border: 1px solid #E9E2D6; border-radius: 16px; box-shadow: 0 16px 40px rgba(48,0,69,0.12); padding: 8px; display: flex; flex-direction: column; gap: 2px; z-index: 20">\n'
f'{dd}</div>\n</div>\n'
f'<a class="navlink" href="{pre}#how" style="color: #5C5762; text-decoration: none">How I work</a>\n'
f'<a class="navlink" href="#resume" style="color: #5C5762; text-decoration: none">Resume</a>\n'
f'<a class="btn-primary" href="#contact" style="background: #FFC94C; color: #040005; text-decoration: none; padding: 12px 20px; border-radius: 12px; font-weight: 600; min-height: 44px; box-sizing: border-box; display: inline-flex; align-items: center">Get in touch</a>\n'
f'</div>\n<details class="nav-mobile">\n'
f'<summary aria-label="Menu" style="width: 44px; height: 44px; border-radius: 12px; border: 1.5px solid #E9E2D6; display: flex; align-items: center; justify-content: center; color: #040005"><svg class="ic-open" aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"></path></svg><svg class="ic-close" aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"></path></svg></summary>\n'
f'<div class="nav-mobile-panel" style="position: absolute; left: 0; right: 0; top: 100%; background: #FFFDFA; border-bottom: 1px solid #E9E2D6; box-shadow: 0 16px 32px rgba(48,0,69,0.10); padding: 8px 24px 24px; display: flex; flex-direction: column; font-size: 18px; font-weight: 600">\n'
f'<a class="nav-m-link" href="{pre}#work" style="color: #040005; text-decoration: none; padding: 14px 0 6px">Work</a>\n'
f'{mob}<a class="nav-m-link" href="{pre}#how" style="color: #040005; text-decoration: none; padding: 14px 0; border-top: 1px solid #F0EBE3; margin-top: 8px">How I work</a>\n'
f'<a class="nav-m-link" href="#resume" style="color: #040005; text-decoration: none; padding: 14px 0; border-top: 1px solid #F0EBE3">Resume</a>\n'
f'<a class="btn-primary" href="#contact" style="background: #FFC94C; color: #040005; text-decoration: none; padding: 12px 20px; border-radius: 12px; font-weight: 600; min-height: 44px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; margin-top: 12px">Get in touch</a>\n'
f'</div>\n</details>\n</nav>\n</header>')

def design_next(p):
    names = [c[0] for c in DESIGN_CHAIN]
    n, title, label = DESIGN_CHAIN[(names.index(p) + 1) % len(names)]
    return ('<section aria-label="Next case study" style="max-width: 1200px; margin: 0 auto; padding: 0 24px 96px">\n'
f'<a class="next" href="/{n}" style="text-decoration: none; color: #040005; border: 1px solid #E9E2D6; border-radius: 24px; padding: 36px; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 20px; transition: all 200ms ease">\n'
'<div style="display: flex; flex-direction: column; gap: 8px">\n'
'<div style="font-size: 13px; font-weight: 600; letter-spacing: 0.08em; text-transform: uppercase; color: #5C5762">Next case study</div>\n'
f'<div style="font-family: \'Schibsted Grotesk\', sans-serif; font-weight: 700; font-size: 28px; line-height: 1.2; letter-spacing: -0.02em">{title}</div>\n'
f'<div style="font-size: 16px; color: #5C5762">{label}</div>\n'
'</div>\n<span style="font-size: 28px; font-weight: 600" aria-hidden="true">→</span>\n</a>\n</section>')

def design_page(p, t):
    a, b = t.index('<header'), t.index('</header>') + len('</header>')
    t = t[:a] + design_header(p == 'index') + t[b:]
    if p != 'index':
        a = t.index('<section aria-label="Next case study"'); b = t.index('</section>', a) + len('</section>')
        t = t[:a] + design_next(p) + t[b:]
    old = "Looking for someone to own growth across email, paid and funnels? I'd like to hear about it."
    assert t.count(old) == 1, 'design closing line: ' + p
    t = t.replace(old, DESIGN_CLOSING)
    t = t.replace('/assets/Kristina_Gaytandzhieva_CV_2026.pdf', '/assets/d/Kristina_Gaytandzhieva_CV_2026.pdf')
    return t.replace('<meta name="viewport"', '<meta name="robots" content="noindex, nofollow">\n<meta name="viewport"', 1)

def build_design():
    import shutil
    out = os.path.join(ROOT, 'sites', 'design')
    shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
    html = []
    for p in ['index'] + [c[0] for c in DESIGN_CHAIN]:
        f = os.path.join(DESIGN_SRC, p + '.html')
        if not os.path.exists(f):
            f = os.path.join(SRC, p + '.html')
        t = design_page(p, paths(open(f, encoding='utf-8').read(), ''))
        open(os.path.join(out, p + '.html'), 'w', encoding='utf-8').write(t)
        html.append(t)
    shutil.copytree(os.path.join(ROOT, 'prototypes'), os.path.join(out, 'prototypes'))
    shutil.copytree(os.path.join(DESIGN_SRC, 'prototypes'), os.path.join(out, 'prototypes'), dirs_exist_ok=True)
    for f in ['favicon.svg', '404.html']:
        shutil.copy(os.path.join(ROOT, f), out)
    for root, _, files in os.walk(os.path.join(out, 'prototypes')):
        html += [open(os.path.join(root, f), encoding='utf-8').read() for f in files if f.endswith('.html')]
    used = set(re.findall(r'(?:(?<![.\w])/|\.\./\.\./)assets/([^"\'()\s?#]+)', '\n'.join(html)))  # not ./assets/ (prototype-local)
    for a in sorted(used):
        src = os.path.join(ROOT, 'assets', a)
        if not os.path.exists(src):
            src = os.path.join(DESIGN_SRC, 'assets', a)
        os.makedirs(os.path.dirname(os.path.join(out, 'assets', a)), exist_ok=True)
        shutil.copy(src, os.path.join(out, 'assets', a))
    open(os.path.join(out, 'vercel.json'), 'w').write(
        '{\n  "cleanUrls": true,\n  "trailingSlash": false,\n  "headers": [{"source": "/(.*)", "headers": [{"key": "X-Robots-Tag", "value": "noindex, nofollow"}]}]\n}\n')
    open(os.path.join(out, 'robots.txt'), 'w').write('User-agent: *\nDisallow:\n')
    print(f'sites/design (design, {DESIGN_DOMAIN or "address not set yet"}) built, {len(used)} assets')

VERSIONS = {
    '': ('main site (startup)', [], {}),          # the public root: indexable
    '48217': ('startup, hidden copy', [], {}),
    '90563': ('enterprise', ENT_ALL, ENT_PAGE, enterprise_post, ['luxe-lips', 'plantsnap', 'story-of-lola']),
}

def paths(t, code):
    base = '/' + code + '/' if code else '/'
    t = re.sub(r'(href|src)="(?:\./)?(assets|prototypes)/', r'\1="/\2/', t)
    t = re.sub(r'url\((["\']?)(?:\./)?assets/', r'url(\1/assets/', t)
    t = t.replace('href="favicon.svg"', 'href="/favicon.svg"')
    t = re.sub(r'href="(?:\./)?([a-z0-9-]+\.html)(#[^"]*)?"', lambda m: f'href="{base}{"" if m.group(1)=="index.html" else m.group(1)}{m.group(2) or ""}"', t)
    t = re.sub(r'href="\./(#[^"]*)?"', lambda m: f'href="{base}{m.group(1) or ""}"', t)
    return t

def main():
    bad = []
    for code, spec in VERSIONS.items():
        name, allmap, pagemap = spec[:3]
        post = spec[3] if len(spec) > 3 else None
        skip = spec[4] if len(spec) > 4 else []
        out = os.path.join(ROOT, code) if code else ROOT; os.makedirs(out, exist_ok=True)
        for p in PAGES:
            if p in skip:
                continue
            t = open(os.path.join(SRC, p + '.html'), encoding='utf-8').read()
            for a, b in allmap:
                t = t.replace(a, b)
            for a, b in pagemap.get(p, []):
                if a not in t: bad.append(f'{name}/{p}: {a[:70]}')
                t = t.replace(a, b)
            t = paths(t, code)
            if post:
                t = post(p, t)
            if code:
                t = t.replace('<meta name="viewport"', '<meta name="robots" content="noindex, nofollow">\n<meta name="viewport"', 1)
            open(os.path.join(out, p + '.html'), 'w', encoding='utf-8').write(t)
        print(f'/{code} ({name}) built')
    build_product()
    build_design()
    if bad:
        print('Source text changed, update the map:\n  ' + '\n  '.join(bad)); sys.exit(1)

if __name__ == '__main__':
    main()
