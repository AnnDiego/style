#!/usr/bin/env python3
"""Generate the Style site pages from looks.json.

To add a look later: add an entry to looks.json (and a sketch under
img/sketches/ if needed), then run `python3 build.py` and commit.
Jump Start 2027 shop pages live under jump-start-2027/ and are driven by
jump-start-2027.json.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE = "/style"
LOOKS = json.loads((ROOT / "looks.json").read_text(encoding="utf-8"))["looks"]
JUMP = json.loads((ROOT / "jump-start-2027.json").read_text(encoding="utf-8"))
JUMP_BASE = f"{BASE}/jump-start-2027"


def esc(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def header(active: str | None = None, prefix: str = "") -> str:
    """prefix is unused; all nav uses the site base so sub-pages work."""
    brand_href = f"{BASE}/"
    team = f"{BASE}/#team"
    capsule = f"{BASE}/#capsule"
    shop = f"{BASE}/#shop"
    getting_started = f"{BASE}/getting-started/"
    meta_muse = f"{BASE}/meta-muse/"
    gs_current = ' aria-current="page"' if active == "getting-started" else ""
    mm_current = ' aria-current="page"' if active == "meta-muse" else ""
    return f"""  <header class="top">
    <div class="top-inner">
      <a class="brand" href="{brand_href}">AnnDiegoStyle <span>style</span></a>
      <nav>
        <a href="{getting_started}"{gs_current}>Getting Started</a>
        <a href="{meta_muse}"{mm_current}>Meta's Muse</a>
        <a href="{team}">Style Team</a>
        <a href="{capsule}">Capsule</a>
        <a href="{shop}">Shop</a>
      </nav>
    </div>
  </header>"""


def footer() -> str:
    return f"""  <footer>
    <div class="wrap">
      <p class="credit">Made by AnnDiegoStyle (@anndiegostyle)</p>
      <p class="copyright">© 2026 AnnDiegoStyle. All rights reserved.</p>
      <p class="ig">
        <a href="https://www.instagram.com/anndiegostyle/">@anndiegostyle</a>
        <span class="url"><a href="https://www.instagram.com/anndiegostyle/">instagram.com/anndiegostyle</a></span>
      </p>
    </div>
  </footer>"""


def head(title: str, extra: str = "") -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex">
  <title>{esc(title)}</title>
  <link rel="stylesheet" href="{BASE}/style.css?v=6">
{extra}</head>
"""


def redirect_script() -> str:
    slugs = ", ".join(json.dumps(look["slug"]) for look in LOOKS)
    return f"""  <script>
    (function () {{
      var slugs = [{slugs}];
      function go() {{
        var id = (location.hash || "").replace(/^#/, "");
        if (slugs.indexOf(id) !== -1) {{
          location.replace("{BASE}/" + id + "/");
        }}
      }}
      go();
      window.addEventListener("hashchange", go);
    }})();
  </script>
"""


def card_title(look: dict) -> str:
    return look.get("card_title") or look["title"]


def look_tiles() -> str:
    tiles = []
    for look in LOOKS:
        title = esc(card_title(look))
        href = f"{BASE}/{look['slug']}/"
        src = f"{BASE}/img/sketches/{look['sketch']}"
        alt = esc(look.get("alt") or "")
        tiles.append(
            f"""        <a class="look-tile" href="{href}">
          <div class="sketch-wrap">
            <img src="{src}" alt="{alt}">
          </div>
          <h3>{title}</h3>
        </a>"""
        )
    return "\n\n".join(tiles)


def shop_block(look: dict) -> str:
    links = look.get("links") or []
    if links:
        items = []
        for link in links:
            label = esc(link.get("label") or "")
            name = esc(link.get("name") or link.get("text") or "")
            href = esc(link["href"])
            label_html = f'<span class="shop-label">{label}</span>' if label else ""
            items.append(
                f"""          <li>
            {label_html}
            <a href="{href}">{name}</a>
          </li>"""
            )
        heading = esc(look.get("shop_heading") or "Shop this look")
        return (
            f'      <p class="shop-this">{heading}</p>\n'
            '      <ul class="shop-list">\n'
            + "\n".join(items)
            + "\n      </ul>\n"
            '      <p class="shop-note">Prices and stock change fast.</p>'
        )
    return (
        '      <p class="coming">Shop links coming soon.</p>\n'
        f'      <p class="nudge"><a href="{BASE}/#capsule">Get the full capsule</a> for the complete look.</p>'
    )


def write_home() -> None:
    html = f"""{head("AnnDiegoStyle Style System", redirect_script())}<body>
{header()}

  <main id="top">
    <section class="hero wrap">
      <p class="eyebrow">a sketchbook lookbook</p>
      <h1>The AnnDiegoStyle<br>Style System</h1>
      <div class="brand-marks" aria-hidden="true">
        <img src="/style/img/sketches/heart.svg" alt="" width="40" height="40" style="width:40px;height:40px">
        <img src="/style/img/sketches/rain-cloud.svg" alt="" width="40" height="40" style="width:40px;height:40px">
        <img src="/style/img/sketches/butterfly.svg" alt="" width="40" height="40" style="width:40px;height:40px">
      </div>
      <p class="lede">Capsules, free style bots, and shoppable boards. Start with what is already in the closet, then shop only the real gaps.</p>
      <p>AnnDiegoStyle (<a href="https://www.instagram.com/anndiegostyle/">@anndiegostyle</a>) is the Instagram face.</p>
      <p class="start-links"><span class="sl">New here? <a href="{BASE}/getting-started/">Getting Started</a></span> <span class="sl">Using Meta's Muse? <a href="{BASE}/meta-muse/">How to adapt the system</a></span></p>
    </section>

    <section id="team" class="wrap">
      <h2>Meet your Style Team</h2>
      <div class="rule"></div>
      <p class="section-intro">This capsule works with two free Grok Bot templates.</p>
      <div class="team-grid">
        <article class="card">
          <span class="role">Zoe</span>
          <h3>Personal Stylist</h3>
          <p>A Grok Bot that dresses you from what you already own, picks looks for your day, and works from capsule modules like this one.</p>
          <p class="dir-link"><a href="https://grok-bot.directory/bots/zoe-personal-stylist">Open Zoe in the Grok Bot Directory</a></p>
        </article>
        <article class="card">
          <span class="role">Muse</span>
          <h3>Closet Curator</h3>
          <p>A Grok Bot that hunts pieces to fill real gaps in your sizes and checks stock.</p>
          <p class="dir-link"><a href="https://grok-bot.directory/bots/muse-closet-curator">Open Muse in the Grok Bot Directory</a></p>
        </article>
      </div>
    </section>

    <section id="capsule" class="wrap">
      <article class="download has-cover">
        <img class="capsule-cover" src="/style/img/capsules/jump-start-2027-cover.jpg" alt="Jump Start 2027 Capsule cover: Athletic + Athleisure, 16 slots for a fresh start" width="600" height="776" loading="lazy">
        <div>
          <p class="eyebrow" style="margin:0 0 0.15rem">Jump Start 2027 Capsule <span style="font-style:italic">&middot; new</span></p>
          <h2>Download the lookbook</h2>
          <div class="rule"></div>
          <p>A style brief for the new year: Athletic + Athleisure, 16 slots. The PDF is for reading. Attach jump-start-2027-capsule.md (included in the download) to Zoe's chat and say to use it as the Jump Start 2027 Capsule brief.</p>
          <p class="fine">Closet first, shopping second. Fill each slot from what you already own, then shop only the real gaps. Includes a printable Closet Check-In Intake Checklist.</p>
        </div>
        <div>
          <a class="btn" href="https://payhip.com/b/sc1hx">Download &mdash; free / pay what you want</a>
          <p class="fine" style="margin-top:0.45rem">Jump Start 2027: pay what you wish.</p>
        </div>
      </article>

      <article class="download hilo" style="margin-top:1.25rem">
        <div>
          <p class="eyebrow" style="margin:0 0 0.15rem">Jump Start 2027 Capsule &middot; JS-16 Matching set (optional)</p>
          <h2>Hi / lo set pairing</h2>
          <div class="rule"></div>
          <p><strong>Lo &middot; budget pick:</strong> Old Navy Dynamic Fleece track set, Dusk Navy. <a href="https://oldnavy.gap.com/browse/product.do?pid=1184692022">Full-Zip Track Jacket</a> and <a href="https://oldnavy.gap.com/browse/product.do?pid=1184697022">Track Pants</a>, $49.99 each, XS&ndash;4X.</p>
          <p><strong>Hi &middot; splurge pick:</strong> Vuori Blue Coast Heather set, $110.00 per piece, $220.00 for the set (regular price). <a href="https://vuoriclothing.com/products/womens-halo-modern-pullover-hoodie-blue-coast-heather">Vuori Women&rsquo;s Halo Modern Pullover Hoodie, Blue Coast Heather</a> ($110.00) and <a href="https://vuoriclothing.com/products/womens-performance-jogger-blue-coast-heather">Vuori Women&rsquo;s Performance Jogger (Regular inseam), Blue Coast Heather</a> ($110.00).</p>
          <p class="fine">Sizing note: Vuori runs XXS&ndash;XXL only, with no 2X&ndash;4X plus run. Links checked Dec 25, 2026.</p>
        </div>
        <img class="hilo-preview" src="/style/img/capsules/jump-start-2027-hilo.jpg" alt="Lookbook page: the matching set, hi / lo. Lo budget pick, Old Navy Dusk Navy track jacket and track pants; hi splurge pick, Vuori Blue Coast Heather hoodie and jogger" width="1000" height="1294" loading="lazy">
      </article>
    </section>

    <section id="shop" class="wrap">
      <div class="shop-head">
        <h2>Shop the Jump Start 2027 Capsule</h2>
        <div class="rule"></div>
        <div class="swatches" aria-label="Jump Start 2027 palette">
{jump_swatches()}
        </div>
        <p class="section-intro">Open a look to see the shop links.</p>
      </div>

      <div class="looks">
{jump_tiles()}
      </div>
    </section>

    <section id="shop-holiday" class="wrap">
      <article class="download" style="margin-bottom:1.6rem">
        <div>
          <p class="eyebrow" style="margin:0 0 0.15rem">Holiday 2026 Capsule</p>
          <h2>Download the lookbook</h2>
          <div class="rule"></div>
          <p>A style brief for December. The PDF is for reading. Attach holiday-2026-capsule.md (included in the download) to Zoe's chat and say to use it as the Holiday 2026 Capsule brief.</p>
          <p class="fine">This is a capsule, not a calendar. Mix these pieces around your own days, plans and weather, right from your closet.</p>
        </div>
        <div>
          <a class="btn" href="https://payhip.com/b/Dcm1V">Download — free / pay what you want</a>
          <p class="fine" style="margin-top:0.45rem">Holiday 2026 launch: pay what you wish this season.</p>
        </div>
      </article>

      <div class="shop-head">
        <h2>Shop the Holiday Capsule</h2>
        <div class="rule"></div>
        <div class="swatches" aria-label="Holiday palette">
          <div class="sw"><div class="chip" style="background:#b3202a"></div><div class="sw-l">red</div></div>
          <div class="sw"><div class="chip" style="background:#d7263d"></div><div class="sw-l">bright red</div></div>
          <div class="sw"><div class="chip" style="background:#1f1a1a"></div><div class="sw-l">black</div></div>
          <div class="sw"><div class="chip" style="background:#fbf8f2"></div><div class="sw-l">white</div></div>
          <div class="sw"><div class="chip" style="background:#6e1e2f"></div><div class="sw-l">burgundy</div></div>
          <div class="sw"><div class="chip" style="background:#8c2f45"></div><div class="sw-l">berry</div></div>
          <div class="sw"><div class="chip" style="background:#e7a1b0"></div><div class="sw-l">pink</div></div>
          <div class="sw"><div class="chip" style="background:#f3cfd6"></div><div class="sw-l">blush</div></div>
          <div class="sw opt"><div class="chip" style="background:#2f5d46"></div><div class="sw-l">green</div></div>
          <div class="sw-note">*optional</div>
        </div>
        <p class="section-intro">Open a look to see the shop links.</p>
      </div>

      <div class="looks">
{look_tiles()}
      </div>
    </section>
  </main>

{footer()}
</body>
</html>
"""
    (ROOT / "index.html").write_text(html, encoding="utf-8")


def write_look_page(look: dict) -> None:
    slug = look["slug"]
    title = look["title"]
    blurb = look.get("blurb")
    page_dir = ROOT / slug
    page_dir.mkdir(exist_ok=True)
    blurb_html = f'      <p class="look-blurb">{esc(blurb)}</p>\n' if blurb else ""
    html = f"""{head(f"{title} — AnnDiegoStyle")}<body class="subpage">
{header()}

  <main class="wrap look-page">
    <p class="back"><a href="{BASE}/">Back to Style</a></p>
    <div class="look-hero">
      <div class="sketch-wrap">
        <img src="{BASE}/img/sketches/{esc(look['sketch'])}" alt="{esc(look.get('alt') or '')}">
      </div>
      <h1>{esc(title)}</h1>
{blurb_html.rstrip()}
    </div>
{shop_block(look)}
  </main>

{footer()}
</body>
</html>
"""
    (page_dir / "index.html").write_text(html, encoding="utf-8")



GUIDE_PAGES = [
    {
        "slug": "getting-started",
        "title": "Getting Started — AnnDiegoStyle",
        "eyebrow": "quick start",
        "h1": "Getting started with your Style Team",
        "body": """    <p class="pointer">Using Meta's Muse instead of Grok Bot? <a href="{BASE}/meta-muse/">Start here</a>.</p>

    <div class="guide">
      <p class="lede-left">Your Style Team is two free Grok Bots: Zoe, your personal stylist, and Muse, your closet curator.</p>

      <div class="team-grid">
        <article class="card">
          <span class="role">Zoe</span>
          <h3>Personal Stylist</h3>
          <p>Zoe dresses you from what you already own. Zoe builds a morning outfit board from your calendar and local weather, and adds an evening outfit when you have evening plans. Zoe never shops.</p>
        </article>
        <article class="card">
          <span class="role">Muse</span>
          <h3>Closet Curator</h3>
          <p>Muse hunts only the real gaps, the pieces you don't own yet, in your sizes, and checks stock.</p>
        </article>
      </div>

      <h2>Four steps to start</h2>
      <div class="rule"></div>
      <ol class="steps">
        <li>
          <h3>Get the capsule</h3>
          <p><a href="{BASE}/#capsule">Download the Holiday 2026 Capsule</a> from the Style System hub. The PDF is for reading; the .md file (holiday-2026-capsule.md) is the working brief.</p>
        </li>
        <li>
          <h3>Meet the bots</h3>
          <p>Attach holiday-2026-capsule.md to Zoe's chat and tell Zoe to use it as your Holiday 2026 Capsule brief. Using the Muse bot only? Hand Muse the same file as a shopping brief, with your sizes, palette and budget.</p>
        </li>
        <li>
          <h3>Tell them about you</h3>
          <p>Sizes, palette lean (red-forward, or the green alternative), budget, preferred stores, and your home zip code for weather. On first chat, each bot walks you through a short setup, so this is just the short version.</p>
        </li>
        <li>
          <h3>Show Zoe your closet</h3>
          <p>For each piece, send one of these: a flat-lay photo of the item, a product link (Zoe picks up the photo from the page), or a screen grab. Staples like a black tee just need telling.</p>
        </li>
      </ol>

      <h2>What arrives each morning</h2>
      <div class="rule"></div>
      <p>A themed board: the theme name, the weather, your own pieces, and an evening outfit when you have evening plans. The example boards in the capsule PDF are real boards Zoe made.</p>

      <h2>Retiring a piece</h2>
      <div class="rule"></div>
      <p>When something gets too big, worn, or stained, tell Muse. Muse finds a replacement in your size, and Zoe re-styles around it. That's the ongoing curation that keeps the team useful after the capsule.</p>

      <div class="promise">
        <p class="eyebrow">one promise</p>
        <p>Muse only adds anything to a cart or checks out after you OK the exact item, size and price. Reply like, maybe, or pass to each suggestion, and Muse learns your taste.</p>
      </div>

      <p class="next-link">Using Meta's Muse? <a href="{BASE}/meta-muse/">How to adapt the system to work with Meta's Muse</a></p>
    </div>
""",
    },
    {
        "slug": "meta-muse",
        "title": "Using Meta's Muse — AnnDiegoStyle",
        "eyebrow": "without Grok Bot",
        "h1": "How to adapt the system<br>to work with Meta's Muse",
        "body": """    <p class="pointer">Using Zoe and Muse on Grok Bot? See <a href="{BASE}/getting-started/">Getting Started</a>.</p>

    <div class="guide">
      <p class="lede-left">The Style System was built around two Grok Bots: Zoe, the personal stylist, and Muse, the closet curator. Meta's Muse can play both roles, but it's one assistant, not two bots, so a few things work differently. This page is the guide for running the capsule with Meta's Muse.</p>
      <p class="name-note"><strong>Two different Muses:</strong> on this site, "Muse" is the closet-curator Grok Bot. "Meta's Muse" is Meta's assistant. They're not the same.</p>

      <h2>The two hats</h2>
      <div class="rule"></div>
      <div class="team-grid">
        <article class="card">
          <span class="role">Zoe's hat</span>
          <h3>Stylist</h3>
          <p>Builds the morning outfit board from your calendar and local weather, styling only from pieces you own. Zoe never shops. If there's an evening event, Zoe builds a day outfit and an evening outfit.</p>
        </article>
        <article class="card">
          <span class="role">Muse's hat</span>
          <h3>Closet curator</h3>
          <p>Takes the gaps Zoe finds and hunts replacements. Muse asks for your preferred stores, sizes, preferences and budget first, learns from your like, maybe and pass notes, and only adds to a cart or checks out after you OK the exact item, size and price.</p>
        </article>
      </div>
      <p class="after-grid">With Meta's Muse, one assistant wears both hats. Ask Meta's Muse to say which hat is on when it switches.</p>

      <h2>Getting started with Meta's Muse</h2>
      <div class="rule"></div>
      <ol class="steps">
        <li>
          <h3>Send the capsule and a few starter pieces</h3>
          <p><a href="{BASE}/#capsule">Download the Holiday 2026 Capsule</a> and send Meta's Muse the .md or the PDF. For each closet piece, send a flat-lay photo, a product link (Meta's Muse picks up the photo from the page), or a screen grab. Staples, like a black tee, can just be named.</p>
        </li>
        <li>
          <h3>Answer the intake, once</h3>
          <p>Preferred stores, sizes, preferences and budget. Meta's Muse asks before hunting.</p>
        </li>
        <li>
          <h3>Each morning, say what's on</h3>
          <p>The morning board is built from your calendar and the weather. If Meta's Muse has calendar access, say so; otherwise just tell Meta's Muse in chat. You get a board, and any gaps go to Meta's Muse with the shopping hat on.</p>
        </li>
        <li>
          <h3>Retire pieces as they wear out</h3>
          <p>When a piece gets too big, worn, or stained, tell Meta's Muse, and Meta's Muse finds a replacement in your size.</p>
        </li>
      </ol>

      <h2>How the boards work</h2>
      <div class="rule"></div>
      <ul class="plain-list">
        <li><strong>Board titles:</strong> Muse titles each board with the capsule and the theme, with no date, for example "Holiday Capsule · Tree Shopping". The theme can be broader, like "Casual family", which Muse can apply to occasions such as tree shopping, cookie baking or a mall outing.</li>
        <li><strong>Five tiles</strong> (three on top, two on the bottom) with photos of your own items only, never stock photos. A piece with no photo yet shows as a labeled tile.</li>
        <li><strong>One loud thing per look;</strong> the rest stays quiet. The capsule's styling rules apply as written.</li>
        <li>The board is built from what Meta's Muse has on record. The more pieces logged, the more the boards vary.</li>
      </ul>

      <h2>What carries over, and what doesn't</h2>
      <div class="rule"></div>
      <div class="team-grid">
        <article class="card">
          <span class="role">carries over</span>
          <p>The capsule occasions, palette and styling rules, the approval rule, and retirements.</p>
        </article>
        <article class="card">
          <span class="role">doesn't carry over 1:1</span>
          <p>Zoe's and Muse's Grok Bot templates: their prompts and skills. Until those are included in the capsule download, the capsule .md, plus your corrections, is the working brief. Meta's Muse gets most of it right, but can misread things, so correct anything that drifts.</p>
        </article>
      </div>

      <div class="promise">
        <p class="eyebrow">the approval rule</p>
        <p>Meta's Muse only adds to a cart or checks out after you OK the exact item, size and price.</p>
      </div>

      <p class="disclaimer">This is an independent guide from AnnDiegoStyle. It isn't affiliated with or endorsed by Meta or xAI.</p>
    </div>
""",
    },
]


def write_guide_page(page: dict) -> None:
    slug = page["slug"]
    page_dir = ROOT / slug
    page_dir.mkdir(exist_ok=True)
    body = page["body"].replace("{BASE}", BASE)
    html = f"""{head(page["title"])}<body class="subpage">
{header(active=slug)}

  <main class="wrap guide-page">
    <p class="back"><a href="{BASE}/">Back to Style</a></p>
    <div class="guide-head">
      <p class="eyebrow">{page["eyebrow"]}</p>
      <h1>{page["h1"]}</h1>
      <div class="rule"></div>
    </div>
{body.rstrip()}
  </main>

{footer()}
</body>
</html>
"""
    (page_dir / "index.html").write_text(html, encoding="utf-8")


def jump_swatches() -> str:
    return "\n".join(
        f'          <div class="sw"><div class="chip" style="background:{esc(c["color"])}"></div>'
        f'<div class="sw-l">{esc(c["name"])}</div></div>'
        for c in JUMP["palette"]
    )


def jump_tiles() -> str:
    tiles = []
    for page in JUMP["pages"]:
        tiles.append(
            f"""        <a class="look-tile" href="{JUMP_BASE}/{page['slug']}/">
          <div class="sketch-wrap">
            <img src="{BASE}/img/sketches/{esc(page['sketch'])}" alt="{esc(page.get('alt') or '')}">
          </div>
          <h3>{esc(page.get('card_title') or page['title'])}</h3>
        </a>"""
        )
    return "\n\n".join(tiles)


def jump_notes(notes: list[str]) -> str:
    return "".join(f'      <p class="shop-note">{esc(n)}</p>\n' for n in notes)


def write_jump_page(page: dict) -> None:
    page_dir = ROOT / "jump-start-2027" / page["slug"]
    page_dir.mkdir(parents=True, exist_ok=True)
    blurbs = ""
    if page.get("blurb"):
        blurbs += f'      <p class="look-blurb">{esc(page["blurb"])}</p>\n'
    for note in page.get("notes_top") or []:
        blurbs += f'      <p class="look-blurb">{esc(note)}</p>\n'
    items = []
    for key in page["items"]:
        link = JUMP["items"][key]
        items.append(
            f"""          <li>
            <span class="shop-label">{esc(link['label'])}</span>
            <a href="{esc(link['href'])}">{esc(link['name'])}</a>
          </li>"""
        )
    coming = ""
    if page.get("coming"):
        coming = f'      <p class="coming">{esc(page["coming"])}</p>\n'
    html = f"""{head(f"{page['title']} — Jump Start 2027 — AnnDiegoStyle")}<body class="subpage">
{header()}

  <main class="wrap look-page">
    <p class="back"><a href="{BASE}/">Back to Style</a></p>
    <div class="look-hero">
      <div class="sketch-wrap">
        <img src="{BASE}/img/sketches/{esc(page['sketch'])}" alt="{esc(page.get('alt') or '')}">
      </div>
      <h1>{esc(page['title'])}</h1>
{blurbs.rstrip()}
    </div>
      <p class="shop-this">{esc(page.get('shop_heading') or 'Shop this look')}</p>
      <ul class="shop-list">
{"\n".join(items)}
      </ul>
{coming}{jump_notes(page.get('notes') or [])}      <p class="shop-note">Prices and stock were checked {esc(page.get('checked') or 'Dec 25, 2026')} and change with every sale.</p>
  </main>

{footer()}
</body>
</html>
"""
    (page_dir / "index.html").write_text(html, encoding="utf-8")


def main() -> None:
    write_home()
    for look in LOOKS:
        write_look_page(look)
    for page in GUIDE_PAGES:
        write_guide_page(page)
    for page in JUMP["pages"]:
        write_jump_page(page)
    print(
        f"Wrote home, {len(LOOKS)} look pages, {len(GUIDE_PAGES)} guide pages "
        f"and {len(JUMP['pages'])} Jump Start 2027 pages."
    )


if __name__ == "__main__":
    main()
