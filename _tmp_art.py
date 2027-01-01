from pathlib import Path
base = Path('src/assets/art')
base.mkdir(parents=True, exist_ok=True)

def w(name, svg):
    (base / f'{name}.svg').write_text(svg.strip(), encoding='utf-8')
    print('wrote', name)

# ---------- RABBIT (polished white rabbit with waistcoat & pocket watch) ----------
w('rabbit', r"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
<defs>
  <radialGradient id="bg" cx="50%" cy="35%" r="70%"><stop offset="0%" stop-color="#fff9ee"/><stop offset="100%" stop-color="#eadfbe"/></radialGradient>
  <linearGradient id="fur" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#ffffff"/><stop offset="100%" stop-color="#dde3ee"/></linearGradient>
  <linearGradient id="fur2" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#f4f6fb"/><stop offset="100%" stop-color="#cfd8e6"/></linearGradient>
  <linearGradient id="earIn" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#ffd6e3"/><stop offset="100%" stop-color="#f2a9c2"/></linearGradient>
  <linearGradient id="coat" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#c44a4a"/><stop offset="100%" stop-color="#8f2e2e"/></linearGradient>
  <linearGradient id="gold" x1="0" y1="0" x2="0.3" y2="1"><stop offset="0%" stop-color="#ffe28a"/><stop offset="100%" stop-color="#c9961a"/></linearGradient>
  <radialGradient id="cheek" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="#f7b7c8" stop-opacity="0.9"/><stop offset="100%" stop-color="#f7b7c8" stop-opacity="0"/></radialGradient>
  <filter id="soft" x="-5%" y="-5%" width="110%" height="120%"><feDropShadow dx="0" dy="2" stdDeviation="2" flood-color="#000" flood-opacity="0.18"/></filter>
</defs>
<rect width="200" height="200" rx="18" fill="url(#bg)"/>
<!-- decorative sparkles -->
<g fill="#e8c96a" opacity="0.7">
  <path d="M22 28l2 5 5 2-5 2-2 5-2-5-5-2 5-2z"/><path d="M172 36l1.5 4 4 1.5-4 1.5-1.5 4-1.5-4-4-1.5 4-1.5z"/>
  <path d="M160 160l2 5 5 2-5 2-2 5-2-5-5-2 5-2z" opacity=".5"/>
</g>
<!-- ears -->
<g filter="url(#soft)">
  <g transform="rotate(-12 78 55)">
    <ellipse cx="78" cy="48" rx="16" ry="46" fill="url(#fur)" stroke="#b8c4d8" stroke-width="1.5"/>
    <ellipse cx="78" cy="52" rx="9" ry="34" fill="url(#earIn)"/>
  </g>
  <g transform="rotate(12 122 55)">
    <ellipse cx="122" cy="48" rx="16" ry="46" fill="url(#fur)" stroke="#b8c4d8" stroke-width="1.5"/>
    <ellipse cx="122" cy="52" rx="9" ry="34" fill="url(#earIn)"/>
  </g>
</g>
<!-- body/coat -->
<g filter="url(#soft)">
  <path d="M62 128c-10 10-18 28-16 48h108c2-20-6-38-16-48l-8-10H70z" fill="url(#coat)" stroke="#6f2020" stroke-width="1.5"/>
  <!-- coat lapels -->
  <path d="M100 118l-14 28 14 30 14-30z" fill="#f6edd8" stroke="#d8c9a8" stroke-width="1"/>
  <path d="M100 118l-10 18 10 10 10-10z" fill="#f0e4c8"/>
  <!-- bow tie -->
  <path d="M90 122l10 6 10-6-2 10-8 4-8-4z" fill="#5a8fd6" stroke="#2f5f9a" stroke-width="1"/>
  <circle cx="100" cy="128" r="3" fill="#7fb0f0" stroke="#2f5f9a" stroke-width="0.8"/>
  <!-- buttons -->
  <circle cx="100" cy="150" r="3.2" fill="url(#gold)" stroke="#a97710" stroke-width="0.8"/>
  <circle cx="100" cy="164" r="3.2" fill="url(#gold)" stroke="#a97710" stroke-width="0.8"/>
</g>
<!-- head -->
<g filter="url(#soft)">
  <ellipse cx="100" cy="98" rx="38" ry="34" fill="url(#fur)" stroke="#b8c4d8" stroke-width="1.5"/>
  <!-- fluffy cheeks -->
  <ellipse cx="68" cy="104" rx="12" ry="10" fill="url(#fur2)"/>
  <ellipse cx="132" cy="104" rx="12" ry="10" fill="url(#fur2)"/>
  <!-- muzzle -->
  <ellipse cx="100" cy="110" rx="20" ry="15" fill="#fbfcff"/>
  <!-- cheeks blush -->
  <ellipse cx="76" cy="108" rx="7" ry="4.5" fill="url(#cheek)"/>
  <ellipse cx="124" cy="108" rx="7" ry="4.5" fill="url(#cheek)"/>
  <!-- eyes -->
  <g>
    <ellipse cx="86" cy="96" rx="5.5" ry="6.2" fill="#2f2a3a"/>
    <ellipse cx="114" cy="96" rx="5.5" ry="6.2" fill="#2f2a3a"/>
    <circle cx="88.2" cy="93.5" r="2.2" fill="#fff"/>
    <circle cx="116.2" cy="93.5" r="2.2" fill="#fff"/>
    <circle cx="84.5" cy="98.5" r="1" fill="#fff" opacity=".7"/>
    <circle cx="112.5" cy="98.5" r="1" fill="#fff" opacity=".7"/>
  </g>
  <!-- eyebrows -->
  <path d="M78 86q8-5 15-1" fill="none" stroke="#9aa8be" stroke-width="1.8" stroke-linecap="round"/>
  <path d="M122 86q-8-5-15-1" fill="none" stroke="#9aa8be" stroke-width="1.8" stroke-linecap="round"/>
  <!-- nose -->
  <path d="M95 106q5-4 10 0q-2 5-5 6q-3-1-5-6z" fill="#f2a7b8" stroke="#d48798" stroke-width="1"/>
  <!-- mouth -->
  <path d="M100 112v5M100 117q-6 5-10 1M100 117q6 5 10 1" fill="none" stroke="#9a8a96" stroke-width="1.6" stroke-linecap="round"/>
  <!-- whiskers -->
  <g stroke="#b5bfcc" stroke-width="1.2" stroke-linecap="round">
    <path d="M60 102l18 4M58 110l20 0M60 118l18-4"/>
    <path d="M140 102l-18 4M142 110l-20 0M140 118l-18-4"/>
  </g>
</g>
<!-- pocket watch -->
<g filter="url(#soft)" transform="translate(132 138) rotate(15)">
  <circle cx="0" cy="0" r="18" fill="url(#gold)" stroke="#a97710" stroke-width="1.8"/>
  <circle cx="0" cy="0" r="14" fill="#fffaf0" stroke="#d4b45a" stroke-width="1"/>
  <circle cx="0" cy="0" r="1.8" fill="#6a4a10"/>
  <path d="M0-9v9l6 4" fill="none" stroke="#6a4a10" stroke-width="1.8" stroke-linecap="round"/>
  <path d="M0-12v2M0 10v2M-12 0h2M10 0h2" stroke="#b08a2a" stroke-width="1.2" stroke-linecap="round"/>
  <rect x="-5" y="-27" width="10" height="7" rx="2" fill="url(#gold)" stroke="#a97710" stroke-width="1"/>
  <circle cx="0" cy="-30" r="4" fill="none" stroke="#c9961a" stroke-width="1.8"/>
</g>
<!-- collar hint -->
<path d="M72 126q28 10 56 0" fill="none" stroke="#6f2020" stroke-width="1" opacity=".5"/>
</svg>""")
