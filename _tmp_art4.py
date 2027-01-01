from pathlib import Path
base = Path('src/assets/art')
def w(name, svg):
    (base / f'{name}.svg').write_text(svg.strip(), encoding='utf-8')
    print('wrote', name)

# ---------- CROWN ----------
w('crown', r"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
<defs>
  <radialGradient id="bg" cx="50%" cy="40%" r="75%"><stop offset="0%" stop-color="#fff8e6"/><stop offset="100%" stop-color="#f0dfb8"/></radialGradient>
  <linearGradient id="gold" x1="0" y1="0" x2="0.2" y2="1"><stop offset="0%" stop-color="#ffe88a"/><stop offset="0.5" stop-color="#f0c848"/><stop offset="100%" stop-color="#c99618"/></linearGradient>
  <linearGradient id="gold2" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#fff2b0"/><stop offset="100%" stop-color="#e0b030"/></linearGradient>
  <linearGradient id="velvet" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#d84040"/><stop offset="100%" stop-color="#8a1e1e"/></linearGradient>
  <filter id="s" x="-5%" y="-10%" width="110%" height="140%"><feDropShadow dx="0" dy="4" stdDeviation="4" flood-color="#000" flood-opacity=".2"/></filter>
</defs>
<rect width="200" height="200" rx="18" fill="url(#bg)"/>
<!-- cushion glow -->
<ellipse cx="100" cy="150" rx="65" ry="18" fill="#e8d4a0" opacity=".6"/>
<g filter="url(#s)">
  <!-- crown base band -->
  <path d="M38 118c0 18 28 30 62 30s62-12 62-30v-10H38z" fill="url(#gold)" stroke="#a07010" stroke-width="2"/>
  <path d="M38 108h124v10c0 18-28 30-62 30s-62-12-62-30z" fill="url(#velvet)" opacity=".25"/>
  <!-- band jewels -->
  <circle cx="60" cy="122" r="6" fill="#5ab0e8" stroke="#2a70a8" stroke-width="1"/>
  <circle cx="60" cy="122" r="2.5" fill="#a8dcff"/>
  <circle cx="100" cy="128" r="7" fill="#e84a5a" stroke="#a02030" stroke-width="1"/>
  <circle cx="100" cy="128" r="3" fill="#ff9098"/>
  <circle cx="140" cy="122" r="6" fill="#5ab0e8" stroke="#2a70a8" stroke-width="1"/>
  <circle cx="140" cy="122" r="2.5" fill="#a8dcff"/>
  <!-- points -->
  <path d="M38 108l12-52 28 34 22-58 22 58 28-34 12 52" fill="url(#gold2)" stroke="#a07010" stroke-width="2" stroke-linejoin="round"/>
  <!-- inner velvet peaks -->
  <path d="M54 106l10-36 20 26 16-44 16 44 20-26 10 36" fill="url(#velvet)" opacity=".35"/>
  <!-- top jewels -->
  <circle cx="100" cy="36" r="9" fill="#e84a5a" stroke="#a02030" stroke-width="1.5"/>
  <circle cx="100" cy="36" r="4" fill="#ff9098"/>
  <circle cx="100" cy="33" r="1.8" fill="#ffd0d4"/>
  <circle cx="50" cy="62" r="6" fill="#7ad06a" stroke="#3a8a30" stroke-width="1"/>
  <circle cx="50" cy="62" r="2.5" fill="#c0f0b0"/>
  <circle cx="150" cy="62" r="6" fill="#7ad06a" stroke="#3a8a30" stroke-width="1"/>
  <circle cx="150" cy="62" r="2.5" fill="#c0f0b0"/>
  <circle cx="72" cy="78" r="4" fill="#f4d86a" stroke="#b89220" stroke-width="0.8"/>
  <circle cx="128" cy="78" r="4" fill="#f4d86a" stroke="#b89220" stroke-width="0.8"/>
  <!-- fleur-de-lis hints -->
  <path d="M100 52c-4 6-4 12 0 18 4-6 4-12 0-18z" fill="#ffe88a" stroke="#b08010" stroke-width="1"/>
</g>
<!-- sparkles -->
<g fill="#ffe88a">
  <path d="M28 40l2 5 5 2-5 2-2 5-2-5-5-2 5-2z"/><path d="M172 48l1.5 4 4 1.5-4 1.5-1.5 4-1.5-4-4-1.5 4-1.5z"/>
  <path d="M165 150l2 5 5 2-5 2-2 5-2-5-5-2 5-2z" opacity=".6"/>
</g>
</svg>""")

# ---------- CATERPILLAR ----------
w('caterpillar', r"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
<defs>
  <radialGradient id="bg" cx="50%" cy="40%" r="75%"><stop offset="0%" stop-color="#eef8e8"/><stop offset="100%" stop-color="#cfe0c0"/></radialGradient>
  <linearGradient id="body" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#a8d88a"/><stop offset="100%" stop-color="#5a9a4a"/></linearGradient>
  <linearGradient id="body2" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#93c878"/><stop offset="100%" stop-color="#4a8a3a"/></linearGradient>
  <radialGradient id="face" cx="45%" cy="35%" r="65%"><stop offset="0%" stop-color="#c0e8a0"/><stop offset="100%" stop-color="#6aaa58"/></radialGradient>
  <filter id="s" x="-5%" y="-5%" width="110%" height="130%"><feDropShadow dx="0" dy="2" stdDeviation="2" flood-color="#000" flood-opacity=".18"/></filter>
</defs>
<rect width="200" height="200" rx="18" fill="url(#bg)"/>
<!-- mushroom cap behind -->
<g opacity=".35">
  <ellipse cx="145" cy="60" rx="40" ry="20" fill="#e86a6a"/>
  <ellipse cx="145" cy="60" rx="28" ry="12" fill="#f09090"/>
</g>
<!-- smoke puff -->
<g fill="#d8e8d8" opacity=".7">
  <circle cx="58" cy="44" r="10"/><circle cx="72" cy="38" r="12"/><circle cx="88" cy="42" r="9"/><circle cx="46" cy="52" r="7"/>
</g>
<!-- hookah pipe -->
<g stroke="#7a8a6a" stroke-width="3" fill="none" stroke-linecap="round">
  <path d="M78 78c-10-10-18-20-18-30"/>
  <path d="M60 48c-4 0-8-4-8-8"/>
</g>
<ellipse cx="52" cy="38" rx="10" ry="6" fill="#b8c8a8" stroke="#7a8a6a" stroke-width="1.5"/>
<!-- body segments -->
<g filter="url(#s)">
  <ellipse cx="145" cy="150" rx="22" ry="16" fill="url(#body2)" stroke="#3f7032" stroke-width="1.5"/>
  <ellipse cx="120" cy="148" rx="22" ry="17" fill="url(#body)" stroke="#3f7032" stroke-width="1.5"/>
  <ellipse cx="94" cy="144" rx="22" ry="18" fill="url(#body2)" stroke="#3f7032" stroke-width="1.5"/>
  <ellipse cx="70" cy="136" rx="22" ry="19" fill="url(#body)" stroke="#3f7032" stroke-width="1.5"/>
  <!-- legs -->
  <g stroke="#5a8a48" stroke-width="2.5" stroke-linecap="round">
    <path d="M60 152l-8 10M78 156l-4 10M100 160l-2 10M120 162l2 10M142 160l6 10"/>
  </g>
  <!-- head -->
  <ellipse cx="58" cy="112" rx="28" ry="26" fill="url(#face)" stroke="#3f7032" stroke-width="1.5"/>
  <!-- face -->
  <ellipse cx="48" cy="118" rx="5" ry="3.5" fill="#f0b0a0" opacity=".5"/>
  <ellipse cx="72" cy="118" rx="5" ry="3.5" fill="#f0b0a0" opacity=".5"/>
  <!-- eyes half-lidded, wise -->
  <path d="M44 108q8-6 14 0" fill="#fff" stroke="#5a7a4a" stroke-width="1"/>
  <path d="M62 108q8-6 14 0" fill="#fff" stroke="#5a7a4a" stroke-width="1"/>
  <ellipse cx="52" cy="108.5" rx="3.5" ry="3" fill="#7a9ad0"/>
  <ellipse cx="70" cy="108.5" rx="3.5" ry="3" fill="#7a9ad0"/>
  <circle cx="52.5" cy="109" r="2" fill="#2a3a4a"/>
  <circle cx="70.5" cy="109" r="2" fill="#2a3a4a"/>
  <circle cx="53.5" cy="107.5" r="1" fill="#fff"/>
  <circle cx="71.5" cy="107.5" r="1" fill="#fff"/>
  <path d="M44 106q8-5 14 0" fill="none" stroke="#4a6a3a" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M62 106q8-5 14 0" fill="none" stroke="#4a6a3a" stroke-width="1.5" stroke-linecap="round"/>
  <!-- nose & mouth -->
  <path d="M58 114q4 4 6 0" fill="none" stroke="#5a7a4a" stroke-width="1.4" stroke-linecap="round"/>
  <path d="M52 124q8 4 16 0" fill="none" stroke="#4a6a3a" stroke-width="1.8" stroke-linecap="round"/>
  <!-- antennae -->
  <path d="M46 90q-6-14 0-22" fill="none" stroke="#5a8a48" stroke-width="2" stroke-linecap="round"/>
  <path d="M64 88q4-14 10-20" fill="none" stroke="#5a8a48" stroke-width="2" stroke-linecap="round"/>
  <circle cx="46" cy="66" r="4" fill="#a8d88a" stroke="#5a8a48" stroke-width="1"/>
  <circle cx="74" cy="66" r="4" fill="#a8d88a" stroke="#5a8a48" stroke-width="1"/>
</g>
<!-- hookah body -->
<g filter="url(#s)">
  <path d="M150 100h30v10c0 12-7 20-15 20s-15-8-15-20z" fill="#7ab0d8" stroke="#4a7aa0" stroke-width="1.5"/>
  <rect x="160" y="86" width="10" height="16" rx="2" fill="#c9a45a" stroke="#9a7630" stroke-width="1"/>
  <path d="M150 100h30" stroke="#a8d0ea" stroke-width="2"/>
  <path d="M120 120c10-10 20-14 30-18" fill="none" stroke="#8a9a7a" stroke-width="3" stroke-linecap="round"/>
</g>
</svg>""")

# ---------- MUSHROOM ----------
w('mushroom', r"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
<defs>
  <radialGradient id="bg" cx="50%" cy="35%" r="75%"><stop offset="0%" stop-color="#f4f8ee"/><stop offset="100%" stop-color="#d8e6c8"/></radialGradient>
  <linearGradient id="cap" x1="0" y1="0" x2="0.2" y2="1"><stop offset="0%" stop-color="#f06a6a"/><stop offset="100%" stop-color="#b83030"/></linearGradient>
  <linearGradient id="cap2" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#ff9090"/><stop offset="100%" stop-color="#e05050"/></linearGradient>
  <linearGradient id="stem" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#fff8ee"/><stop offset="100%" stop-color="#e8dcc4"/></linearGradient>
  <filter id="s" x="-5%" y="-5%" width="110%" height="130%"><feDropShadow dx="0" dy="3" stdDeviation="3" flood-color="#000" flood-opacity=".18"/></filter>
</defs>
<rect width="200" height="200" rx="18" fill="url(#bg)"/>
<!-- small mushrooms background -->
<g opacity=".5">
  <g transform="translate(30 150) scale(0.45)">
    <path d="M30 50h40v40c-6 8-34 8-40 0z" fill="#f0e8d8" stroke="#c9b898" stroke-width="2"/>
    <ellipse cx="50" cy="50" rx="38" ry="22" fill="#7ab86a" stroke="#4a8a3a" stroke-width="2"/>
  </g>
  <g transform="translate(140 160) scale(0.38)">
    <path d="M30 50h40v40c-6 8-34 8-40 0z" fill="#f0e8d8" stroke="#c9b898" stroke-width="2"/>
    <ellipse cx="50" cy="50" rx="38" ry="22" fill="#e8a050" stroke="#b07020" stroke-width="2"/>
  </g>
</g>
<!-- grass -->
<path d="M20 175c10-10 15-10 20 0 8-14 16-14 24 0 8-12 16-12 24 0 8-14 16-14 24 0 8-12 16-12 24 0 10-10 15-10 20 0" fill="none" stroke="#7aaa5a" stroke-width="2.5" stroke-linecap="round"/>
<!-- main mushroom -->
<g filter="url(#s)">
  <!-- stem -->
  <path d="M78 110h44v58c-6 12-32 12-44 0z" fill="url(#stem)" stroke="#c9b898" stroke-width="1.8"/>
  <!-- stem texture -->
  <path d="M86 130v30M100 125v40M114 130v30" stroke="#efe4cc" stroke-width="1.5" stroke-linecap="round"/>
  <!-- skirt/ring -->
  <path d="M74 118c10 6 42 6 52 0-4-6-14-8-26-8s-22 2-26 8z" fill="#f6edd8" stroke="#d8c9a8" stroke-width="1.2"/>
  <!-- cap -->
  <path d="M30 112c0-38 28-68 70-68s70 30 70 68c-20 16-120 16-140 0z" fill="url(#cap)" stroke="#8a2020" stroke-width="2"/>
  <!-- cap highlight -->
  <path d="M50 90c10-26 30-38 50-38" fill="none" stroke="#ffb0b0" stroke-width="4" stroke-linecap="round" opacity=".6"/>
  <!-- spots -->
  <g fill="#fff8f0">
    <circle cx="70" cy="70" r="10"/><circle cx="110" cy="58" r="12"/><circle cx="145" cy="78" r="9"/>
    <circle cx="55" cy="96" r="8"/><circle cx="100" cy="92" r="9"/><circle cx="150" cy="100" r="7"/>
    <circle cx="128" cy="78" r="5"/>
  </g>
  <g fill="#ffe8e0" opacity=".5">
    <circle cx="68" cy="68" r="4"/><circle cx="108" cy="56" r="5"/><circle cx="143" cy="76" r="3.5"/>
  </g>
</g>
<!-- caterpillar hint on top -->
<g transform="translate(112 28) scale(0.55)" filter="url(#s)">
  <ellipse cx="40" cy="30" rx="16" ry="12" fill="#93c878" stroke="#4a7a3a" stroke-width="2"/>
  <ellipse cx="18" cy="26" rx="14" ry="12" fill="#a8d88a" stroke="#4a7a3a" stroke-width="2"/>
  <circle cx="12" cy="22" r="2" fill="#2a3a2a"/><circle cx="22" cy="22" r="2" fill="#2a3a2a"/>
  <path d="M10 14q-4-10 0-14M20 12q2-10 6-14" stroke="#5a8a48" stroke-width="1.8" fill="none"/>
</g>
</svg>""")
