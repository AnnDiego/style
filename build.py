#!/usr/bin/env python3
"""Generate the Style site pages from looks.json.

To add a look later: add an entry to looks.json (and a sketch under
img/sketches/ if needed), then run `python3 build.py` and commit.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE = "/style"
LOOKS = json.loads((ROOT / "looks.json").read_text(encoding="utf-8"))["looks"]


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
    return f"""  <header class="top">
    <div class="top-inner">
      <a class="brand" href="{brand_href}">AnnDiegoStyle <span>style</span></a>
      <nav>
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
  <link rel="stylesheet" href="{BASE}/style.css?v=4">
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
      <article class="download">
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
    </section>

    <section id="shop" class="wrap">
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


def main() -> None:
    write_home()
    for look in LOOKS:
        write_look_page(look)
    print(f"Wrote home and {len(LOOKS)} look pages.")


if __name__ == "__main__":
    main()
