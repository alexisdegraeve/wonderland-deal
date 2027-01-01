from pathlib import Path
base = Path('src/assets/art')
def w(name, svg):
    (base / f'{name}.svg').write_text(svg.strip(), encoding='utf-8')
    print('wrote', name)

# ---------- TWEEDLE ----------
w('tweedle', r"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
<defs>
  <radialGradient id="bg" cx="50%" cy="40%" r="75%"><stop offset="0%" stop-color="#fff8ee"/><stop offset="100%" stop-color="#eadfca"/></radialGradient>
  <radialGradient id="skin" cx="45%" cy="35%" r="65%"><stop offset="0%" stop-color="#ffe8d4"/><stop offset="100%" stop-color="#f0cdb0"/></radialGradient>
  <linearGradient id="red" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#e85a5a"/><stop offset="100%" stop-color="#b83030"/></linearGradient>
  <linearGradient id="blue" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#5a86d8"/><stop offset="100%" stop-color="#2f5aa8"/></linearGradient>
  <filter id="s" x="-5%" y="-5%" width="110%" height="130%"><feDropShadow dx="0" dy="2" stdDeviation="2" flood-color="#000" flood-opacity=".18"/></filter>
</defs>
<rect width="200" height="200" rx="18" fill="url(#bg)"/>
<!-- bodies -->
<g filter="url(#s)">
  <!-- left twin -->
  <ellipse cx="68" cy="148" rx="28" ry="30" fill="#f4d86a" stroke="#c9a030" stroke-width="1.5"/>
  <path d="M50 132h36v10H50z" fill="#fff" opacity=".4"/>
  <circle cx="60" cy="138" r="3" fill="#e8c040" stroke="#c9a030" stroke-width="0.8"/>
  <circle cx="76" cy="138" r="3" fill="#e8c040" stroke="#c9a030" stroke-width="0.8"/>
  <!-- legs -->
  <path d="M58 176l-4 14M78 176l4 14" stroke="#5a4a30" stroke-width="4" stroke-linecap="round"/>
  <ellipse cx="52" cy="190" rx="8" ry="4" fill="#3a3a3a"/>
  <ellipse cx="84" cy="190" rx="8" ry="4" fill="#3a3a3a"/>
  <!-- right twin -->
  <ellipse cx="132" cy="148" rx="28" ry="30" fill="#f4d86a" stroke="#c9a030" stroke-width="1.5"/>
  <path d="M114 132h36v10h-36z" fill="#fff" opacity=".4"/>
  <circle cx="124" cy="138" r="3" fill="#e8c040" stroke="#c9a030" stroke-width="0.8"/>
  <circle cx="140" cy="138" r="3" fill="#e8c040" stroke="#c9a030" stroke-width="0.8"/>
  <path d="M122 176l-4 14M142 176l4 14" stroke="#5a4a30" stroke-width="4" stroke-linecap="round"/>
  <ellipse cx="116" cy="190" rx="8" ry="4" fill="#3a3a3a"/>
  <ellipse cx="148" cy="190" rx="8" ry="4" fill="#3a3a3a"/>
  <!-- arms linked -->
  <path d="M90 150q10 8 20 0" fill="none" stroke="#f4d86a" stroke-width="8" stroke-linecap="round"/>
</g>
<!-- heads -->
<g filter="url(#s)">
  <!-- left head -->
  <circle cx="68" cy="92" r="28" fill="url(#skin)" stroke="#d4a882" stroke-width="1.5"/>
  <path d="M44 80a24 14 0 0 1 48 0z" fill="url(#red)" stroke="#8a2020" stroke-width="1.2"/>
  <rect x="44" y="78" width="48" height="6" rx="2" fill="#cc4444"/>
  <path d="M66 66h4v14h-4z" fill="#cc4444"/>
  <ellipse cx="68" cy="64" rx="8" ry="5" fill="url(#red)" stroke="#8a2020" stroke-width="1"/>
  <!-- face left -->
  <circle cx="58" cy="96" r="4" fill="#fff" stroke="#8a7a6a" stroke-width="0.8"/>
  <circle cx="78" cy="96" r="4" fill="#fff" stroke="#8a7a6a" stroke-width="0.8"/>
  <circle cx="59" cy="96.5" r="2.2" fill="#4a78b8"/><circle cx="79" cy="96.5" r="2.2" fill="#4a78b8"/>
  <circle cx="59.5" cy="97" r="1.2" fill="#1a2a3a"/><circle cx="79.5" cy="97" r="1.2" fill="#1a2a3a"/>
  <circle cx="60.2" cy="95.5" r="0.8" fill="#fff"/><circle cx="80.2" cy="95.5" r="0.8" fill="#fff"/>
  <ellipse cx="56" cy="104" rx="4" ry="2.5" fill="#f2b0a8" opacity=".6"/>
  <ellipse cx="80" cy="104" rx="4" ry="2.5" fill="#f2b0a8" opacity=".6"/>
  <path d="M66 102q2 2 4 0" fill="none" stroke="#d1a88a" stroke-width="1.2"/>
  <path d="M60 110q8 6 16 0" fill="none" stroke="#a06050" stroke-width="1.6" stroke-linecap="round"/>

  <!-- right head -->
  <circle cx="132" cy="92" r="28" fill="url(#skin)" stroke="#d4a882" stroke-width="1.5"/>
  <path d="M108 80a24 14 0 0 1 48 0z" fill="url(#blue)" stroke="#1f3f7a" stroke-width="1.2"/>
  <rect x="108" y="78" width="48" height="6" rx="2" fill="#4470c8"/>
  <path d="M130 66h4v14h-4z" fill="#4470c8"/>
  <ellipse cx="132" cy="64" rx="8" ry="5" fill="url(#blue)" stroke="#1f3f7a" stroke-width="1"/>
  <!-- face right -->
  <circle cx="122" cy="96" r="4" fill="#fff" stroke="#8a7a6a" stroke-width="0.8"/>
  <circle cx="142" cy="96" r="4" fill="#fff" stroke="#8a7a6a" stroke-width="0.8"/>
  <circle cx="123" cy="96.5" r="2.2" fill="#4a78b8"/><circle cx="143" cy="96.5" r="2.2" fill="#4a78b8"/>
  <circle cx="123.5" cy="97" r="1.2" fill="#1a2a3a"/><circle cx="143.5" cy="97" r="1.2" fill="#1a2a3a"/>
  <circle cx="124.2" cy="95.5" r="0.8" fill="#fff"/><circle cx="144.2" cy="95.5" r="0.8" fill="#fff"/>
  <ellipse cx="120" cy="104" rx="4" ry="2.5" fill="#f2b0a8" opacity=".6"/>
  <ellipse cx="144" cy="104" rx="4" ry="2.5" fill="#f2b0a8" opacity=".6"/>
  <path d="M130 102q2 2 4 0" fill="none" stroke="#d1a88a" stroke-width="1.2"/>
  <path d="M124 110q8 6 16 0" fill="none" stroke="#a06050" stroke-width="1.6" stroke-linecap="round"/>
</g>
<!-- collar bows -->
<path d="M58 122l10 5 10-5-2 8-8 4-8-4z" fill="#fff" stroke="#d8d0c0" stroke-width="1"/>
<path d="M122 122l10 5 10-5-2 8-8 4-8-4z" fill="#fff" stroke="#d8d0c0" stroke-width="1"/>
</svg>""")

# ---------- GRYPHON ----------
w('gryphon', r"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
<defs>
  <radialGradient id="bg" cx="50%" cy="35%" r="75%"><stop offset="0%" stop-color="#f8f4ea"/><stop offset="100%" stop-color="#e6dcc8"/></radialGradient>
  <linearGradient id="feather" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#f5e8c8"/><stop offset="100%" stop-color="#d8c090"/></linearGradient>
  <linearGradient id="lion" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#e8c878"/><stop offset="100%" stop-color="#c09040"/></linearGradient>
  <linearGradient id="beak" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#f0c060"/><stop offset="100%" stop-color="#d09020"/></linearGradient>
  <filter id="s" x="-5%" y="-5%" width="110%" height="130%"><feDropShadow dx="0" dy="2" stdDeviation="2" flood-color="#000" flood-opacity=".18"/></filter>
</defs>
<rect width="200" height="200" rx="18" fill="url(#bg)"/>
<!-- wing -->
<g filter="url(#s)">
  <path d="M118 90c20-30 50-40 68-26-10 8-18 20-24 34-14 4-30 2-44-8z" fill="#eef4f8" stroke="#9ab0c0" stroke-width="1.5"/>
  <path d="M130 92c14-18 34-28 48-20M125 100c14-12 30-18 42-12M122 108c12-8 24-10 34-6" fill="none" stroke="#b8ccd8" stroke-width="1.5" stroke-linecap="round"/>
</g>
<!-- lion body -->
<g filter="url(#s)">
  <path d="M55 120c-10 18-10 36 4 48 10 8 28 8 40 0 6 8 18 10 28 4 10-6 14-18 10-32l-20-30z" fill="url(#lion)" stroke="#9a7030" stroke-width="1.8"/>
  <!-- tail -->
  <path d="M132 150c16 4 26-2 30-14" fill="none" stroke="#c09040" stroke-width="3" stroke-linecap="round"/>
  <path d="M160 132l6-6 2 8 6-2-4 8 4 6-8-2-4 6-2-8-8 2z" fill="#d8a040" stroke="#9a7030" stroke-width="1"/>
  <!-- back leg -->
  <path d="M120 160l6 24M134 158l4 26" stroke="#c09040" stroke-width="5" stroke-linecap="round"/>
  <path d="M118 184h16M132 184h14" stroke="#9a7030" stroke-width="4" stroke-linecap="round"/>
  <!-- front talon/leg -->
  <path d="M70 160l-4 24M84 164l0 22" stroke="#c09040" stroke-width="5" stroke-linecap="round"/>
  <path d="M60 184h18M78 186h14" stroke="#9a7030" stroke-width="4" stroke-linecap="round"/>
</g>
<!-- eagle head/neck -->
<g filter="url(#s)">
  <path d="M70 128c-10-10-16-28-10-46 4-12 16-20 30-20 10 0 20 6 26 16" fill="url(#feather)" stroke="#a09070" stroke-width="1.8"/>
  <!-- ear tufts -->
  <path d="M74 66l-10-18 14 10z" fill="url(#feather)" stroke="#a09070" stroke-width="1.2"/>
  <path d="M96 58l2-20 10 16z" fill="url(#feather)" stroke="#a09070" stroke-width="1.2"/>
  <!-- beak -->
  <path d="M46 92c-10 2-18 8-18 14 6 2 14 0 20-4z" fill="url(#beak)" stroke="#b07818" stroke-width="1.5"/>
  <path d="M48 100c-6 4-10 10-8 16 8-2 14-8 16-14z" fill="#d8a030" stroke="#b07818" stroke-width="1.2"/>
  <!-- eye -->
  <circle cx="78" cy="88" r="8" fill="#fff8d8" stroke="#8a7a50" stroke-width="1.2"/>
  <circle cx="76" cy="89" r="4.5" fill="#e8a030"/>
  <circle cx="75" cy="90" r="2.8" fill="#2a2010"/>
  <circle cx="77" cy="87.5" r="1.5" fill="#fff"/>
  <!-- fierce brow -->
  <path d="M66 78l18 4" stroke="#8a7040" stroke-width="2.5" stroke-linecap="round"/>
  <!-- feather detail -->
  <path d="M90 74c8 6 14 16 16 28M82 80c6 8 10 18 12 30" fill="none" stroke="#d8caa8" stroke-width="1.2"/>
</g>
<!-- claws on front -->
<g stroke="#b08020" stroke-width="1.5" stroke-linecap="round">
  <path d="M60 184l-4 6M66 186l-2 6M72 186l2 6"/>
  <path d="M78 186l-2 6M84 188l0 6M90 186l2 6"/>
</g>
</svg>""")

# ---------- CARDSOLDIER ----------
w('cardsoldier', r"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
<defs>
  <radialGradient id="bg" cx="50%" cy="35%" r="75%"><stop offset="0%" stop-color="#f8f4ee"/><stop offset="100%" stop-color="#e8e0d4"/></radialGradient>
  <filter id="s" x="-5%" y="-5%" width="110%" height="130%"><feDropShadow dx="0" dy="3" stdDeviation="3" flood-color="#000" flood-opacity=".2"/></filter>
</defs>
<rect width="200" height="200" rx="18" fill="url(#bg)"/>
<!-- spear -->
<g filter="url(#s)">
  <path d="M152 30v150" stroke="#8a7a60" stroke-width="5" stroke-linecap="round"/>
  <path d="M152 18l-10 22h20z" fill="#b0b0b8" stroke="#707078" stroke-width="1.5"/>
  <path d="M144 50h16" stroke="#c9a040" stroke-width="3"/>
</g>
<!-- card body -->
<g filter="url(#s)">
  <rect x="48" y="30" width="84" height="130" rx="8" fill="#fffaf6" stroke="#2a2a2a" stroke-width="2.5"/>
  <rect x="54" y="36" width="72" height="118" rx="5" fill="none" stroke="#e8d8d8" stroke-width="1"/>
  <!-- top-left pip -->
  <text x="60" y="58" font-family="Georgia,serif" font-size="22" font-weight="700" fill="#2a2a2a">5</text>
  <path d="M64 68l-5 6 5 6 5-6z" fill="#2a2a2a"/>
  <!-- bottom-right pip inverted -->
  <g transform="rotate(180 120 132)">
    <text x="108" y="142" font-family="Georgia,serif" font-size="22" font-weight="700" fill="#2a2a2a">5</text>
    <path d="M112 152l-5 6 5 6 5-6z" fill="#2a2a2a"/>
  </g>
  <!-- center pips -->
  <path d="M90 70l-9 11 9 11 9-11z" fill="#2a2a2a"/>
  <path d="M70 96l-9 11 9 11 9-11z" fill="#2a2a2a"/>
  <path d="M110 96l-9 11 9 11 9-11z" fill="#2a2a2a"/>
  <path d="M80 126l-7 9 7 9 7-9z" fill="#2a2a2a"/>
  <path d="M100 126l-7 9 7 9 7-9z" fill="#2a2a2a"/>
</g>
<!-- little arms/legs sticking out -->
<g stroke="#2a2a2a" stroke-width="3" stroke-linecap="round">
  <path d="M48 100l-16 10"/><path d="M132 96l20-10"/>
  <path d="M72 160l-8 24M108 160l8 24"/>
</g>
<!-- feet -->
<ellipse cx="62" cy="186" rx="10" ry="5" fill="#3a3a3a"/>
<ellipse cx="118" cy="186" rx="10" ry="5" fill="#3a3a3a"/>
<!-- hands -->
<circle cx="30" cy="112" r="5" fill="#f0d8c0" stroke="#d0b090" stroke-width="1"/>
</svg>""")

# ---------- TARTS ----------
w('tarts', r"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
<defs>
  <radialGradient id="bg" cx="50%" cy="40%" r="75%"><stop offset="0%" stop-color="#fff8f2"/><stop offset="100%" stop-color="#f0e0d0"/></radialGradient>
  <linearGradient id="crust" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#f0c888"/><stop offset="100%" stop-color="#d09040"/></linearGradient>
  <linearGradient id="filling" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#e85050"/><stop offset="100%" stop-color="#b02020"/></linearGradient>
  <filter id="s" x="-5%" y="-5%" width="110%" height="130%"><feDropShadow dx="0" dy="2" stdDeviation="2" flood-color="#000" flood-opacity=".18"/></filter>
</defs>
<rect width="200" height="200" rx="18" fill="url(#bg)"/>
<!-- plate -->
<g filter="url(#s)">
  <ellipse cx="100" cy="150" rx="82" ry="20" fill="#f0f0f2" stroke="#c8c8d0" stroke-width="2"/>
  <ellipse cx="100" cy="146" rx="68" ry="14" fill="none" stroke="#dcdce2" stroke-width="1.5"/>
  <ellipse cx="100" cy="144" rx="40" ry="7" fill="#f8f8fa"/>
</g>
<!-- tarts -->
<g filter="url(#s)">
  <!-- back left -->
  <g transform="translate(55 118)">
    <path d="M-22 10h44l-5 22c-8 6-26 6-34 0z" fill="url(#crust)" stroke="#b07030" stroke-width="1.5"/>
    <ellipse cx="0" cy="10" rx="24" ry="8" fill="#f4d090" stroke="#c08840" stroke-width="1.2"/>
    <ellipse cx="0" cy="8" rx="18" ry="5" fill="url(#filling)"/>
    <path d="M-10 2c-4-8 0-14 6-10 4-6 10-4 10 2 4 6 0 12-6 14-8-4-12-8-10-6z" fill="#ff7070"/>
    <circle cx="0" cy="4" r="4" fill="#c03030"/>
    <path d="M-2-2c0-4 4-4 4 0" fill="#60a848" stroke="#3a7a28" stroke-width="0.8"/>
  </g>
  <!-- back right -->
  <g transform="translate(140 120)">
    <path d="M-20 10h40l-4 20c-7 5-25 5-32 0z" fill="url(#crust)" stroke="#b07030" stroke-width="1.5"/>
    <ellipse cx="0" cy="10" rx="22" ry="7" fill="#f4d090" stroke="#c08840" stroke-width="1.2"/>
    <ellipse cx="0" cy="8" rx="16" ry="4.5" fill="url(#filling)"/>
    <path d="M-8 3c-4-7 0-12 5-9 4-5 9-3 9 2 3 5 0 10-5 12-7-3-10-7-9-5z" fill="#ff7070"/>
    <circle cx="0" cy="5" r="3.5" fill="#c03030"/>
  </g>
  <!-- front center (hero) -->
  <g transform="translate(100 132)">
    <path d="M-28 12h56l-6 26c-10 7-34 7-44 0z" fill="url(#crust)" stroke="#b07030" stroke-width="1.8"/>
    <!-- crust crimp -->
    <path d="M-28 12q4-4 8 0t8 0t8 0t8 0t8 0t8 0t8 0" fill="none" stroke="#d09040" stroke-width="1.5"/>
    <ellipse cx="0" cy="12" rx="30" ry="10" fill="#f4d090" stroke="#c08840" stroke-width="1.5"/>
    <ellipse cx="0" cy="9" rx="23" ry="6" fill="url(#filling)"/>
    <!-- heart decoration on top -->
    <path d="M0 0c-5-7-14-7-14 1 0 6 7 11 14 18 7-7 14-12 14-18 0-8-9-8-14-1z" fill="#ff6868" stroke="#d04040" stroke-width="1"/>
    <path d="M-4 -2c-2-3-6-2-6 1 0 2 3 4 6 7" fill="#ff9898" opacity=".7"/>
    <path d="M0 -10c0-5 5-6 5-2" fill="#6ab858" stroke="#3a8a28" stroke-width="1"/>
    <path d="M0 -10c0-5-5-6-5-2" fill="#6ab858" stroke="#3a8a28" stroke-width="1"/>
  </g>
</g>
<!-- sparkles / steam -->
<g fill="#f0d090" opacity=".7">
  <path d="M30 50l2 5 5 2-5 2-2 5-2-5-5-2 5-2z"/><path d="M170 60l1.5 4 4 1.5-4 1.5-1.5 4-1.5-4-4-1.5 4-1.5z"/>
</g>
<text x="100" y="192" font-family="Georgia,serif" font-size="10" fill="#a07060" text-anchor="middle" font-style="italic">Eat Me</text>
</svg>""")
