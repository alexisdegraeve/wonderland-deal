from pathlib import Path
base = Path('src/assets/art')
def w(name, svg):
    (base / f'{name}.svg').write_text(svg.strip(), encoding='utf-8')
    print('wrote', name)

w('potion', r"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
<defs>
  <radialGradient id="bg" cx="50%" cy="40%" r="75%"><stop offset="0%" stop-color="#f4efff"/><stop offset="100%" stop-color="#ddd0f0"/></radialGradient>
  <linearGradient id="glass" x1="0" y1="0" x2="0.3" y2="1"><stop offset="0%" stop-color="#e8f4ff" stop-opacity=".9"/><stop offset="100%" stop-color="#b8d8f0" stop-opacity=".7"/></linearGradient>
  <linearGradient id="liquid" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#ff9ad0"/><stop offset="100%" stop-color="#d04090"/></linearGradient>
  <linearGradient id="cork" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#d4a86a"/><stop offset="100%" stop-color="#8a5a2a"/></linearGradient>
  <filter id="s" x="-10%" y="-5%" width="120%" height="130%"><feDropShadow dx="0" dy="3" stdDeviation="3" flood-color="#000" flood-opacity=".2"/></filter>
</defs>
<rect width="200" height="200" rx="18" fill="url(#bg)"/>
<!-- sparkles -->
<g fill="#e8b8f0">
  <path d="M30 50l2 5 5 2-5 2-2 5-2-5-5-2 5-2z"/><path d="M168 60l2 5 5 2-5 2-2 5-2-5-5-2 5-2z"/>
  <circle cx="45" cy="150" r="3" opacity=".5"/><circle cx="160" cy="140" r="4" opacity=".4"/>
</g>
<g filter="url(#s)">
  <!-- cork -->
  <rect x="86" y="22" width="28" height="20" rx="4" fill="url(#cork)" stroke="#7a4a20" stroke-width="1.5"/>
  <path d="M90 28h20M90 34h20" stroke="#b88850" stroke-width="1" opacity=".6"/>
  <!-- neck -->
  <path d="M84 40h32v18l-8 10h-16l-8-10z" fill="url(#glass)" stroke="#8aa8c0" stroke-width="1.5"/>
  <!-- bottle body -->
  <path d="M92 68h16l10 18c18 10 28 28 28 48 0 28-20 44-46 44S54 162 54 134c0-20 10-38 28-48z" fill="url(#glass)" stroke="#8aa8c0" stroke-width="2"/>
  <!-- liquid -->
  <path d="M62 128c10 10 30 10 38 0s28-10 38 0v10c0 24-18 38-38 38s-38-14-38-38z" fill="url(#liquid)" opacity=".85"/>
  <path d="M66 136c10 8 26 8 34 0s24-8 34 0" fill="none" stroke="#ffb8dc" stroke-width="2" opacity=".8"/>
  <!-- bubbles -->
  <g fill="#ffd0e8" opacity=".8">
    <circle cx="82" cy="150" r="5"/><circle cx="118" cy="158" r="4"/><circle cx="100" cy="144" r="3"/>
    <circle cx="130" cy="142" r="2.5"/><circle cx="74" cy="164" r="3.5"/>
  </g>
  <!-- glass highlights -->
  <path d="M70 90c-6 10-10 24-8 38" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".7"/>
  <path d="M74 140c2 10 8 18 16 22" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" opacity=".5"/>
  <ellipse cx="122" cy="96" rx="5" ry="10" fill="#fff" opacity=".35"/>
  <!-- label/tag -->
  <g transform="translate(100 112) rotate(-5)">
    <rect x="-26" y="-12" width="52" height="28" rx="3" fill="#fff8ee" stroke="#d8c8a8" stroke-width="1"/>
    <text x="0" y="6" font-family="Georgia,serif" font-size="14" fill="#a03060" text-anchor="middle" font-weight="700" font-style="italic">Drink Me</text>
  </g>
  <!-- string tag -->
  <path d="M114 38c10 6 16 14 14 24" fill="none" stroke="#c9b898" stroke-width="1.2"/>
</g>
</svg>""")

w('key', r"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
<defs>
  <radialGradient id="bg" cx="50%" cy="40%" r="75%"><stop offset="0%" stop-color="#fbf6ea"/><stop offset="100%" stop-color="#ece0c4"/></radialGradient>
  <linearGradient id="gold" x1="0" y1="0" x2="0.3" y2="1"><stop offset="0%" stop-color="#ffe88a"/><stop offset="0.5" stop-color="#f0c848"/><stop offset="100%" stop-color="#c09018"/></linearGradient>
  <linearGradient id="gold2" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#fff2a8"/><stop offset="100%" stop-color="#d8a828"/></linearGradient>
  <filter id="s" x="-5%" y="-5%" width="115%" height="130%"><feDropShadow dx="0" dy="3" stdDeviation="3" flood-color="#000" flood-opacity=".2"/></filter>
</defs>
<rect width="200" height="200" rx="18" fill="url(#bg)"/>
<!-- sparkles -->
<g fill="#ecd060" opacity=".7">
  <path d="M28 44l2 5 5 2-5 2-2 5-2-5-5-2 5-2z"/><path d="M170 150l2 5 5 2-5 2-2 5-2-5-5-2 5-2z"/>
</g>
<g filter="url(#s)" transform="translate(10 10) rotate(-10 90 90)">
  <!-- ornate bow (handle) -->
  <circle cx="62" cy="90" r="34" fill="none" stroke="url(#gold)" stroke-width="10"/>
  <circle cx="62" cy="90" r="34" fill="none" stroke="#b08010" stroke-width="1.5"/>
  <circle cx="62" cy="90" r="22" fill="none" stroke="url(#gold2)" stroke-width="5"/>
  <circle cx="62" cy="90" r="22" fill="none" stroke="#b08010" stroke-width="1"/>
  <!-- filigree inside bow -->
  <path d="M62 68v44M40 90h44" stroke="#d4a830" stroke-width="2.5"/>
  <circle cx="62" cy="90" r="8" fill="none" stroke="#d4a830" stroke-width="2"/>
  <circle cx="62" cy="90" r="3" fill="#f0d060"/>
  <!-- decorative shoulders -->
  <path d="M92 82c6-6 14-6 20 0l-4 8H96z" fill="url(#gold)" stroke="#a07010" stroke-width="1.2"/>
  <path d="M92 98c6 6 14 6 20 0l-4-8H96z" fill="url(#gold)" stroke="#a07010" stroke-width="1.2"/>
  <!-- shaft -->
  <rect x="94" y="84" width="78" height="12" rx="3" fill="url(#gold)" stroke="#a07010" stroke-width="1.5"/>
  <rect x="98" y="87" width="70" height="2" rx="1" fill="#fff0a0" opacity=".6"/>
  <!-- bit/teeth -->
  <path d="M150 96v28h10v-8h-4v-6h8v-14z" fill="url(#gold)" stroke="#a07010" stroke-width="1.5"/>
  <path d="M164 96v14h8v-6h-4v-8z" fill="url(#gold)" stroke="#a07010" stroke-width="1.5"/>
  <!-- tip -->
  <path d="M172 84h6v12h-6z" fill="url(#gold2)" stroke="#a07010" stroke-width="1.2"/>
</g>
<!-- small keyhole motif -->
<g transform="translate(150 145)" opacity=".35">
  <circle cx="0" cy="0" r="10" fill="none" stroke="#8a7030" stroke-width="2"/>
  <path d="M-5 5h10l-3 16h-4z" fill="#8a7030"/>
</g>
</svg>""")

w('door', r"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
<defs>
  <radialGradient id="bg" cx="50%" cy="35%" r="75%"><stop offset="0%" stop-color="#f6f0e4"/><stop offset="100%" stop-color="#e0d4c0"/></radialGradient>
  <linearGradient id="wood" x1="0" y1="0" x2="0.2" y2="1"><stop offset="0%" stop-color="#a06840"/><stop offset="100%" stop-color="#5a3218"/></linearGradient>
  <linearGradient id="wood2" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#c08858"/><stop offset="100%" stop-color="#7a4a28"/></linearGradient>
  <linearGradient id="gold" x1="0" y1="0" x2="0.3" y2="1"><stop offset="0%" stop-color="#ffe88a"/><stop offset="100%" stop-color="#c99618"/></linearGradient>
  <filter id="s" x="-5%" y="-5%" width="110%" height="130%"><feDropShadow dx="0" dy="3" stdDeviation="3" flood-color="#000" flood-opacity=".22"/></filter>
</defs>
<rect width="200" height="200" rx="18" fill="url(#bg)"/>
<!-- frame -->
<g filter="url(#s)">
  <path d="M45 180V70c0-34 24-54 55-54s55 20 55 54v110z" fill="#6a4028" stroke="#3a1e10" stroke-width="2"/>
  <path d="M54 180V72c0-30 20-48 46-48s46 18 46 48v108z" fill="url(#wood)"/>
  <!-- panels -->
  <path d="M64 100V76c0-22 16-36 36-36s36 14 36 36v24z" fill="url(#wood2)" stroke="#5a3218" stroke-width="1.5"/>
  <path d="M68 98V78c0-18 14-30 32-30s32 12 32 30v20z" fill="none" stroke="#d4a878" stroke-width="1" opacity=".5"/>
  <rect x="64" y="108" width="72" height="64" rx="4" fill="url(#wood2)" stroke="#5a3218" stroke-width="1.5"/>
  <rect x="68" y="112" width="64" height="56" rx="2" fill="none" stroke="#d4a878" stroke-width="1" opacity=".5"/>
  <!-- arch detail -->
  <path d="M100 40v20M82 50l6 10M118 50l-6 10" stroke="#d4a878" stroke-width="1.5" stroke-linecap="round" opacity=".5"/>
  <!-- doorknob -->
  <circle cx="128" cy="120" r="8" fill="url(#gold)" stroke="#a07010" stroke-width="1.5"/>
  <circle cx="128" cy="120" r="4" fill="#ffe88a"/>
  <circle cx="126" cy="118" r="1.5" fill="#fff8c0"/>
  <!-- keyhole -->
  <circle cx="128" cy="138" r="4" fill="#2a1a10"/>
  <path d="M125 138h6l-2 10h-2z" fill="#2a1a10"/>
</g>
<!-- vines -->
<g fill="none" stroke="#6a9a50" stroke-width="2.5" stroke-linecap="round">
  <path d="M45 90c-8-10-6-20 4-28"/>
  <path d="M155 90c8-10 6-20-4-28"/>
  <path d="M44 130c-10 0-14-10-10-20"/>
  <path d="M156 130c10 0 14-10 10-20"/>
</g>
<g fill="#7ab860">
  <ellipse cx="42" cy="60" rx="6" ry="4" transform="rotate(-30 42 60)"/>
  <ellipse cx="52" cy="52" rx="6" ry="4" transform="rotate(20 52 52)"/>
  <ellipse cx="36" cy="78" rx="6" ry="4" transform="rotate(-50 36 78)"/>
  <ellipse cx="158" cy="60" rx="6" ry="4" transform="rotate(30 158 60)"/>
  <ellipse cx="148" cy="52" rx="6" ry="4" transform="rotate(-20 148 52)"/>
  <ellipse cx="164" cy="78" rx="6" ry="4" transform="rotate(50 164 78)"/>
</g>
<!-- small "Drink Me" bottle at base -->
<g transform="translate(160 165) scale(0.5)" filter="url(#s)">
  <rect x="-6" y="-18" width="12" height="6" rx="2" fill="#c9a45a"/>
  <path d="M-8-12h16l4 10v14a10 8 0 0 1-24 0V-2z" fill="#d7eef8" stroke="#7aa6c0" stroke-width="1.5"/>
  <path d="M-10 6q10 6 20 0v6a10 8 0 0 1-20 0z" fill="#8fd0f0" opacity=".8"/>
</g>
</svg>""")

w('croquet', r"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
<defs>
  <radialGradient id="bg" cx="50%" cy="40%" r="75%"><stop offset="0%" stop-color="#f4f8ee"/><stop offset="100%" stop-color="#d8e8cc"/></radialGradient>
  <linearGradient id="mallet" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#d09060"/><stop offset="100%" stop-color="#8a5030"/></linearGradient>
  <linearGradient id="flamingo" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#ffb0c8"/><stop offset="100%" stop-color="#e87898"/></linearGradient>
  <filter id="s" x="-5%" y="-5%" width="110%" height="130%"><feDropShadow dx="0" dy="2" stdDeviation="2" flood-color="#000" flood-opacity=".18"/></filter>
</defs>
<rect width="200" height="200" rx="18" fill="url(#bg)"/>
<!-- grass ground -->
<path d="M0 165h200v35H0z" fill="#a8d088" opacity=".5"/>
<path d="M20 170c8-12 14-12 20 0 8-14 14-14 22 0 8-12 14-12 22 0 8-14 14-14 22 0 8-12 14-12 22 0 8-14 14-14 22 0 8-10 12-10 18 0" fill="none" stroke="#7aaa58" stroke-width="2.2" stroke-linecap="round"/>
<!-- wicket (card soldier arch) -->
<g filter="url(#s)">
  <path d="M130 170V110c0-14 10-24 22-24s22 10 22 24v60" fill="none" stroke="#f0e8d8" stroke-width="10" stroke-linecap="round"/>
  <path d="M130 170V110c0-14 10-24 22-24s22 10 22 24v60" fill="none" stroke="#e8dcd0" stroke-width="6" stroke-linecap="round"/>
  <!-- card soldier as wicket decoration -->
  <rect x="144" y="92" width="16" height="24" rx="2" fill="#fff" stroke="#d84040" stroke-width="1"/>
  <path d="M152 98l-3 4 3 4 3-4z" fill="#d84040"/>
</g>
<!-- hedgehog ball -->
<g filter="url(#s)" transform="translate(118 152)">
  <ellipse cx="0" cy="0" rx="18" ry="14" fill="#b09070" stroke="#7a5a3a" stroke-width="1.5"/>
  <!-- spines -->
  <g stroke="#6a4a2a" stroke-width="1.5" stroke-linecap="round">
    <path d="M-14-8l-6-6M-8-12l-4-8M0-14v-8M8-12l4-8M14-8l6-6M16-2l8-2M-16-2l-8-2"/>
  </g>
  <!-- face -->
  <ellipse cx="-6" cy="2" rx="7" ry="6" fill="#f0dcc8"/>
  <circle cx="-9" cy="0" r="2" fill="#2a2a2a"/><circle cx="-8.3" cy="-0.7" r="0.7" fill="#fff"/>
  <ellipse cx="-12" cy="4" rx="2.5" ry="1.8" fill="#3a2a1a"/>
  <path d="M-2 6l4 2M-2 8l4 0" stroke="#7a5a3a" stroke-width="1"/>
  <!-- little feet curled -->
  <path d="M6 12q4 4 2 8M-4 12q-2 4 0 8" fill="none" stroke="#d0b090" stroke-width="2" stroke-linecap="round"/>
</g>
<!-- flamingo mallet -->
<g filter="url(#s)">
  <!-- handle (neck) -->
  <path d="M60 40c-10 20-14 50-6 90" fill="none" stroke="url(#flamingo)" stroke-width="10" stroke-linecap="round"/>
  <path d="M60 40c-10 20-14 50-6 90" fill="none" stroke="#ffcede" stroke-width="4" stroke-linecap="round"/>
  <!-- head (mallet head) -->
  <g transform="translate(54 136)">
    <path d="M0-10c-18 0-30 10-30 22 0 8 6 14 16 14h28c6 0 10-4 10-10 0-10-8-18-24-26z" fill="url(#flamingo)" stroke="#d06080" stroke-width="1.8"/>
    <!-- beak -->
    <path d="M-30 10c-10 2-16 8-16 14 8 2 18-2 24-8z" fill="#1a1a1a"/>
    <path d="M-30 14c-6 2-10 6-10 10 6 0 12-2 16-6z" fill="#f0d060"/>
    <!-- eye -->
    <circle cx="-6" cy="2" r="5" fill="#fff8e8" stroke="#d0a0a8" stroke-width="1"/>
    <circle cx="-7" cy="2.5" r="2.8" fill="#f0d060"/>
    <circle cx="-7.5" cy="3" r="1.6" fill="#2a2a2a"/>
    <circle cx="-6" cy="1.5" r="0.9" fill="#fff"/>
    <!-- feather detail -->
    <path d="M10-4c8-6 18-6 24 0" fill="none" stroke="#f090a8" stroke-width="1.5"/>
  </g>
  <!-- legs/feet at top -->
  <path d="M56 38l-10-14M64 38l8-14" stroke="#f0a0b8" stroke-width="3" stroke-linecap="round"/>
  <path d="M44 24l-6 4 10 0M74 24l6 4-10 0" fill="#f0a0b8" stroke="#d06080" stroke-width="1"/>
</g>
</svg>""")

w('pocketwatch', r"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
<defs>
  <radialGradient id="bg" cx="50%" cy="40%" r="75%"><stop offset="0%" stop-color="#fbf6e8"/><stop offset="100%" stop-color="#ece0c4"/></radialGradient>
  <linearGradient id="gold" x1="0" y1="0" x2="0.3" y2="1"><stop offset="0%" stop-color="#ffe88a"/><stop offset="0.4" stop-color="#f0c848"/><stop offset="100%" stop-color="#b88818"/></linearGradient>
  <linearGradient id="gold2" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#fff2a8"/><stop offset="100%" stop-color="#d8a828"/></linearGradient>
  <radialGradient id="face" cx="45%" cy="35%" r="65%"><stop offset="0%" stop-color="#fffdf6"/><stop offset="100%" stop-color="#f0e8d0"/></radialGradient>
  <filter id="s" x="-5%" y="-5%" width="115%" height="130%"><feDropShadow dx="0" dy="3" stdDeviation="3" flood-color="#000" flood-opacity=".22"/></filter>
</defs>
<rect width="200" height="200" rx="18" fill="url(#bg)"/>
<g filter="url(#s)">
  <!-- chain -->
  <path d="M100 30c0-10 10-16 20-12s12 16 4 22" fill="none" stroke="#d4a830" stroke-width="3" stroke-linecap="round"/>
  <g stroke="#d4a830" stroke-width="2.5" fill="none">
    <ellipse cx="128" cy="46" rx="5" ry="7" transform="rotate(20 128 46)"/>
    <ellipse cx="136" cy="58" rx="5" ry="7" transform="rotate(30 136 58)"/>
    <ellipse cx="142" cy="72" rx="5" ry="7" transform="rotate(40 142 72)"/>
    <ellipse cx="146" cy="86" rx="5" ry="7" transform="rotate(55 146 86)"/>
  </g>
  <!-- crown/ring -->
  <circle cx="100" cy="38" r="8" fill="none" stroke="url(#gold)" stroke-width="4"/>
  <rect x="92" y="42" width="16" height="12" rx="3" fill="url(#gold)" stroke="#a07010" stroke-width="1.5"/>
  <circle cx="100" cy="30" r="5" fill="none" stroke="#d4a830" stroke-width="3"/>
  <!-- outer case -->
  <circle cx="100" cy="112" r="58" fill="url(#gold)" stroke="#a07010" stroke-width="2.5"/>
  <circle cx="100" cy="112" r="52" fill="url(#gold2)" stroke="#c09020" stroke-width="1"/>
  <!-- inner face -->
  <circle cx="100" cy="112" r="46" fill="url(#face)" stroke="#d4c090" stroke-width="1.5"/>
  <!-- roman numerals -->
  <g font-family="Georgia,serif" font-size="12" fill="#5a4a2a" text-anchor="middle" font-weight="700">
    <text x="100" y="78">XII</text>
    <text x="134" y="87">I</text>
    <text x="150" y="104">II</text>
    <text x="156" y="124">III</text>
    <text x="148" y="144">IV</text>
    <text x="132" y="158">V</text>
    <text x="100" y="164">VI</text>
    <text x="68" y="158">VII</text>
    <text x="52" y="144">VIII</text>
    <text x="44" y="124">IX</text>
    <text x="50" y="104">X</text>
    <text x="66" y="87">XI</text>
  </g>
  <!-- minute marks -->
  <g stroke="#a09070" stroke-width="1">
    <circle cx="100" cy="70" r="1.5" fill="#a09070"/>
    <circle cx="142" cy="112" r="1.5" fill="#a09070"/>
    <circle cx="100" cy="154" r="1.5" fill="#a09070"/>
    <circle cx="58" cy="112" r="1.5" fill="#a09070"/>
  </g>
  <!-- hands -->
  <path d="M100 112V84" stroke="#2a2a2a" stroke-width="3.5" stroke-linecap="round"/>
  <path d="M100 112l22 14" stroke="#2a2a2a" stroke-width="2.5" stroke-linecap="round"/>
  <path d="M100 112l-10 20" stroke="#b04040" stroke-width="1.5" stroke-linecap="round"/>
  <circle cx="100" cy="112" r="5" fill="url(#gold)" stroke="#a07010" stroke-width="1"/>
  <circle cx="100" cy="112" r="2" fill="#6a5010"/>
  <!-- decorative filigree -->
  <path d="M100 72c-4 6-4 10 0 14 4-4 4-8 0-14z" fill="none" stroke="#d8c8a0" stroke-width="1" opacity=".7"/>
</g>
</svg>""")
