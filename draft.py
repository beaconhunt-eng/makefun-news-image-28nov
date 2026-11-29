#!/usr/bin/env python3
"""Draft generator for news-image-20261128, round 2 (NOT the final entry).

Fixes round 1: grid stories no longer duplicate their bold lead-in, all
bodies trimmed to fit, tighter vertical budget so the page fits 1024px.
Final entry files are written by hand afterwards.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "drafts")

LEADS = [
    {
        "num": "1", "kicker": "AFGHANISTAN — LEAD",
        "head": "10 killed at a school in Kunar",
        "body": "A blast at a mining-explosives depot beside a school in Asadabad kills 10 and wounds 110, most of them children. Officials blame negligence.",
        "src": "AP", "scene": "school",
    },
    {
        "num": "2", "kicker": "TAIWAN — LEAD",
        "head": "Taipei stays with the KMT",
        "body": "Chiang Wan-an is re-elected mayor of Taipei with 53.7% of the vote. The DPP flips Taichung and takes 10 of 22 city and county posts.",
        "src": "Reuters", "scene": "ballot",
    },
    {
        "num": "3", "kicker": "UKRAINE WAR — LEAD",
        "head": "Russia claims a record drone night: 1,246",
        "body": "Moscow says it downed 1,246 Ukrainian drones overnight, 400+ aimed at Moscow. Kyiv says it downed 141 of 162 Russian drones. The claim is unverified.",
        "src": "Reuters", "scene": "drones",
    },
]

# (region, place, body, source) — grid stories only; bodies kept short.
GRID = [
    ("EAST ASIA", "TAIWAN", "Voters decide a referendum on reversing the nuclear-free energy policy.", "Reuters"),
    ("EAST ASIA", "CHINA", "33 warplanes and 8 warships sent around Taiwan during the vote.", "Reuters"),
    ("EAST ASIA", "N. KOREA", "Kim calls for an expansion of the nuclear programme.", "Reports"),
    ("SOUTH ASIA", "INDIA", "Government proposes freezing Lok Sabha seat shares until 2051.", "Reports"),
    ("SOUTHEAST ASIA", "MYANMAR", "Airstrike on a wedding in Moe Bye kills 21, including 5 children.", "BBC / AFP"),
    ("SOUTHEAST ASIA", "MYANMAR", "A second strike on a market in Rakhine kills 9.", "AFP"),
    ("MIDDLE EAST", "SAUDI ARABIA", "Defences destroy a Houthi cruise missile aimed at Riyadh.", "Coalition"),
    ("MIDDLE EAST", "ISRAEL", "Netanyahu offers rival Eisenkot first turn as PM in a unity deal.", "Reuters"),
    ("MIDDLE EAST", "GAZA", "Israeli strike kills 2 MSF staff outside a Gaza City clinic; MSF toll 17.", "MSF"),
    ("MIDDLE EAST", "IRAN", "Steps up attacks on oil shipping in the Strait of Hormuz.", "Al-Monitor"),
    ("MIDDLE EAST", "GAZA", "19 Palestinians killed and 48 injured in Israeli attacks.", "Reports"),
    ("EUROPE — EAST", "UKRAINE", "Bans media reporting of strike damage and repair times.", "AFP"),
    ("EUROPE — EAST", "UKRAINE", "At least 10 people killed across the country in Russian strikes.", "AP"),
    ("EUROPE — EAST", "UKRAINE", "Zelensky criticises Trump's 'friendship' with Putin.", "Reuters"),
    ("EUROPE — EAST", "UKRAINE", "Air Force says it downed 141 of 162 Russian drones overnight.", "Ukraine AF"),
    ("EUROPE — EAST", "UKRAINE", "Zelensky says Russia is preparing a new mass strike in coming days.", "Reports"),
    ("EUROPE — WEST", "GERMANY", "Bundestag passes a \u20ac556bn 2027 budget; \u20ac210bn in new borrowing.", "Reuters"),
    ("EUROPE — WEST", "SPAIN", "Votes Sunday in a snap general election; the PP leads final polls.", "Reports"),
    ("EUROPE — WEST", "EUROPE", "EU budget talks collapse.", "Reports"),
    ("EUROPE — WEST", "CANARY ISLANDS", "At least 8 bodies found on a migrant boat.", "Reports"),
    ("AFRICA", "KENYA", "Cult leader Mackenzie guilty of manslaughter of 123 followers.", "Reuters / BBC"),
    ("NORTH AMERICA", "LOS ANGELES", "Magnitude 5.0 quake off Manhattan Beach; 40+ aftershocks.", "USGS"),
    ("NORTH AMERICA", "USA", "Black Friday online spending hits a record $13.1bn, up 11.1%.", "Adobe"),
    ("NORTH AMERICA", "USA", "Regulators shut United Fidelity Bank ($5.9bn), the biggest failure since April 2024.", "FDIC / CNN"),
    ("NORTH AMERICA", "USA", "Trump-backed World Liberty token falls about 50% overnight.", "Reuters"),
    ("LATIN AMERICA", "PERU", "Air Force helicopter crashes on a rescue mission in the VRAEM; 8 dead.", "AFP"),
    ("LATIN AMERICA", "PERU & ECUADOR", "El Ni\u00f1o floods force rescues and evacuations.", "Al Jazeera"),
    ("LATIN AMERICA", "MEXICO", "UN rapporteur Albanese arrives after Costa Rica bars her entry.", "Reuters"),
    ("OCEANIA", "VICTORIA", "Coalition landslide ends 12 years of Labor; Jess Wilson, 36, to be premier.", "Reuters / ABC"),
    ("OCEANIA", "VICTORIA", "One Nation wins its first lower-house seat, with about 21% of first preferences.", "ABC"),
    ("MARKETS & TECH", "MARKETS", "Stocks rally: S&P 500 +1.6%, Nasdaq +2.3%; gold $3,668.50, up 3.8%.", "Close, 28 Nov"),
    ("MARKETS & TECH", "USA", "Cyber Monday forecast at $15.1bn in US online spending.", "Adobe"),
    ("MARKETS & TECH", "USA", "Hackers breach Air Force Cloud One; Pentagon says key systems safe.", "Reports"),
    ("MARKETS & TECH", "GERMANY", "SAP weighs at least 10,000 job cuts in an AI restructuring.", "Bloomberg"),
    ("SPORT & CULTURE", "ENGLAND", "Brentford thrash Manchester United 4-0; Pochettino's home debut turns sour.", "Reuters"),
    ("SPORT & CULTURE", "BRITAIN", "Princess Kate climbs mountains and fights cancer in an intimate documentary.", "Reuters"),
    ("SPORT & CULTURE", "CANADA", "Top court largely upholds Quebec's ban on religious symbols for public servants.", "Reports"),
]

REGIONS = ["EAST ASIA", "SOUTH ASIA", "SOUTHEAST ASIA", "MIDDLE EAST",
           "EUROPE — EAST", "EUROPE — WEST", "AFRICA", "NORTH AMERICA",
           "LATIN AMERICA", "OCEANIA", "MARKETS & TECH", "SPORT & CULTURE"]

MAP = [
    "  ####   ######  ###    #######################           ",
    "  #####  ###########  ###  #########################      ",
    "   ####  ##########  #  ####  #########################   ",
    "    #########   ##  #######  #########################    ",
    "     #########  ##  ########  ###################         ",
    "      #########  #########  ####################          ",
    "       ######### #########  #################   #         ",
    "       ######### #########  #################   ##        ",
    "        ######### ########  ################             ",
    "         #####  ##########  ################              ",
    "          #####  ##########  ######                       ",
    "           ####  ##########  ####                        ",
    "            #####  #########  ####    ######              ",
    "             #####  #######  ########                     ",
    "             ######  #######  #########                   ",
    "             #######  #######  #######   ###               ",
    "              #######  ######   ########                  ",
    "              #######  ######   ########                  ",
    "               ######  ####    ########                   ",
    "               ######  ####    ########                   ",
    "                #####  ###     ####  #                    ",
    "                 ####              #                     ",
    "                 ###                                     ",
    "                 ##                                      ",
]

SCENES = {
    "school": """<svg viewBox="0 0 200 110" width="100%" height="100%">
<rect width="200" height="110" fill="#f3e2c2"/>
<path d="M0 78 L45 55 L90 78 L135 55 L200 80 L200 110 L0 110 Z" fill="#8a7a5c"/>
<rect x="62" y="52" width="76" height="42" fill="#fffdf6" stroke="#16130e" stroke-width="2"/>
<path d="M56 54 L100 30 L144 54 Z" fill="#a61e22" stroke="#16130e" stroke-width="2"/>
<rect x="72" y="62" width="12" height="12" fill="#2b4a6f"/><rect x="94" y="62" width="12" height="12" fill="#2b4a6f"/>
<rect x="116" y="62" width="12" height="12" fill="#2b4a6f"/>
<rect x="94" y="78" width="12" height="16" fill="#7a5a2e"/>
<circle cx="160" cy="22" r="10" fill="#e8e0cc" stroke="#8a7a5c" stroke-width="1.5"/>
<circle cx="172" cy="14" r="13" fill="#e8e0cc" stroke="#8a7a5c" stroke-width="1.5"/>
<circle cx="150" cy="12" r="7" fill="#e8e0cc" stroke="#8a7a5c" stroke-width="1.5"/>
</svg>""",
    "ballot": """<svg viewBox="0 0 200 110" width="100%" height="100%">
<rect width="200" height="110" fill="#dce8f2"/>
<rect x="28" y="46" width="104" height="50" fill="#c8102e" stroke="#16130e" stroke-width="2"/>
<rect x="28" y="46" width="104" height="13" fill="#ffffff"/>
<rect x="72" y="48" width="34" height="6" fill="#16130e"/>
<rect x="146" y="14" width="40" height="30" fill="#fffdf6" stroke="#16130e" stroke-width="2" transform="rotate(8 166 29)"/>
<path d="M152 28 L160 36 L180 20" stroke="#1e7d32" stroke-width="4" fill="none" transform="rotate(8 166 29)"/>
<circle cx="168" cy="86" r="17" fill="#2b4a6f"/><text x="168" y="91" font-size="12" fill="#fff" text-anchor="middle" font-family="sans-serif" font-weight="bold">53.7%</text>
</svg>""",
    "drones": """<svg viewBox="0 0 200 110" width="100%" height="100%">
<rect width="200" height="110" fill="#1d2a44"/>
<circle cx="20" cy="16" r="1.6" fill="#fff"/><circle cx="60" cy="10" r="1.4" fill="#fff"/><circle cx="120" cy="18" r="1.6" fill="#fff"/><circle cx="180" cy="12" r="1.4" fill="#fff"/><circle cx="150" cy="30" r="1.2" fill="#fff"/>
<text x="100" y="52" font-size="34" font-weight="900" fill="#f5c542" text-anchor="middle" font-family="sans-serif">1,246</text>
<text x="100" y="70" font-size="11" fill="#dce8f2" text-anchor="middle" font-family="sans-serif">DRONES CLAIMED DOWNED</text>
<g fill="#cfd8e6"><rect x="30" y="84" width="26" height="6" rx="3"/><rect x="38" y="80" width="10" height="14" rx="2"/><circle cx="28" cy="82" r="4"/><circle cx="58" cy="82" r="4"/>
<rect x="140" y="88" width="22" height="5" rx="2.5"/><rect x="147" y="85" width="8" height="11" rx="2"/><circle cx="138" cy="86" r="3.4"/><circle cx="164" cy="86" r="3.4"/></g>
<path d="M0 104 Q50 96 100 104 T200 104" stroke="#f5c542" stroke-width="2" fill="none"/>
</svg>""",
}


def map_svg():
    rows = []
    for r, line in enumerate(MAP):
        for c, ch in enumerate(line):
            if ch == "#":
                rows.append(f'<circle cx="{8 + c * 15.4}" cy="{6 + r * 4.6}" r="2.7" fill="#5a5245"/>')
    for x, y, n in [(8 + 37 * 15.4, 6 + 7 * 4.6, "1"),
                    (8 + 45 * 15.4, 6 + 7 * 4.6, "2"),
                    (8 + 32 * 15.4, 6 + 4 * 4.6, "3")]:
        rows.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="#a61e22"/>'
                    f'<text x="{x:.0f}" y="{y + 3.5:.0f}" font-size="11" font-weight="bold" fill="#fff" text-anchor="middle" font-family="sans-serif">{n}</text>')
    return ('<svg viewBox="0 0 870 116" width="100%" height="100%" preserveAspectRatio="none">'
            + "".join(rows) + "</svg>")


def build(v):
    cols = v["cols"]
    fs = v["story_px"]
    lead_h = v["lead_scene_h"]
    dark = v["header"] == "dark"
    head_bg = "#16130e" if dark else "#f7f1e3"
    head_fg = "#f7f1e3" if dark else "#16130e"
    date_fg = "#f5c542" if dark else "#a61e22"
    css = f"""
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  html, body {{ width:1024px; height:1024px; }}
  body {{ font-family:Georgia,'Times New Roman','Liberation Serif',serif; background:#f7f1e3; color:#16130e; padding:10px 24px 8px; }}
  .mast {{ background:{head_bg}; color:{head_fg}; text-align:center; padding:6px 10px 5px; {'border:2.5px solid #16130e;' if not dark else ''} }}
  .mast h1 {{ font-size:40px; line-height:1; font-weight:900; letter-spacing:1px; text-transform:uppercase; }}
  .mast .date {{ font-size:29px; line-height:1.1; font-weight:900; color:{date_fg}; letter-spacing:2px; margin-top:2px; }}
  .mast .sub {{ font-family:'Liberation Sans','DejaVu Sans',Arial,sans-serif; font-size:13px; margin-top:2px; }}
  .leads {{ display:flex; gap:9px; margin-top:8px; }}
  .lead {{ flex:1; border:2px solid #16130e; background:#fffdf6; padding:6px 9px 5px; }}
  .lead .num {{ font-family:'Liberation Sans',sans-serif; font-size:11.5px; font-weight:700; letter-spacing:1.5px; color:#a61e22; }}
  .lead .scene {{ height:{lead_h}px; margin-top:3px; border:1px solid #16130e; }}
  .lead h2 {{ font-size:20px; line-height:1.08; font-weight:900; margin-top:4px; }}
  .lead p {{ font-family:'Liberation Sans',sans-serif; font-size:13.5px; line-height:1.26; margin-top:3px; color:#2b271f; }}
  .lead p b {{ color:#a61e22; }}
  .mapband {{ display:flex; gap:10px; margin-top:8px; border-top:2.5px solid #a61e22; border-bottom:1.5px solid #16130e; padding:5px 2px; }}
  .mapband .map {{ flex:0 0 580px; height:72px; }}
  .mapband .tl {{ flex:1; font-family:'Liberation Sans',sans-serif; font-size:13px; line-height:1.42; }}
  .mapband .tl b {{ color:#a61e22; }}
  .mapband .tl .ck {{ font-size:12px; color:#3d382e; }}
  .grid {{ display:grid; grid-template-columns:repeat({cols}, 1fr); gap:7px 10px; margin-top:8px; }}
  .reg {{ border-top:2px solid #16130e; padding:4px 2px 0; }}
  .reg h3 {{ font-family:'Liberation Sans',sans-serif; font-size:12.5px; font-weight:700; letter-spacing:1.5px; color:#a61e22; text-transform:uppercase; }}
  .reg p {{ font-family:'Liberation Sans',sans-serif; font-size:{fs}px; line-height:1.22; margin-top:2.5px; color:#2b271f; }}
  .reg p b {{ color:#16130e; }}
  .reg p i {{ font-style:normal; color:#6b6355; font-size:0.86em; }}
  .foot {{ margin-top:7px; text-align:center; font-family:'Liberation Sans',sans-serif; font-size:12px; letter-spacing:0.5px; color:#3d382e; border-top:1.5px solid #16130e; padding-top:4px; }}
"""
    leads_html = "".join(
        f'<div class="lead"><div class="num">{L["num"]} &middot; {L["kicker"]}</div>'
        f'<div class="scene">{SCENES[L["scene"]]}</div><h2>{L["head"]}</h2>'
        f'<p>{L["body"]} <b>— {L["src"]}</b></p></div>' for L in LEADS)
    map_html = ""
    if v["map"]:
        map_html = ('<div class="mapband"><div class="map">' + map_svg() + "</div>"
            '<div class="tl"><b>WHERE IT HAPPENED — 28 NOV, UTC</b><br>'
            '05:30 Kunar blast &middot; 07:00 Victoria polls close<br>'
            '08:00 Taiwan polls close &middot; 17:30 LA quake<br>'
            '<span class="ck">DATE CHECK: Sat 28 Nov 2026 — day 332 of 2026, 33 days left.</span></div></div>')
    regs = []
    for r in REGIONS:
        items = [g for g in GRID if g[0] == r]
        if not items:
            continue
        ps = "".join(f'<p><b>{place}:</b> {body} <i>({s})</i></p>'
                     for _, place, body, s in items)
        regs.append(f'<div class="reg"><h3>{r} &middot; {len(items)}</h3>{ps}</div>')
    grid_html = '<div class="grid">' + "".join(regs) + "</div>"
    total = len(GRID) + len(LEADS)
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><style>{css}</style></head>
<body>
<div class="mast"><h1>The World in One Day</h1>
<div class="date">Saturday, 28 November 2026</div>
<div class="sub">{total} stories &middot; 12 regions &middot; Every story happened or was first reported on 28 November 2026</div></div>
<div class="leads">{leads_html}</div>
{map_html}
{grid_html}
<div class="foot">Sources: AP &middot; Reuters &middot; BBC &middot; AFP &middot; USGS &middot; Adobe Analytics &middot; FDIC &middot; MSF &middot; Al Jazeera &middot; Al-Monitor &middot; Bloomberg &middot; ABC &middot; Ukraine Air Force &middot; Claims marked unverified could not be independently confirmed.</div>
</body></html>"""


VARIANTS = {
    "v1": {"cols": 3, "story_px": 13, "lead_scene_h": 76, "map": True, "header": "light"},
    "v2": {"cols": 4, "story_px": 12.5, "lead_scene_h": 72, "map": True, "header": "light"},
    "v3": {"cols": 3, "story_px": 13.5, "lead_scene_h": 84, "map": False, "header": "light"},
    "v4": {"cols": 3, "story_px": 13, "lead_scene_h": 76, "map": True, "header": "dark"},
    "v5": {"cols": 3, "story_px": 13, "lead_scene_h": 60, "map": True, "header": "light"},
    "v6": {"cols": 4, "story_px": 13, "lead_scene_h": 84, "map": False, "header": "dark"},
}

if __name__ == "__main__":
    for name, v in VARIANTS.items():
        d = os.path.join(OUT, name)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "design.html"), "w") as f:
            f.write(build(v))
        print(name, "cols", v["cols"], "map", v["map"], "header", v["header"])
