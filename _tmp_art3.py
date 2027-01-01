from pathlib import Path
base = Path('src/assets/art')
def w(name, svg):
    (base / f'{name}.svg').write_text(svg.strip(), encoding='utf-8')
    print('wrote', name)

# ---------- HATTER ----------
w('hatter', r"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
<defs>
  <radialGradient id="bg" cx="50%" cy="30%" r="75%"><stop offset="0%" stop-color="#fff6e6"/><stop offset="100%" stop-color="#ead9b8"/></radialGradient>
  <linearGradient id="hat" x1="0" y1="0" x2="0.2" y2="1"><stop offset="0%" stop-color="#5a6a5a"/><stop offset="100%" stop-color="#2f3a2f"/></linearGradient>
  <linearGradient id="band" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#d06a9a"/><stop offset="100%" stop-color="#9a3f6a"/></linearGradient>
  <radialGradient id="skin" cx="45%" cy="35%" r="65%"><stop offset="0%" stop-color="#ffe8d0"/><stop offset="100%" stop-color="#efc9a8"/></radialGradient>
  <linearGradient id="coat" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#7a5a8a"/><stop offset="100%" stop-color="#4a3458"/></linearGradient>
  <filter id="s" x="-5%" y="-5%" width="110%" height="130%"><feDropShadow dx="0" dy="2" stdDeviation="2" flood-color="#000" flood-opacity=".18"/></filter>
</defs>
<rect width="200" height="200" rx="18" fill="url(#bg)"/>
<!-- hat -->
<g filter="url(#s)">
  <ellipse cx="100" cy="88" rx="62" ry="14" fill="url(#hat)" stroke="#1e261e" stroke-width="1.8"/>
  <path d="M58 88V44c0-8 18-16 42-16s42 8 42 16v44" fill="url(#hat)" stroke="#1e261e" stroke-width="1.8"/>
  <ellipse cx="100" cy="44" rx="42" ry="12" fill="#4a5a4a" stroke="#1e261e" stroke-width="1.5"/>
  <rect x="58" y="70" width="84" height="14" fill="url(#band)"/>
  <!-- 10/6 card -->
  <g transform="translate(126 52) rotate(12)">
    <rect x="0" y="0" width="22" height="30" rx="2" fill="#fffaf0" stroke="#c9b88a" stroke-width="1"/>
    <text x="4" y="12" font-size="9" font-family="Georgia,serif" fill="#2a2a2a" font-weight="700">10/6</text>
  </g>
  <!-- peacock feather -->
  <path d="M66 78c-8-20-10-38-4-52" fill="none" stroke="#6a8a4a" stroke-width="2"/>
  <ellipse cx="60" cy="24" rx="6" ry="10" fill="#4a9a7a" stroke="#2f6a5a" stroke-width="1"/>
  <ellipse cx="60" cy="24" rx="3" ry="6" fill="#7ad0b0"/>
  <ellipse cx="60" cy="25" rx="1.8" ry="3" fill="#2a4a6a"/>
</g>
<!-- face -->
<g filter="url(#s)">
  <ellipse cx="100" cy="122" rx="28" ry="30" fill="url(#skin)" stroke="#d4a882" stroke-width="1.4"/>
  <!-- orange hair sides -->
  <path d="M72 112c-6 4-10 14-8 24 4-6 6-14 8-20z" fill="#e07a3a"/>
  <path d="M128 112c6 4 10 14 8 24-4-6-6-14-8-20z" fill="#e07a3a"/>
  <path d="M78 100c6-6 14-10 22-10s16 4 22 10" fill="none" stroke="#d06a2a" stroke-width="3" stroke-linecap="round"/>
  <!-- eyebrows big -->
  <path d="M82 114q8-8 16-2" fill="none" stroke="#c06020" stroke-width="2.5" stroke-linecap="round"/>
  <path d="M102 112q8-6 16 2" fill="none" stroke="#c06020" stroke-width="2.5" stroke-linecap="round"/>
  <!-- eyes wide/mad -->
  <circle cx="90" cy="124" r="6.5" fill="#fff" stroke="#8a7a6a" stroke-width="1"/>
  <circle cx="114" cy="122" r="5.5" fill="#fff" stroke="#8a7a6a" stroke-width="1"/>
  <circle cx="91.5" cy="124.5" r="3.5" fill="#7ab86a"/>
  <circle cx="115" cy="122.5" r="3" fill="#7ab86a"/>
  <circle cx="92" cy="125" r="2" fill="#2a3a2a"/>
  <circle cx="115.5" cy="123" r="1.7" fill="#2a3a2a"/>
  <circle cx="93" cy="123" r="1.2" fill="#fff"/>
  <circle cx="116.3" cy="121.5" r="1" fill="#fff"/>
  <!-- nose -->
  <path d="M100 126q-3 6 0 9q3-3 0-9" fill="none" stroke="#d1a88a" stroke-width="1.5" stroke-linecap="round"/>
  <!-- big smile -->
  <path d="M86 140q14 10 28 0" fill="none" stroke="#a06050" stroke-width="2" stroke-linecap="round"/>
  <path d="M90 141q10 5 20 0" fill="#f2b0a8" opacity=".6"/>
  <!-- cheek -->
  <ellipse cx="82" cy="134" rx="5" ry="3.5" fill="#f2b0a8" opacity=".5"/>
  <ellipse cx="120" cy="132" rx="4.5" ry="3" fill="#f2b0a8" opacity=".5"/>
</g>
<!-- bow tie -->
<g filter="url(#s)">
  <path d="M84 152l16 8 16-8-3 12-13 5-13-5z" fill="#e8d060" stroke="#b89a20" stroke-width="1"/>
  <circle cx="100" cy="160" r="3.5" fill="#f0dc78" stroke="#b89a20" stroke-width="0.8"/>
  <path d="M84 152l-8 4 8 6M116 152l8 4-8 6" fill="#e8d060" stroke="#b89a20" stroke-width="1"/>
</g>
<!-- coat hint -->
<path d="M60 175c8-18 22-28 40-28s32 10 40 28" fill="url(#coat)" stroke="#3a2845" stroke-width="1.5"/>
<path d="M100 147v28" stroke="#6a5480" stroke-width="1" opacity=".6"/>
</svg>""")

# ---------- HAT (just the hat) ----------
w('hat', r"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
<defs>
  <radialGradient id="bg" cx="50%" cy="35%" r="75%"><stop offset="0%" stop-color="#f8f4ea"/><stop offset="100%" stop-color="#e6dcc4"/></radialGradient>
  <linearGradient id="hat" x1="0" y1="0" x2="0.2" y2="1"><stop offset="0%" stop-color="#5f7a5a"/><stop offset="100%" stop-color="#2f402c"/></linearGradient>
  <linearGradient id="band" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#d86a9a"/><stop offset="100%" stop-color="#a03f6a"/></linearGradient>
  <linearGradient id="silk" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#7a9a72" stop-opacity=".5"/><stop offset="100%" stop-color="#0000" stop-opacity="0"/></linearGradient>
  <filter id="s" x="-5%" y="-5%" width="110%" height="130%"><feDropShadow dx="0" dy="3" stdDeviation="3" flood-color="#000" flood-opacity=".22"/></filter>
</defs>
<rect width="200" height="200" rx="18" fill="url(#bg)"/>
<g filter="url(#s)">
  <ellipse cx="100" cy="138" rx="72" ry="18" fill="url(#hat)" stroke="#1e2a1c" stroke-width="2"/>
  <ellipse cx="100" cy="134" rx="58" ry="12" fill="#4a5f46"/>
  <path d="M48 134V66c0-12 22-24 52-24s52 12 52 24v68" fill="url(#hat)" stroke="#1e2a1c" stroke-width="2"/>
  <ellipse cx="100" cy="66" rx="52" ry="16" fill="#587050" stroke="#1e2a1c" stroke-width="1.8"/>
  <ellipse cx="100" cy="64" rx="42" ry="10" fill="#6a8462"/>
  <path d="M52 70c20-10 76-10 96 0" fill="url(#silk)"/>
  <rect x="48" y="106" width="104" height="18" fill="url(#band)"/>
  <rect x="48" y="106" width="104" height="4" fill="#e89ab8" opacity=".4"/>
  <!-- 10/6 card -->
  <g transform="translate(128 78) rotate(10)">
    <rect x="0" y="0" width="28" height="38" rx="3" fill="#fffaf0" stroke="#d4c49a" stroke-width="1.2"/>
    <text x="5" y="16" font-size="11" font-family="Georgia,serif" fill="#2a2a2a" font-weight="700">10/6</text>
    <line x1="5" y1="22" x2="23" y2="22" stroke="#d8c8a8" stroke-width="1"/>
    <line x1="5" y1="27" x2="18" y2="27" stroke="#e8dcc0" stroke-width="1"/>
  </g>
  <!-- pins & feather -->
  <path d="M74 124c-10-28-14-52-6-74" fill="none" stroke="#7a9a5a" stroke-width="2.5" stroke-linecap="round"/>
  <ellipse cx="66" cy="46" rx="7" ry="13" fill="#4fa88a" stroke="#2f7a62" stroke-width="1"/>
  <ellipse cx="66" cy="46" rx="3.5" ry="7" fill="#8fe0c8"/>
  <ellipse cx="66" cy="48" rx="2" ry="3.5" fill="#2a5a7a"/>
  <path d="M150 118l18-10" stroke="#c9a43a" stroke-width="2" stroke-linecap="round"/>
  <circle cx="170" cy="107" r="4" fill="#f4d86a" stroke="#b89220" stroke-width="1"/>
</g>
<text x="100" y="182" font-family="Georgia,serif" font-size="12" fill="#7a6a50" text-anchor="middle" font-style="italic">In this style 10/6</text>
</svg>""")

# ---------- HARE ----------
w('hare', r"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
<defs>
  <radialGradient id="bg" cx="50%" cy="35%" r="75%"><stop offset="0%" stop-color="#fff8ee"/><stop offset="100%" stop-color="#ecdcc4"/></radialGradient>
  <linearGradient id="fur" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#e8c88a"/><stop offset="100%" stop-color="#c49a5a"/></linearGradient>
  <linearGradient id="fur2" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#f5deb8"/><stop offset="100%" stop-color="#d8b888"/></linearGradient>
  <linearGradient id="earIn" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#ffdcd0"/><stop offset="100%" stop-color="#f0b8a8"/></linearGradient>
  <radialGradient id="cheek" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="#f2a8a0" stop-opacity=".8"/><stop offset="100%" stop-color="#f2a8a0" stop-opacity="0"/></radialGradient>
  <filter id="s" x="-5%" y="-5%" width="110%" height="130%"><feDropShadow dx="0" dy="2" stdDeviation="2" flood-color="#000" flood-opacity=".18"/></filter>
</defs>
<rect width="200" height="200" rx="18" fill="url(#bg)"/>
<!-- ears -->
<g filter="url(#s)">
  <g transform="rotate(-15 75 55)"><ellipse cx="75" cy="48" rx="15" ry="44" fill="url(#fur)" stroke="#9a7038" stroke-width="1.5"/><ellipse cx="75" cy="52" rx="8" ry="32" fill="url(#earIn)"/></g>
  <g transform="rotate(18 125 55)"><ellipse cx="125" cy="48" rx="15" ry="44" fill="url(#fur)" stroke="#9a7038" stroke-width="1.5"/><ellipse cx="125" cy="52" rx="8" ry="32" fill="url(#earIn)"/></g>
</g>
<!-- body / jacket suggestion -->
<g filter="url(#s)">
  <path d="M60 132c-8 12-14 30-12 48h104c2-18-4-36-12-48l-10-12H70z" fill="#7a9a6a" stroke="#4f6a42" stroke-width="1.5"/>
  <path d="M100 120l-12 26 12 28 12-28z" fill="#f5edd8" stroke="#d8c9a8" stroke-width="1"/>
  <path d="M88 128l12 8 12-8-2 10-10 5-10-5z" fill="#d8a060" stroke="#a07030" stroke-width="1"/>
</g>
<!-- head -->
<g filter="url(#s)">
  <ellipse cx="100" cy="100" rx="38" ry="34" fill="url(#fur)" stroke="#9a7038" stroke-width="1.5"/>
  <ellipse cx="68" cy="106" rx="11" ry="9" fill="url(#fur2)"/>
  <ellipse cx="132" cy="106" rx="11" ry="9" fill="url(#fur2)"/>
  <ellipse cx="100" cy="112" rx="20" ry="15" fill="#fbf2e4"/>
  <ellipse cx="78" cy="108" rx="7" ry="4.5" fill="url(#cheek)"/>
  <ellipse cx="122" cy="108" rx="7" ry="4.5" fill="url(#cheek)"/>
  <!-- wild eyes -->
  <circle cx="85" cy="96" r="7" fill="#fff" stroke="#8a7a5a" stroke-width="1"/>
  <circle cx="115" cy="96" r="7" fill="#fff" stroke="#8a7a5a" stroke-width="1"/>
  <circle cx="87" cy="97" r="4" fill="#c4883a"/>
  <circle cx="117" cy="97" r="4" fill="#c4883a"/>
  <circle cx="87.5" cy="97.5" r="2.3" fill="#2a2018"/>
  <circle cx="117.5" cy="97.5" r="2.3" fill="#2a2018"/>
  <circle cx="88.8" cy="95.5" r="1.5" fill="#fff"/>
  <circle cx="118.8" cy="95.5" r="1.5" fill="#fff"/>
  <!-- bushy brows -->
  <path d="M74 86q10-8 20-2" fill="none" stroke="#8a6430" stroke-width="2.4" stroke-linecap="round"/>
  <path d="M106 84q10-6 20 2" fill="none" stroke="#8a6430" stroke-width="2.4" stroke-linecap="round"/>
  <!-- nose & mouth -->
  <path d="M95 108q5-4 10 0q-2 5-5 6q-3-1-5-6z" fill="#d89888" stroke="#b07060" stroke-width="1"/>
  <path d="M100 114v4M100 118q-6 6-10 2M100 118q6 6 10 2" fill="none" stroke="#9a7a6a" stroke-width="1.5" stroke-linecap="round"/>
  <!-- teeth showing a bit -->
  <path d="M97 122v4M103 122v4" stroke="#e8dcc8" stroke-width="2" stroke-linecap="round"/>
  <!-- whiskers -->
  <g stroke="#c9b090" stroke-width="1.2" stroke-linecap="round">
    <path d="M58 104l20 4M56 112l22 0M58 120l20-4"/>
    <path d="M142 104l-20 4M144 112l-22 0M142 120l-20-4"/>
  </g>
</g>
<!-- teacup prop -->
<g filter="url(#s)" transform="translate(140 145)">
  <path d="M-18 0h36v6a18 12 0 0 1-36 0z" fill="#f6f0e4" stroke="#b8a888" stroke-width="1.2"/>
  <path d="M18 4q10 2 6 10-2 6-10 4" fill="none" stroke="#b8a888" stroke-width="2"/>
  <ellipse cx="0" cy="0" rx="18" ry="5" fill="#fffaf2" stroke="#b8a888" stroke-width="1"/>
  <path d="M-8 -4q3-8 0-12M0 -5q3-8 0-12M8 -4q3-8 0-12" stroke="#c9dde8" stroke-width="1.8" fill="none" stroke-linecap="round"/>
</g>
</svg>""")

# ---------- QUEEN ----------
w('queen', r"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
<defs>
  <radialGradient id="bg" cx="50%" cy="30%" r="75%"><stop offset="0%" stop-color="#fff0f0"/><stop offset="100%" stop-color="#f0d4d4"/></radialGradient>
  <linearGradient id="dress" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#e84a4a"/><stop offset="100%" stop-color="#a02020"/></linearGradient>
  <linearGradient id="gold" x1="0" y1="0" x2="0.3" y2="1"><stop offset="0%" stop-color="#ffe68a"/><stop offset="100%" stop-color="#d4a020"/></linearGradient>
  <radialGradient id="skin" cx="45%" cy="35%" r="65%"><stop offset="0%" stop-color="#ffe8d4"/><stop offset="100%" stop-color="#f0cdb0"/></radialGradient>
  <filter id="s" x="-5%" y="-5%" width="110%" height="130%"><feDropShadow dx="0" dy="2" stdDeviation="2" flood-color="#000" flood-opacity=".18"/></filter>
</defs>
<rect width="200" height="200" rx="18" fill="url(#bg)"/>
<!-- dress -->
<g filter="url(#s)">
  <path d="M50 140c-14 18-22 38-18 52h136c4-14-4-34-18-52l-14-18H64z" fill="url(#dress)" stroke="#7a1818" stroke-width="1.8"/>
  <path d="M70 140l-10 52M130 140l10 52" stroke="#f0a0a0" stroke-width="1.2" opacity=".5"/>
  <!-- heart pattern on dress -->
  <g fill="#ffb0b0" opacity=".45">
    <path d="M100 158c-4-5-10-5-10 0 0 4 5 8 10 12 5-4 10-8 10-12 0-5-6-5-10 0z"/>
    <path d="M75 175c-3-4-7-4-7 0 0 3 3 6 7 9 4-3 7-6 7-9 0-4-4-4-7 0z"/>
    <path d="M125 175c-3-4-7-4-7 0 0 3 3 6 7 9 4-3 7-6 7-9 0-4-4-4-7 0z"/>
  </g>
  <!-- white collar -->
  <path d="M70 126l30 18 30-18-6-10-24 12-24-12z" fill="#fff" stroke="#e8d8d8" stroke-width="1.2"/>
  <path d="M82 130l18 10 18-10" fill="none" stroke="#f0e8e8" stroke-width="1"/>
  <!-- sleeves puff -->
  <ellipse cx="58" cy="138" rx="14" ry="12" fill="url(#dress)" stroke="#7a1818" stroke-width="1.2"/>
  <ellipse cx="142" cy="138" rx="14" ry="12" fill="url(#dress)" stroke="#7a1818" stroke-width="1.2"/>
</g>
<!-- neck -->
<path d="M92 112h16v16c-4 5-12 5-16 0z" fill="url(#skin)"/>
<!-- head -->
<g filter="url(#s)">
  <ellipse cx="100" cy="82" rx="28" ry="30" fill="url(#skin)" stroke="#d8b090" stroke-width="1.4"/>
  <!-- hair -->
  <path d="M72 82c0-24 12-36 28-36s28 12 28 36c-2-8-8-14-16-16h-24c-8 2-14 8-16 16z" fill="#2a1a18" stroke="#1a0f0e" stroke-width="1"/>
  <path d="M72 82c-2 10 0 22 4 30 2-10 2-20 0-30z" fill="#2a1a18"/>
  <path d="M128 82c2 10 0 22-4 30-2-10-2-20 0-30z" fill="#2a1a18"/>
  <!-- crown -->
  <path d="M68 60l10-20 12 14 10-22 10 22 12-14 10 20-6 14H74z" fill="url(#gold)" stroke="#b08010" stroke-width="1.8" stroke-linejoin="round"/>
  <circle cx="100" cy="42" r="5" fill="#e84a4a" stroke="#a02020" stroke-width="1"/>
  <circle cx="78" cy="50" r="3.5" fill="#e84a4a" stroke="#a02020" stroke-width="0.8"/>
  <circle cx="122" cy="50" r="3.5" fill="#e84a4a" stroke="#a02020" stroke-width="0.8"/>
  <circle cx="100" cy="42" r="2" fill="#ff8080"/>
  <!-- face -->
  <ellipse cx="86" cy="90" rx="5.5" ry="3.5" fill="#f2b0a8" opacity=".45"/>
  <ellipse cx="114" cy="90" rx="5.5" ry="3.5" fill="#f2b0a8" opacity=".45"/>
  <!-- angry eyes -->
  <path d="M80 82l14 4" stroke="#5a3a2a" stroke-width="2" stroke-linecap="round"/>
  <path d="M120 82l-14 4" stroke="#5a3a2a" stroke-width="2" stroke-linecap="round"/>
  <ellipse cx="88" cy="88" rx="4.5" ry="4" fill="#fff"/>
  <ellipse cx="112" cy="88" rx="4.5" ry="4" fill="#fff"/>
  <circle cx="89.5" cy="88.5" r="2.5" fill="#4a6a8a"/>
  <circle cx="113.5" cy="88.5" r="2.5" fill="#4a6a8a"/>
  <circle cx="90" cy="89" r="1.4" fill="#1a2a3a"/>
  <circle cx="114" cy="89" r="1.4" fill="#1a2a3a"/>
  <circle cx="90.8" cy="87.5" r="1" fill="#fff"/>
  <circle cx="114.8" cy="87.5" r="1" fill="#fff"/>
  <!-- nose -->
  <path d="M98 90q-2 6 2 8q3-2 2-8" fill="none" stroke="#d1a88a" stroke-width="1.4" stroke-linecap="round"/>
  <!-- mouth imperious -->
  <path d="M90 102q10-4 20 0" fill="none" stroke="#a04040" stroke-width="2" stroke-linecap="round"/>
  <path d="M93 102q7 4 14 0" fill="#c06060" opacity=".5"/>
</g>
<!-- scepter/heart -->
<g filter="url(#s)" transform="translate(152 120) rotate(15)">
  <rect x="-3" y="-10" width="6" height="60" rx="2" fill="url(#gold)" stroke="#b08010" stroke-width="1"/>
  <path d="M0-28c-7-8-18-8-18 2 0 8 9 14 18 24 9-10 18-16 18-24 0-10-11-10-18-2z" fill="#e84a4a" stroke="#a02020" stroke-width="1.5"/>
  <path d="M-4-20c-3-4-8-3-8 1 0 3 4 6 8 10" fill="#ff8080" opacity=".6"/>
</g>
</svg>""")
