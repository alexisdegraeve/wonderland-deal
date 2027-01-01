from pathlib import Path
base = Path('src/assets/art')

def w(name, svg):
    (base / f'{name}.svg').write_text(svg.strip(), encoding='utf-8')
    print('wrote', name)

# ---------- ALICE ----------
w('alice', r"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
<defs>
  <radialGradient id="bg" cx="50%" cy="30%" r="75%"><stop offset="0%" stop-color="#f3f8ff"/><stop offset="100%" stop-color="#d7e6f7"/></radialGradient>
  <linearGradient id="hair" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#f6d36a"/><stop offset="100%" stop-color="#d79a2a"/></linearGradient>
  <linearGradient id="dress" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#7ec0f0"/><stop offset="100%" stop-color="#3f82c2"/></linearGradient>
  <linearGradient id="apron" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#ffffff"/><stop offset="100%" stop-color="#eef2f7"/></linearGradient>
  <radialGradient id="skin" cx="45%" cy="35%" r="65%"><stop offset="0%" stop-color="#ffe9d3"/><stop offset="100%" stop-color="#f0c9a8"/></radialGradient>
  <radialGradient id="cheek" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="#f4a9b5" stop-opacity=".85"/><stop offset="100%" stop-color="#f4a9b5" stop-opacity="0"/></radialGradient>
  <filter id="s" x="-5%" y="-5%" width="110%" height="130%"><feDropShadow dx="0" dy="2" stdDeviation="2" flood-color="#000" flood-opacity=".18"/></filter>
</defs>
<rect width="200" height="200" rx="18" fill="url(#bg)"/>
<g fill="#c9def5" opacity=".6"><circle cx="30" cy="34" r="10"/><circle cx="42" cy="28" r="8"/><circle cx="18" cy="30" r="7"/>
<circle cx="160" cy="50" r="9"/><circle cx="172" cy="44" r="7"/><circle cx="150" cy="46" r="6"/></g>
<!-- dress -->
<g filter="url(#s)">
  <path d="M58 132c-10 18-20 40-18 58h120c2-18-8-40-18-58l-10-16H68z" fill="url(#dress)" stroke="#2f6698" stroke-width="1.6"/>
  <path d="M78 132l-8 58M122 132l8 58" stroke="#a9d4f5" stroke-width="1.2" opacity=".7"/>
  <!-- apron -->
  <path d="M78 130h44l8 50c-10 6-50 6-60 0z" fill="url(#apron)" stroke="#d7dde6" stroke-width="1.2"/>
  <path d="M84 130l-6 18M116 130l6 18" stroke="#d7dde6" stroke-width="1.2"/>
  <path d="M88 150h24M86 162h28" stroke="#e6ebf2" stroke-width="1.2"/>
  <!-- collar -->
  <path d="M82 118l18 14 18-14-4-6-14 8-14-8z" fill="#fff" stroke="#d7dde6" stroke-width="1"/>
  <!-- puff sleeves -->
  <ellipse cx="64" cy="132" rx="12" ry="10" fill="url(#dress)" stroke="#2f6698" stroke-width="1.2"/>
  <ellipse cx="136" cy="132" rx="12" ry="10" fill="url(#dress)" stroke="#2f6698" stroke-width="1.2"/>
</g>
<!-- neck -->
<path d="M92 108h16v14c-4 4-12 4-16 0z" fill="url(#skin)"/>
<!-- head -->
<g filter="url(#s)">
  <ellipse cx="100" cy="78" rx="30" ry="32" fill="url(#skin)" stroke="#d9b08a" stroke-width="1.4"/>
  <!-- hair back -->
  <path d="M70 78c0-26 14-40 30-40s30 14 30 40c-4-10-10-16-18-18l-12 0-12 0c-8 2-14 8-18 18z" fill="url(#hair)" stroke="#c48922" stroke-width="1.2"/>
  <!-- bangs -->
  <path d="M72 74c2-16 12-26 28-26s26 10 28 26c-6-8-14-12-28-12s-22 4-28 12z" fill="url(#hair)"/>
  <path d="M78 74q6 10 4 20M90 70q4 12 2 22M110 70q-4 12-2 22M122 74q-6 10-4 20" fill="none" stroke="#e8c060" stroke-width="1" opacity=".7"/>
  <!-- side hair -->
  <path d="M70 78c-2 10-2 20 2 30 4-8 4-18 2-28z" fill="url(#hair)" stroke="#c48922" stroke-width="1"/>
  <path d="M130 78c2 10 2 20-2 30-4-8-4-18-2-28z" fill="url(#hair)" stroke="#c48922" stroke-width="1"/>
  <!-- headband -->
  <path d="M72 72c8-6 18-10 28-10s20 4 28 10" fill="none" stroke="#2f2a3a" stroke-width="4" stroke-linecap="round"/>
  <path d="M72 72c8-6 18-10 28-10s20 4 28 10" fill="none" stroke="#4a4455" stroke-width="2" stroke-linecap="round"/>
  <!-- cheeks -->
  <ellipse cx="84" cy="90" rx="6.5" ry="4" fill="url(#cheek)"/>
  <ellipse cx="116" cy="90" rx="6.5" ry="4" fill="url(#cheek)"/>
  <!-- eyes -->
  <g>
    <path d="M80 84q7-6 14 0" fill="#fff" stroke="#7a6a5a" stroke-width="1"/>
    <path d="M106 84q7-6 14 0" fill="#fff" stroke="#7a6a5a" stroke-width="1"/>
    <ellipse cx="88" cy="84" rx="4.2" ry="4.8" fill="#5a8fd6"/>
    <ellipse cx="114" cy="84" rx="4.2" ry="4.8" fill="#5a8fd6"/>
    <ellipse cx="88" cy="85" rx="2.6" ry="3" fill="#2f4f7a"/>
    <ellipse cx="114" cy="85" rx="2.6" ry="3" fill="#2f4f7a"/>
    <circle cx="89.5" cy="83" r="1.6" fill="#fff"/>
    <circle cx="115.5" cy="83" r="1.6" fill="#fff"/>
    <circle cx="86.5" cy="86.5" r="0.8" fill="#fff" opacity=".8"/>
    <circle cx="112.5" cy="86.5" r="0.8" fill="#fff" opacity=".8"/>
  </g>
  <!-- lashes/brows -->
  <path d="M79 80q8-5 16 0" fill="none" stroke="#7a5a2a" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M105 80q8-5 16 0" fill="none" stroke="#7a5a2a" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M79 84l-3-2M81 82l-2-3M121 84l3-2M119 82l2-3" stroke="#5a4020" stroke-width="0.9" stroke-linecap="round"/>
  <!-- nose & mouth -->
  <path d="M99 88q-2 6 1 8q3-2 1-8" fill="none" stroke="#d1a88a" stroke-width="1.4" stroke-linecap="round"/>
  <path d="M93 100q7 5 14 0" fill="none" stroke="#c47a7a" stroke-width="1.8" stroke-linecap="round"/>
  <path d="M96 100q4 2 8 0" fill="#f2a7b0" opacity=".6"/>
</g>
<!-- little bottle prop -->
<g transform="translate(148 150) rotate(10)" filter="url(#s)">
  <rect x="-6" y="-18" width="12" height="6" rx="2" fill="#c9a45a" stroke="#9a7630" stroke-width="0.8"/>
  <path d="M-8-12h16l4 10v14a10 8 0 0 1-24 0V-2z" fill="#d7eef8" stroke="#7aa6c0" stroke-width="1"/>
  <path d="M-10 6q10 6 20 0v6a10 8 0 0 1-20 0z" fill="#8fd0f0" opacity=".8"/>
  <text x="0" y="5" font-size="5" font-family="Georgia,serif" fill="#2f5f8a" text-anchor="middle" font-weight="700">DRINK</text>
</g>
</svg>""")

# ---------- CHESHIRE CAT ----------
w('cheshire', r"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
<defs>
  <radialGradient id="bg" cx="50%" cy="40%" r="75%"><stop offset="0%" stop-color="#f3e8ff"/><stop offset="100%" stop-color="#d4b8ea"/></radialGradient>
  <linearGradient id="fur" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#d8b0f0"/><stop offset="100%" stop-color="#9a6bbd"/></linearGradient>
  <linearGradient id="fur2" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#b07ad0"/><stop offset="100%" stop-color="#7a4fa0"/></linearGradient>
  <radialGradient id="glow" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="#f0d8ff" stop-opacity=".9"/><stop offset="100%" stop-color="#f0d8ff" stop-opacity="0"/></radialGradient>
  <filter id="s" x="-5%" y="-5%" width="110%" height="130%"><feDropShadow dx="0" dy="2" stdDeviation="2.5" flood-color="#4a2060" flood-opacity=".25"/></filter>
</defs>
<rect width="200" height="200" rx="18" fill="url(#bg)"/>
<!-- mysterious mist -->
<ellipse cx="100" cy="150" rx="70" ry="22" fill="url(#glow)"/>
<g fill="#c9a3e0" opacity=".5">
  <circle cx="26" cy="150" r="10"/><circle cx="44" cy="158" r="8"/><circle cx="160" cy="152" r="12"/><circle cx="178" cy160" r="7"/>
</g>
<!-- body hint -->
<path d="M40 170c10-30 30-50 60-50s50 20 60 50" fill="none" stroke="#b08ac8" stroke-width="10" stroke-linecap="round" opacity=".5"/>
<path d="M45 168c10-26 28-44 55-44s45 18 55 44" fill="none" stroke="#d0b0e8" stroke-width="4" stroke-linecap="round" opacity=".6"/>
<!-- tail curl -->
<path d="M150 150c18 0 28-10 24-24-4-10-16-8-18 0" fill="none" stroke="#a06ac0" stroke-width="6" stroke-linecap="round"/>
<path d="M150 150c18 0 28-10 24-24-4-10-16-8-18 0" fill="none" stroke="#d0a8ee" stroke-width="2.5" stroke-linecap="round"/>
<!-- head -->
<g filter="url(#s)">
  <!-- ears -->
  <path d="M52 72 L38 28 L78 56 Z" fill="url(#fur)" stroke="#6a3f86" stroke-width="1.8" stroke-linejoin="round"/>
  <path d="M52 68 L44 40 L72 58 Z" fill="#f0b8d8"/>
  <path d="M148 72 L162 28 L122 56 Z" fill="url(#fur)" stroke="#6a3f86" stroke-width="1.8" stroke-linejoin="round"/>
  <path d="M148 68 L156 40 L128 58 Z" fill="#f0b8d8"/>
  <!-- face base -->
  <ellipse cx="100" cy="96" rx="54" ry="46" fill="url(#fur)" stroke="#6a3f86" stroke-width="1.8"/>
  <!-- stripes -->
  <g stroke="#7a4fa0" stroke-width="2.2" stroke-linecap="round" fill="none" opacity=".7">
    <path d="M100 52v12M84 54l2 10M116 54l-2 10M68 60l6 8M132 60l-6 8"/>
    <path d="M60 96h10M130 96h10M62 110h8M130 110h8"/>
  </g>
  <!-- cheek fluff -->
  <ellipse cx="58" cy="104" rx="14" ry="12" fill="#d8b8ea" opacity=".7"/>
  <ellipse cx="142" cy="104" rx="14" ry="12" fill="#d8b8ea" opacity=".7"/>
  <!-- white muzzle area -->
  <ellipse cx="100" cy="112" rx="30" ry="22" fill="#f3eaf8"/>
  <!-- eyes (big, mischievous) -->
  <g>
    <path d="M66 90q16-14 32 0q-16 14-32 0z" fill="#f7ffb0" stroke="#6a7a20" stroke-width="1.5"/>
    <path d="M102 90q16-14 32 0q-16 14-32 0z" fill="#f7ffb0" stroke="#6a7a20" stroke-width="1.5"/>
    <ellipse cx="83" cy="90" rx="6" ry="8" fill="#6dc46d"/>
    <ellipse cx="119" cy="90" rx="6" ry="8" fill="#6dc46d"/>
    <ellipse cx="83" cy="91" rx="3.2" ry="6" fill="#1f3a1f"/>
    <ellipse cx="119" cy="91" rx="3.2" ry="6" fill="#1f3a1f"/>
    <circle cx="85" cy="87" r="2.2" fill="#fff"/>
    <circle cx="121" cy="87" r="2.2" fill="#fff"/>
    <circle cx="81" cy="94" r="1" fill="#fff" opacity=".7"/>
    <circle cx="117" cy="94" r="1" fill="#fff" opacity=".7"/>
  </g>
  <!-- eyelids/brows mischievous -->
  <path d="M64 86q18-16 36-2" fill="none" stroke="#6a3f86" stroke-width="2.2" stroke-linecap="round"/>
  <path d="M100 84q18-14 36 2" fill="none" stroke="#6a3f86" stroke-width="2.2" stroke-linecap="round"/>
  <!-- nose -->
  <path d="M95 106q5-5 10 0q-2 4-5 5q-3-1-5-5z" fill="#e8a0c0" stroke="#b07090" stroke-width="1"/>
  <!-- THE GRIN -->
  <path d="M68 114q32 28 64 0" fill="#fff" stroke="#6a3f86" stroke-width="2"/>
  <path d="M72 116q28 20 56 0" fill="#fff"/>
  <!-- teeth -->
  <path d="M82 118v8M92 122v9M100 123v10M108 122v9M118 118v8" stroke="#d8cce0" stroke-width="1.2"/>
  <path d="M68 114q6 2 10 4M132 114q-6 2-10 4" stroke="#6a3f86" stroke-width="1.5" stroke-linecap="round"/>
  <!-- whiskers -->
  <g stroke="#8a6a9a" stroke-width="1.3" stroke-linecap="round">
    <path d="M42 104l24 4M40 114l26 0M44 124l22-4"/>
    <path d="M158 104l-24 4M160 114l-26 0M156 124l-22-4"/>
  </g>
  <!-- whisker dots -->
  <g fill="#9a7aaa">
    <circle cx="88" cy="110" r="1.2"/><circle cx="94" cy="113" r="1.2"/><circle cx="88" cy="116" r="1.2"/>
    <circle cx="112" cy="110" r="1.2"/><circle cx="106" cy="113" r="1.2"/><circle cx="112" cy="116" r="1.2"/>
  </g>
</g>
<!-- floating sparkles -->
<g fill="#f0d8ff">
  <path d="M30 50l2 5 5 2-5 2-2 5-2-5-5-2 5-2z"/><path d="M175 90l1.5 4 4 1.5-4 1.5-1.5 4-1.5-4-4-1.5 4-1.5z"/>
  <path d="M168 140l2 5 5 2-5 2-2 5-2-5-5-2 5-2z" opacity=".6"/>
</g>
</svg>""")

# ---------- GRIN (floating grin variation) ----------
w('grin', r"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
<defs>
  <radialGradient id="bg" cx="50%" cy="45%" r="75%"><stop offset="0%" stop-color="#2a1a3a"/><stop offset="100%" stop-color="#120a1e"/></radialGradient>
  <radialGradient id="glowP" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="#c08af0" stop-opacity=".7"/><stop offset="100%" stop-color="#c08af0" stop-opacity="0"/></radialGradient>
  <filter id="glow" x="-20%" y="-30%" width="140%" height="160%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
<rect width="200" height="200" rx="18" fill="url(#bg)"/>
<ellipse cx="100" cy="105" rx="80" ry="55" fill="url(#glowP)"/>
<!-- floating eyes -->
<g filter="url(#glow)">
  <path d="M52 78q18-16 36 0q-18 16-36 0z" fill="#f4ff9a"/>
  <path d="M112 78q18-16 36 0q-18 16-36 0z" fill="#f4ff9a"/>
  <ellipse cx="71" cy="78" rx="7" ry="9" fill="#7ed87e"/>
  <ellipse cx="131" cy="78" rx="7" ry="9" fill="#7ed87e"/>
  <ellipse cx="71" cy="79" rx="3.5" ry="6.5" fill="#142814"/>
  <ellipse cx="131" cy="79" rx="3.5" ry="6.5" fill="#142814"/>
  <circle cx="73.5" cy="74.5" r="2.5" fill="#fff"/>
  <circle cx="133.5" cy="74.5" r="2.5" fill="#fff"/>
</g>
<!-- brows -->
<path d="M48 70q22-18 44-2" fill="none" stroke="#d8a8f8" stroke-width="2.5" stroke-linecap="round" opacity=".9"/>
<path d="M108 68q22-16 44 2" fill="none" stroke="#d8a8f8" stroke-width="2.5" stroke-linecap="round" opacity=".9"/>
<!-- the grin -->
<g filter="url(#glow)">
  <path d="M45 112q55 48 110 0" fill="#fff" stroke="#e8d0ff" stroke-width="2.5"/>
  <path d="M50 114q50 36 100 0" fill="#fff"/>
  <path d="M65 118v14M80 124v16M95 127v17M110 126v16M125 122v14M140 116v10" stroke="#dcc8ee" stroke-width="1.8"/>
  <path d="M45 112q8 4 14 6M155 112q-8 4-14 6" stroke="#e8d0ff" stroke-width="2" stroke-linecap="round"/>
</g>
<!-- whisker hints -->
<g stroke="#c9a0e8" stroke-width="1.5" stroke-linecap="round" opacity=".7">
  <path d="M28 100l22 6M26 114l24 0M30 128l20-6"/>
  <path d="M172 100l-22 6M174 114l-24 0M170 128l-20-6"/>
</g>
<!-- sparkles -->
<g fill="#e8c8ff">
  <path d="M28 44l2.5 6 6 2.5-6 2.5-2.5 6-2.5-6-6-2.5 6-2.5z"/>
  <path d="M170 46l2 5 5 2-5 2-2 5-2-5-5-2 5-2z"/>
  <path d="M160 160l2.5 6 6 2.5-6 2.5-2.5 6-2.5-6-6-2.5 6-2.5z" opacity=".6"/>
  <path d="M40 165l1.5 4 4 1.5-4 1.5-1.5 4-1.5-4-4-1.5 4-1.5z" opacity=".6"/>
</g>
<text x="100" y="182" font-family="Georgia,serif" font-size="11" fill="#c9a0e8" text-anchor="middle" font-style="italic" opacity=".8">We're all mad here...</text>
</svg>""")
