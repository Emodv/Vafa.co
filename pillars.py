"""The 2027 owner page. The flywheel, owner guide and structured list use the same order."""
from html import escape
from typing import NamedTuple


class Pillar(NamedTuple):
    slug: str
    label: str
    name: str
    brand: str
    text: str
    action: str
    url: str
    icon: str


PILLARS = [
    Pillar('customers', 'Customers', 'Marketing & sales', 'Banoo Marketing',
           'Banoo attracts customers through search and ads, then helps your team turn more calls and quotes into signed orders.',
           'Explore Banoo', 'https://banoo.marketing/',
           'M5 26V16m7 10V12m7 14v-8m7 8V9M3 11l9-7 7 7 9-8m-7 0h7v7'),
    Pillar('capital', 'Capital', 'Working capital', 'Canada Business Loan',
           'Explore business loans and lines of credit for inventory, payroll or unpaid invoices. Canada Business Loan connects you with lenders. It doesn’t lend directly.',
           'Explore financing', 'https://canadabusinessloan.ca/',
           'M4 8a12 5 0 1 0 24 0 12 5 0 1 0-24 0M4 8v15c0 7 24 7 24 0V8M4 15.5c0 7 24 7 24 0'),
    Pillar('space', 'Space', 'Commercial space', 'Real estate',
           'Find a warehouse or office to lease or buy in the GTA. Start with what you need the space to do, from loading trucks to bringing a growing team together.',
           'Emad Vafaei, Broker', 'https://foresthillyorkville.com/agents/emad-vafa',
           'M3 28V11l13-7 13 7v17H3ZM9 28V14h14v14M10 19h12m-12 5h12'),
    Pillar('insurance', 'Benefits', 'Employee benefits', 'Insurance',
           'I’m working toward my insurance licence through the LLQP. I plan to help employers compare group benefits for their teams once I’m licensed.',
           '', '', 'M16 3l11 4v8c0 7-5 11-11 14C10 26 5 22 5 15V7zM11 15l4 4 7-8'),
    Pillar('consulting', 'Strategy', 'Business consulting', 'Vafa.co',
           'Vafa.co is home to my holding company and consulting practice. For business development, we start with your margins and capacity, then decide which customers to pursue and what to improve first.',
           'Work with Emod', '/advisory/',
           'M16 3a13 13 0 1 0 0 26 13 13 0 1 0 0-26M22 10l-4 8-8 4 4-8z'),
]


def flywheel():
    # Real links: touch, keyboard and no-JavaScript navigation all work the same way.
    arcs = ''.join(f'<path transform="rotate({i*72} 200 200)" d="M253 60A150 150 0 0 1 317 106" marker-end="url(#fly-arrow)"/>'
                   for i in range(len(PILLARS)))
    nodes = ''.join(f'''<a class="fw-point fw-{p.slug}" href="#{p.slug}" aria-label="{escape(p.name)}{' (coming soon)' if not p.url else ''}">
        <svg viewBox="0 0 32 32" aria-hidden="true"><path d="{p.icon}"/></svg>
        <span>{p.label}</span>{' <small>Soon</small>' if not p.url else ''}
      </a>''' for p in PILLARS)
    return f'''<nav class="fw" aria-label="Business flywheel: jump to a pillar">
      <svg class="fw-art" viewBox="0 0 400 400" aria-hidden="true">
        <defs>
          <marker id="fly-arrow" viewBox="0 0 10 10" markerHeight="7" markerWidth="7" refX="8" refY="5" orient="auto">
            <path d="M0 0L10 5 0 10 2.5 5Z" fill="currentColor"/>
          </marker>
          <pattern id="fw-grain" width="4" height="4" patternUnits="userSpaceOnUse" patternTransform="rotate(36)">
            <path d="M0 0V4" stroke="#879886" stroke-width="1.2" opacity=".35"/>
          </pattern>
        </defs>
        <circle cx="200" cy="200" r="191" fill="none" stroke="var(--ev-line)" stroke-dasharray=".8 4"/>
        <circle cx="200" cy="200" r="118" fill="url(#fw-grain)"/>
        <circle cx="200" cy="200" r="100" fill="var(--ev-paper)"/>
        <circle cx="200" cy="200" r="93" fill="var(--ev-sage)"/>
        <g fill="none" stroke="currentColor" stroke-width="1.25">{arcs}</g>
      </svg>
      <span class="fw-core" aria-hidden="true">Your <br><em>business</em></span>
      {nodes}
    </nav>'''


def owner_page():
    rows = []
    for i, p in enumerate(PILLARS, 1):
        if p.url:
            action = f'<a class="ev-link" href="{p.url}">{escape(p.action)} <svg aria-hidden="true" width="13" height="13" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 13 13 3M3 3h10v10"/></svg></a>'
            if p.slug == 'space':
                action += ' <small>Forest Hill Real Estate Inc., Brokerage <br>Yorkville</small>'
        else:
            action = '<span class="vp-soon">Coming soon</span>'
        rows.append(f'''<article class="vp-row" id="{p.slug}" tabindex="-1">
          <div class="vp-name"><p class="ev-kicker">0{i} · {escape(p.brand)}</p>
            <h2>{escape(p.name)}</h2></div>
          <p>{escape(p.text)}</p>
          <div class="vp-action">{action}</div>
        </article>''')
    return f'''<div class="vp">
      <section class="ev-wrap vp-hero">
        <div class="vp-intro">
          <p class="ev-kicker">2027 &nbsp; / &nbsp; Five pillars for business owners</p>
          <h1>More orders. <br><em>Now what?</em></h1>
          <p>You’ve won a big contract. Your supplier needs a deposit today. Your customer pays in 60 days.</p>
          <p>Before we spend another dollar on ads, let’s figure out what it’ll take to deliver the work you’ve won.</p>
          <a class="ev-button" href="https://cal.com/emodvafa/30min">Talk it through with Emod</a>
        </div>
        <div class="vp-visual">{flywheel()}
          <p>Choose a pillar to see how it works.</p>
        </div>
      </section>
      <section class="ev-wrap vp-list" id="pillars" aria-label="Five ways to grow your business">
        {''.join(rows)}
      </section>
      <section class="vp-example" id="contact">
        <div class="ev-wrap">
          <div><p class="ev-kicker">The flywheel in practice</p><h2>From one order <br>to <em>the next.</em></h2></div>
          <div><p>Take a cabinet shop that wins a hotel contract. The owner negotiates a deposit, checks whether a credit line could cover the remaining materials and rents space for assembly.</p>
          <p>After installation, the owner turns photos of the finished rooms into a case study. Now the next hotel can see exactly what the shop can deliver.</p>
          <a class="ev-link" href="mailto:Emod@Vafa.co">Emod@Vafa.co</a></div>
        </div>
      </section>
    </div>'''


def register(put):
    base = 'https://vafa.co/pillars/'
    schema = {
        '@type': 'ItemList', '@id': base + '#pillars', 'name': 'Five pillars for business owners',
        'numberOfItems': len(PILLARS),
        'itemListElement': [
            {'@type': 'ListItem', 'position': i, 'name': p.name + ('' if p.url else ' (coming soon)'),
             'description': p.text, 'url': base + '#' + p.slug}
            for i, p in enumerate(PILLARS, 1)
        ]
    }
    put('/pillars/', 'Five Pillars for Business Owners in 2027 | Emod Vafa',
        'Start with the problem in front of you: marketing and sales, working capital, commercial space or consulting. Employee benefits are coming soon.',
        owner_page(), schema)
