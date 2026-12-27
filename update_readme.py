import json
import os
import urllib.request
from datetime import datetime, timezone

USER = os.environ.get("GITHUB_REPOSITORY_OWNER", "ThePerspicacious")
TOKEN = os.environ.get("GITHUB_TOKEN", "")

def get_contrib_count():
    if not TOKEN:
        return 983
    query = '{"query":"query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions}}}}","variables":{"u":"' + USER + '"}}'
    req = urllib.request.Request(
        "https://api." + "github.com",
        data=query.encode("utf-8"),
        headers={"Authorization": f"bearer {TOKEN}", "Content-Type": "application/json", "User-Agent": "Mozilla/5.0"}
    )
    try:
        with urllib.request.urlopen(req, timeout=10) as res:
            data = json.loads(res.read().decode())
            return data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["totalContributions"]
    except Exception:
        return 983

total_contribs = get_contrib_count()
now = datetime.now(timezone.utc)
date_str = now.strftime("%b %d, %Y")
sol_day = now.toordinal() - 739000

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 240" width="100%">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#070913"/>
      <stop offset="65%" stop-color="#0f152b"/>
      <stop offset="100%" stop-color="#19223c"/>
    </linearGradient>
    <radialGradient id="earthGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="#38bdf8" stop-opacity="0"/>
    </radialGradient>
    <style>
      .star1 {{ animation: twinkle 2.8s ease-in-out infinite; }}
      .star2 {{ animation: twinkle 3.7s ease-in-out infinite 1.1s; }}
      .star3 {{ animation: twinkle 4.3s ease-in-out infinite 0.5s; }}
      .astro {{ animation: moonWalk 18s linear infinite; }}
      .bob {{ animation: moonBounce 1.1s ease-in-out infinite; }}
      .flag {{ animation: wave 2.2s ease-in-out infinite alternate; transform-origin: 650px 155px; }}
      @keyframes twinkle {{ 0%, 100% {{ opacity: 0.9; }} 50% {{ opacity: 0.15; }} }}
      @keyframes moonWalk {{ 0% {{ transform: translateX(-60px); }} 100% {{ transform: translateX(840px); }} }}
      @keyframes moonBounce {{ 0%, 100% {{ transform: translateY(0px); }} 50% {{ transform: translateY(-7px); }} }}
      @keyframes wave {{ 0% {{ transform: skewY(-3deg); }} 100% {{ transform: skewY(4deg); }} }}
      .hud {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; fill: #94a3b8; font-size: 11px; }}
      .title {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; fill: #e2e8f0; font-size: 13px; font-weight: bold; }}
    </style>
  </defs>

  <rect width="800" height="240" rx="12" fill="url(#sky)"/>

  <circle class="star1" cx="70" cy="35" r="1.5" fill="#fff"/>
  <circle class="star2" cx="150" cy="65" r="1.2" fill="#cbd5e1"/>
  <circle class="star3" cx="240" cy="28" r="1.8" fill="#fef08a"/>
  <circle class="star1" cx="340" cy="52" r="1.3" fill="#fff"/>
  <circle class="star2" cx="430" cy="22" r="1.6" fill="#bae6fd"/>
  <circle class="star3" cx="510" cy="70" r="1.2" fill="#fff"/>
  <circle class="star1" cx="720" cy="35" r="1.7" fill="#fef08a"/>
  <circle class="star2" cx="760" cy="80" r="1.3" fill="#fff"/>

  <circle cx="620" cy="68" r="46" fill="url(#earthGlow)"/>
  <circle cx="620" cy="68" r="24" fill="#1d4ed8"/>
  <path d="M608,58 Q618,52 626,60 T634,74 Q622,82 612,72 Z" fill="#34d399" opacity="0.85"/>
  <path d="M602,72 Q608,68 614,76 T606,84 Z" fill="#34d399" opacity="0.75"/>
  <path d="M600,56 A24,24 0 0,0 638,82 A20,20 0 0,1 600,56 Z" fill="#090d16" opacity="0.55"/>

  <path d="M0,185 Q180,162 390,178 T800,172 L800,240 L0,240 Z" fill="#1e293b"/>
  <path d="M0,196 Q240,180 490,194 T800,188 L800,240 L0,240 Z" fill="#334155"/>
  <ellipse cx="140" cy="205" rx="26" ry="6" fill="#1e293b"/>
  <ellipse cx="360" cy="214" rx="38" ry="8" fill="#1e293b"/>
  <ellipse cx="560" cy="202" rx="22" ry="5" fill="#1e293b"/>
  <ellipse cx="710" cy="212" rx="30" ry="7" fill="#1e293b"/>

  <line x1="650" y1="142" x2="650" y2="186" stroke="#cbd5e1" stroke-width="2"/>
  <g class="flag">
    <rect x="651" y="143" width="24" height="14" rx="1" fill="#38bdf8"/>
    <rect x="655" y="147" width="6" height="6" fill="#0f172a"/>
  </g>

  <g class="astro">
    <g class="bob">
      <rect x="14" y="148" width="6" height="14" rx="2" fill="#94a3b8"/>
      <rect x="20" y="146" width="14" height="18" rx="4" fill="#f8fafc"/>
      <rect x="23" y="150" width="8" height="6" rx="1" fill="#38bdf8"/>
      <circle cx="27" cy="138" r="9" fill="#f8fafc"/>
      <rect x="23" y="134" width="10" height="7" rx="3" fill="#0f172a"/>
      <rect x="25" y="135" width="4" height="2" rx="1" fill="#7dd3fc"/>
      <rect x="21" y="164" width="5" height="10" rx="2" fill="#e2e8f0"/>
      <rect x="28" y="164" width="5" height="10" rx="2" fill="#cbd5e1"/>
    </g>
  </g>

  <text x="24" y="34" class="title">LUNAR OUTPOST // @{USER.upper()}</text>
  <text x="24" y="54" class="hud">SOL {sol_day} • {total_contribs} CONTRIBUTIONS • SYNCED {date_str.upper()}</text>
</svg>
'''

with open("lunar-outpost.svg", "w", encoding="utf-8") as f:
    f.write(svg)

with open("README.md", "w", encoding="utf-8") as f:
    f.write('<div align="center">\n  <img src="./lunar-outpost.svg" alt="Lunar Outpost Astronaut" />\n</div>\n')
