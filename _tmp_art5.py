from pathlib import Path
base = Path('src/assets/art')
def w(name, svg):
    (base / f'{name}.svg').write_text(svg.strip(), encoding='utf-8')
    print('wrote', name)

# ---------- DORMOUSE ----------
w('dormouse', r"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
<defs>
  <radialGradient id="bg" cx="50%" cy="40%" r="75%"><stop offset="0%" stop-color="#fff8ee"/><stop offset="100%" stop-color="#eadcc4"/></radialGradient>
  <linearGradient id="fur" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#d8b07a"/><stop offset="100%" stop-color="#a06a3a"/></linearGradient>
  <linearGradient id="fur2" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#f2ddb8"/><stop offset="100%" stop-color="#d0a870"/></linearGradient>
  <linearGradient id="cup" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#f8f2e8"/><stop offset="100%" stop-color="#e0d4c0"/></linearGradient>
  <filter id="s" x="-5%" y="-5%" width="110%" height="130%"><feDropShadow dx="0" dy="2" stdDeviation="2" flood-color="#000" flood-opacity=".18"/></filter>
</defs>
<rect width="200" height="200" rx="18" fill="url(#bg)"/>
<!-- teapot behind -->
<g filter="url(#s)" opacity=".9">
  <ellipse cx="150" cy="70" rx="28" ry="22" fill="#d8a0b8" stroke="#a06078" stroke-width="1.5"/>
  <path d="M178 70q12 4 8 16-3 8-12 6" fill="none" stroke="#a06078" stroke-width="2.5"/>
  <path d="M132 62l-10-10 6 2" fill="none" stroke="#a06078" stroke-width="2.5" stroke-linecap="round"/>
  <circle cx="150" cy="48" r="5" fill="#e0b0c8" stroke="#a06078" stroke-width="1.2"/>
  <path d="M142 58h16" stroke="#f0d0dc" stroke-width="1.5"/>
</g>
<!-- big teacup -->
<g filter="url(#s)">
  <path d="M40 110h120v18c0 28-27 44-60 44s-60-16-60-44z" fill="url(#cup)" stroke="#b8a888" stroke-width="2"/>
  <ellipse cx="100" cy="110" rx="60" ry="14" fill="#fffaf2" stroke="#b8a888" stroke-width="2"/>
  <ellipse cx="100" cy="110" rx="52" ry="9" fill="#e8dcc8"/>
  <!-- handle -->
  <path d="M160 120q26 6 18 30-6 18-24 14" fill="none" stroke="#b8a888" stroke-width="5" stroke-linecap="round"/>
  <path d="M160 120q26 6 18 30-6 18-24 14" fill="none" stroke="#e8dcc8" stroke-width="2" stroke-linecap="round"/>
  <!-- saucer -->
  <ellipse cx="100" cy="175" rx="78" ry="12" fill="#efe6d4" stroke="#b8a888" stroke-width="2"/>
  <ellipse cx="100" cy="172" rx="55" ry="6" fill="none" stroke="#d8ccb8" stroke-width="1"/>
  <!-- pattern on cup -->
  <path d="M55 140c10 6 20 6 30 0s20-6 30 0 20 6 30 0" fill="none" stroke="#d8b0c0" stroke-width="2"/>
  <path d="M55 150c10 5 20 5 30 0s20-5 30 0 20 5 30 0" fill="none" stroke="#d8b0c0" stroke-width="1.5" opacity=".6"/>
</g>
<!-- dormouse peeking out -->
<g filter="url(#s)">
  <!-- ears -->
  <circle cx="78" cy="82" r="14" fill="url(#fur)" stroke="#8a5a30" stroke-width="1.5"/>
  <circle cx="78" cy="82" r="8" fill="#f0d8c0"/>
  <circle cx="122" cy="82" r="14" fill="url(#fur)" stroke="#8a5a30" stroke-width="1.5"/>
  <circle cx="122" cy="82" r="8" fill="#f0d8c0"/>
  <!-- head -->
  <ellipse cx="100" cy="100" rx="28" ry="24" fill="url(#fur)" stroke="#8a5a30" stroke-width="1.5"/>
  <ellipse cx="100" cy="108" rx="16" ry="12" fill="url(#fur2)"/>
  <!-- sleepy eyes -->
  <path d="M86 98q6 4 12 0" fill="none" stroke="#5a3a20" stroke-width="2" stroke-linecap="round"/>
  <path d="M102 98q6 4 12 0" fill="none" stroke="#5a3a20" stroke-width="2" stroke-linecap="round"/>
  <path d="M88 100q4 2 8 0" fill="none" stroke="#8a6a50" stroke-width="1" stroke-linecap="round"/>
  <path d="M104 100q4 2 8 0" fill="none" stroke="#8a6a50" stroke-width="1" stroke-linecap="round"/>
  <!-- nose -->
  <ellipse cx="100" cy="108" rx="4" ry="3" fill="#d09080"/>
  <!-- mouth sleepy smile -->
  <path d="M96 114q4 3 8 0" fill="none" stroke="#8a5a40" stroke-width="1.4" stroke-linecap="round"/>
  <!-- whiskers -->
  <g stroke="#c9a888" stroke-width="1" stroke-linecap="round">
    <path d="M72 106l14 2M72 112l14-2M128 106l-14 2M128 112l-14-2"/>
  </g>
  <!-- little paws on rim -->
  <ellipse cx="72" cy="112" rx="7" ry="5" fill="url(#fur2)" stroke="#8a5a30" stroke-width="1"/>
  <ellipse cx="128" cy="112" rx="7" ry="5" fill="url(#fur2)" stroke="#8a5a30" stroke-width="1"/>
</g>
<!-- Zzz -->
<g fill="#8a7a9a" font-family="Georgia,serif" font-weight="700">
  <text x="130" y="58" font-size="16">z</text>
  <text x="142" y="44" font-size="20">z</text>
  <text x="158" y="28" font-size="24">Z</text>
</g>
</svg>""")

# ---------- TEACUP ----------
w('teacup', r"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
<defs>
  <radialGradient id="bg" cx="50%" cy="40%" r="75%"><stop offset="0%" stop-color="#fffaf2"/><stop offset="100%" stop-color="#efe4cc"/></radialGradient>
  <linearGradient id="porcelain" x1="0" y1="0" x2="0.2" y2="1"><stop offset="0%" stop-color="#ffffff"/><stop offset="100%" stop-color="#e8e0d4"/></linearGradient>
  <linearGradient id="tea" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#d0a060"/><stop offset="100%" stop-color="#8a5a2a"/></linearGradient>
  <filter id="s" x="-5%" y="-5%" width="110%" height="130%"><feDropShadow dx="0" dy="3" stdDeviation="3" flood-color="#000" flood-opacity=".18"/></filter>
</defs>
<rect width="200" height="200" rx="18" fill="url(#bg)"/>
<!-- steam -->
<g fill="none" stroke="#c9d8e4" stroke-width="2.5" stroke-linecap="round">
  <path d="M75 58c6-10-4-18 4-28"/>
  <path d="M100 52c6-10-4-18 4-28"/>
  <path d="M125 58c6-10-4-18 4-28"/>
</g>
<!-- saucer -->
<g filter="url(#s)">
  <ellipse cx="100" cy="150" rx="78" ry="16" fill="url(#porcelain)" stroke="#c9bda8" stroke-width="2"/>
  <ellipse cx="100" cy="146" rx="56" ry="8" fill="none" stroke="#e0d8c8" stroke-width="1.5"/>
  <ellipse cx="100" cy="144" rx="30" ry="4" fill="#f0eae0"/>
</g>
<!-- cup -->
<g filter="url(#s)">
  <path d="M42 88h116v16c0 30-26 50-58 50s-58-20-58-50z" fill="url(#porcelain)" stroke="#c9bda8" stroke-width="2"/>
  <ellipse cx="100" cy="88" rx="58" ry="14" fill="#fffaf4" stroke="#c9bda8" stroke-width="2"/>
  <!-- tea surface -->
  <ellipse cx="100" cy="88" rx="50" ry="9" fill="url(#tea)"/>
  <ellipse cx="90" cy="86" rx="18" ry="4" fill="#e8c080" opacity=".5"/>
  <!-- handle -->
  <path d="M158 96q28 6 20 32-6 20-26 16" fill="none" stroke="#c9bda8" stroke-width="6" stroke-linecap="round"/>
  <path d="M158 96q28 6 20 32-6 20-26 16" fill="none" stroke="#f0eae0" stroke-width="2.5" stroke-linecap="round"/>
  <!-- floral pattern -->
  <g>
    <circle cx="70" cy="122" r="8" fill="none" stroke="#d4a0b0" stroke-width="1.5"/>
    <circle cx="70" cy="122" r="3" fill="#e8b8c8"/>
    <circle cx="100" cy="132" r="8" fill="none" stroke="#d4a0b0" stroke-width="1.5"/>
    <circle cx="100" cy="132" r="3" fill="#e8b8c8"/>
    <circle cx="130" cy="122" r="8" fill="none" stroke="#d4a0b0" stroke-width="1.5"/>
    <circle cx="130" cy="122" r="3" fill="#e8b8c8"/>
    <path d="M60 122c-6-10 2-16 10-10M80 122c6-10-2-16-10-10M90 132c-6-10 2-16 10-10M110 132c6-10-2-16-10-10M120 122c-6-10 2-16 10-10M140 122c6-10-2-16-10-10" fill="none" stroke="#9ab88a" stroke-width="1.2"/>
  </g>
  <!-- gold rim -->
  <ellipse cx="100" cy="88" rx="58" ry="14" fill="none" stroke="#e0c870" stroke-width="1.5"/>
  <path d="M42 104h116" stroke="#e0c870" stroke-width="1" opacity=".6"/>
</g>
<!-- spoon -->
<g filter="url(#s)" transform="translate(140 70) rotate(20)">
  <rect x="-3" y="0" width="6" height="70" rx="2" fill="#d8d8e0" stroke="#a8a8b8" stroke-width="1"/>
  <ellipse cx="0" cy="74" rx="8" ry="11" fill="#e0e0e8" stroke="#a8a8b8" stroke-width="1"/>
</g>
</svg>""")

# ---------- TABLE ----------
w('table', r"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
<defs>
  <radialGradient id="bg" cx="50%" cy="35%" r="75%"><stop offset="0%" stop-color="#f8f4ea"/><stop offset="100%" stop-color="#e6daca"/></radialGradient>
  <linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#c09060"/><stop offset="100%" stop-color="#7a5030"/></linearGradient>
  <linearGradient id="cloth" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#fffaf2"/><stop offset="100%" stop-color="#efe4d0"/></linearGradient>
  <filter id="s" x="-5%" y="-5%" width="110%" height="130%"><feDropShadow dx="0" dy="2" stdDeviation="2" flood-color="#000" flood-opacity=".18"/></filter>
</defs>
<rect width="200" height="200" rx="18" fill="url(#bg)"/>
<!-- table -->
<g filter="url(#s)">
  <ellipse cx="100" cy="150" rx="80" ry="18" fill="#000" opacity=".1"/>
  <path d="M35 110h130v12c0 10-29 20-65 20s-65-10-65-20z" fill="url(#wood)" stroke="#6a4228" stroke-width="1.5"/>
  <ellipse cx="100" cy="110" rx="75" ry="22" fill="#d4a878" stroke="#6a4228" stroke-width="1.8"/>
  <ellipse cx="100" cy="108" rx="65" ry="17" fill="url(#cloth)" stroke="#e0d4c0" stroke-width="1"/>
  <!-- table legs -->
  <path d="M45 128l-6 40M155 128l6 40M100 142v34" stroke="#7a5030" stroke-width="6" stroke-linecap="round"/>
</g>
<!-- teapot -->
<g filter="url(#s)" transform="translate(100 78)">
  <ellipse cx="0" cy="10" rx="26" ry="20" fill="#f0a8c0" stroke="#b07088" stroke-width="1.5"/>
  <path d="M26 10q12 4 8 16-3 8-12 6" fill="none" stroke="#b07088" stroke-width="2.5"/>
  <path d="M-18 2l-12-10 8 2" fill="none" stroke="#b07088" stroke-width="2.5" stroke-linecap="round"/>
  <path d="M-6-10h12l4 6H-10z" fill="#e8a0b8" stroke="#b07088" stroke-width="1.2"/>
  <circle cx="0" cy="-12" r="4" fill="#f0b8cc" stroke="#b07088" stroke-width="1"/>
  <ellipse cx="-6" cy="4" rx="6" ry="4" fill="#f8c8d8" opacity=".6"/>
</g>
<!-- cups -->
<g filter="url(#s)">
  <g transform="translate(48 92)">
    <path d="M-14 0h28v6a14 10 0 0 1-28 0z" fill="#fffaf2" stroke="#c9bda8" stroke-width="1.2"/>
    <ellipse cx="0" cy="0" rx="14" ry="4" fill="#fff" stroke="#c9bda8" stroke-width="1"/>
    <path d="M14 2q8 2 6 8-2 4-8 3" fill="none" stroke="#c9bda8" stroke-width="1.8"/>
  </g>
  <g transform="translate(152 94)">
    <path d="M-14 0h28v6a14 10 0 0 1-28 0z" fill="#fffaf2" stroke="#c9bda8" stroke-width="1.2"/>
    <ellipse cx="0" cy="0" rx="14" ry="4" fill="#fff" stroke="#c9bda8" stroke-width="1"/>
    <path d="M-14 2q-8 2-6 8 2 4 8 3" fill="none" stroke="#c9bda8" stroke-width="1.8"/>
  </g>
</g>
<!-- cake -->
<g filter="url(#s)" transform="translate(100 100)">
  <ellipse cx="0" cy="6" rx="20" ry="6" fill="#f0e0d0"/>
  <path d="M-20-6h40v12c0 4-9 8-20 8s-20-4-20-8z" fill="#f4d8c8" stroke="#d8b8a0" stroke-width="1"/>
  <ellipse cx="0" cy="-6" rx="20" ry="6" fill="#ffe8d8" stroke="#d8b8a0" stroke-width="1"/>
  <path d="M-20-6c0-8 9-14 20-14s20 6 20 14" fill="#f8a0b8" stroke="#d07088" stroke-width="1"/>
  <ellipse cx="0" cy="-14" rx="6" ry="3" fill="#ff6080"/>
  <rect x="-1" y="-26" width="2" height="10" fill="#ffe080"/>
  <path d="M0-30c2-4 0-6-2-4 0 3 0 5 2 4z" fill="#ffb040"/>
</g>
</svg>""")
