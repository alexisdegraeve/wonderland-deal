from pathlib import Path
base = Path('src/assets/art')
def w(name, svg):
    (base / f'{name}.svg').write_text(svg.strip(), encoding='utf-8')
    print('wrote', name)

w('train', r"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
<defs>
  <radialGradient id="bg" cx="50%" cy="40%" r="75%"><stop offset="0%" stop-color="#f4f0ea"/><stop offset="100%" stop-color="#ddd6c8"/></radialGradient>
  <linearGradient id="body" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#6a7a8a"/><stop offset="100%" stop-color="#3a4652"/></linearGradient>
  <linearGradient id="body2" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#8a6a5a"/><stop offset="100%" stop-color="#5a3e30"/></linearGradient>
  <linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#f0d060"/><stop offset="100%" stop-color="#b89020"/></linearGradient>
  <filter id="s" x="-5%" y="-5%" width="110%" height="130%"><feDropShadow dx="0" dy="2" stdDeviation="2" flood-color="#000" flood-opacity=".2"/></filter>
</defs>
<rect width="200" height="200" rx="18" fill="url(#bg)"/>
<!-- steam puffs -->
<g fill="#e8eef2" opacity=".8">
  <circle cx="60" cy="38" r="10"/><circle cx="74" cy="30" r="12"/><circle cx="90" cy="26" r="10"/><circle cx="104" cy="30" r="8"/>
  <circle cx="50" cy="46" r="7"/>
</g>
<!-- tracks -->
<g stroke="#8a7a60" stroke-width="3">
  <path d="M10 160h180"/><path d="M10 172h180"/>
  <g stroke-width="2.5">
    <path d="M25 156v20M45 156v20M65 156v20M85 156v20M105 156v20M125 156v20M145 156v20M165 156v20M185 156v20"/>
  </g>
</g>
<!-- train -->
<g filter="url(#s)">
  <!-- cabin -->
  <rect x="110" y="78" width="54" height="56" rx="4" fill="url(#body2)" stroke="#3a2820" stroke-width="1.8"/>
  <rect x="118" y="86" width="16" height="16" rx="2" fill="#d8eef8" stroke="#7aa0b8" stroke-width="1.2"/>
  <rect x="140" y="86" width="16" height="16" rx="2" fill="#d8eef8" stroke="#7aa0b8" stroke-width="1.2"/>
  <path d="M110 78h54" stroke="#d4a060" stroke-width="3"/>
  <!-- roof -->
  <path d="M106 78h62l-4-10h-54z" fill="#5a3e30" stroke="#3a2820" stroke-width="1.5"/>
  <!-- boiler -->
  <rect x="34" y="94" width="80" height="40" rx="10" fill="url(#body)" stroke="#2a343e" stroke-width="1.8"/>
  <ellipse cx="34" cy="114" rx="14" ry="20" fill="#5a6878" stroke="#2a343e" stroke-width="1.8"/>
  <ellipse cx="34" cy="114" rx="8" ry="12" fill="#3a4652"/>
  <!-- front bumper -->
  <path d="M18 128h10v12H18z" fill="#7a6a5a" stroke="#4a3e30" stroke-width="1.2"/>
  <path d="M12 140h22" stroke="#5a4a3a" stroke-width="4" stroke-linecap="round"/>
  <!-- chimney -->
  <rect x="52" y="62" width="18" height="34" rx="2" fill="#4a5662" stroke="#2a343e" stroke-width="1.5"/>
  <ellipse cx="61" cy="62" rx="13" ry="5" fill="#5a6878" stroke="#2a343e" stroke-width="1.5"/>
  <ellipse cx="61" cy="60" rx="9" ry="3" fill="#6a7888"/>
  <!-- dome -->
  <path d="M82 94c0-10 6-16 14-16s14 6 14 16" fill="#d0a040" stroke="#9a7020" stroke-width="1.5"/>
  <!-- headlight -->
  <circle cx="24" cy="108" r="7" fill="#fff6c0" stroke="#d0b040" stroke-width="1.5"/>
  <circle cx="24" cy="108" r="4" fill="#fffbe0"/>
  <!-- wheels -->
  <circle cx="55" cy="142" r="16" fill="#5a4a40" stroke="#2a2220" stroke-width="2"/>
  <circle cx="55" cy="142" r="10" fill="#7a6a60" stroke="#3a2e28" stroke-width="1.5"/>
  <circle cx="55" cy="142" r="3" fill="#d0c0a0"/>
  <circle cx="95" cy="142" r="16" fill="#5a4a40" stroke="#2a2220" stroke-width="2"/>
  <circle cx="95" cy="142" r="10" fill="#7a6a60" stroke="#3a2e28" stroke-width="1.5"/>
  <circle cx="95" cy="142" r="3" fill="#d0c0a0"/>
  <circle cx="140" cy="146" r="12" fill="#5a4a40" stroke="#2a2220" stroke-width="2"/>
  <circle cx="140" cy="146" r="7" fill="#7a6a60" stroke="#3a2e28" stroke-width="1.2"/>
  <circle cx="140" cy="146" r="2.5" fill="#d0c0a0"/>
  <!-- connecting rod -->
  <path d="M55 152h40" stroke="#8a7a60" stroke-width="3" stroke-linecap="round"/>
  <!-- gold trim -->
  <path d="M34 124h80" stroke="url(#gold)" stroke-width="2"/>
</g>
</svg>""")

w('factory', r"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
<defs>
  <radialGradient id="bg" cx="50%" cy="35%" r="75%"><stop offset="0%" stop-color="#f2f8f6"/><stop offset="100%" stop-color="#d4e4e0"/></radialGradient>
  <linearGradient id="bld" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#8ad0c8"/><stop offset="100%" stop-color="#4a9a90"/></linearGradient>
  <linearGradient id="bld2" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#a0ddd4"/><stop offset="100%" stop-color="#5aaaa0"/></linearGradient>
  <filter id="s" x="-5%" y="-5%" width="110%" height="130%"><feDropShadow dx="0" dy="2" stdDeviation="2" flood-color="#000" flood-opacity=".18"/></filter>
</defs>
<rect width="200" height="200" rx="18" fill="url(#bg)"/>
<!-- smoke -->
<g fill="#d8e4e8" opacity=".8">
  <circle cx="145" cy="40" r="10"/><circle cx="158" cy="32" r="12"/><circle cx="172" cy="28" r="9"/><circle cx="182" cy="34" r="7"/>
</g>
<!-- building -->
<g filter="url(#s)">
  <!-- main block -->
  <rect x="30" y="90" width="110" height="80" rx="2" fill="url(#bld)" stroke="#3a7a72" stroke-width="1.8"/>
  <!-- sawtooth roof -->
  <path d="M30 90l20-24v24l20-24v24l20-24v24l20-24v24l20-24v24z" fill="url(#bld2)" stroke="#3a7a72" stroke-width="1.8" stroke-linejoin="round"/>
  <!-- chimney -->
  <rect x="138" y="50" width="20" height="70" rx="2" fill="url(#bld)" stroke="#3a7a72" stroke-width="1.8"/>
  <rect x="134" y="46" width="28" height="8" rx="2" fill="#6ab8b0" stroke="#3a7a72" stroke-width="1.2"/>
  <!-- windows -->
  <g fill="#d8f4f0" stroke="#3a7a72" stroke-width="1.2">
    <rect x="42" y="105" width="16" height="20" rx="8"/>
    <rect x="66" y="105" width="16" height="20" rx="8"/>
    <rect x="90" y="105" width="16" height="20" rx="8"/>
    <rect x="114" y="105" width="16" height="20" rx="8"/>
  </g>
  <g stroke="#8accc4" stroke-width="1">
    <path d="M50 105v20M42 115h16M74 105v20M66 115h16M98 105v20M90 115h16M122 105v20M114 115h16"/>
  </g>
  <!-- door -->
  <path d="M80 170v-32a14 14 0 0 1 28 0v32z" fill="#3a7a72" stroke="#2a5a54" stroke-width="1.5"/>
  <circle cx="102" cy="152" r="2" fill="#d0e8e4"/>
  <!-- gear decoration -->
  <g transform="translate(160 130)">
    <circle cx="0" cy="0" r="18" fill="none" stroke="#5aaaa0" stroke-width="4"/>
    <circle cx="0" cy="0" r="8" fill="none" stroke="#5aaaa0" stroke-width="3"/>
    <circle cx="0" cy="0" r="3" fill="#5aaaa0"/>
    <g stroke="#5aaaa0" stroke-width="4" stroke-linecap="round">
      <path d="M0-22v6M0 16v6M-22 0h6M16 0h6M-15-15l4 4M11 11l4 4M15-15l-4 4M-11 11l-4 4"/>
    </g>
  </g>
</g>
<!-- ground -->
<path d="M20 170h160" stroke="#9ab8b0" stroke-width="2"/>
</svg>""")

w('lake', r"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
<defs>
  <radialGradient id="bg" cx="50%" cy="35%" r="75%"><stop offset="0%" stop-color="#eef8ff"/><stop offset="100%" stop-color="#c8dff0"/></radialGradient>
  <linearGradient id="water" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#a8d8f0"/><stop offset="100%" stop-color="#5a9ec8"/></linearGradient>
  <linearGradient id="tear" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#d8f0ff"/><stop offset="100%" stop-color="#8ac4e8"/></linearGradient>
  <filter id="s" x="-5%" y="-5%" width="110%" height="130%"><feDropShadow dx="0" dy="2" stdDeviation="2" flood-color="#000" flood-opacity=".15"/></filter>
</defs>
<rect width="200" height="200" rx="18" fill="url(#bg)"/>
<!-- reeds -->
<g stroke="#6a9a60" stroke-width="2.5" stroke-linecap="round" fill="none">
  <path d="M20 150c0-30 6-50 10-70"/><path d="M30 155c2-25 0-45 4-65"/>
  <path d="M170 150c0-30-4-50-8-70"/><path d="M180 155c-2-25 2-45-2-65"/>
</g>
<g fill="#8ab878">
  <ellipse cx="30" cy="78" rx="4" ry="12" transform="rotate(-10 30 78)"/>
  <ellipse cx="24" cy="90" rx="3.5" ry="10" transform="rotate(10 24 90)"/>
  <ellipse cx="162" cy="78" rx="4" ry="12" transform="rotate(10 162 78)"/>
  <ellipse cx="176" cy="90" rx="3.5" ry="10" transform="rotate(-10 176 90)"/>
</g>
<!-- lake water -->
<g filter="url(#s)">
  <ellipse cx="100" cy="135" rx="75" ry="38" fill="url(#water)" stroke="#6aa8cc" stroke-width="1.5"/>
  <ellipse cx="100" cy="130" rx="60" ry="28" fill="#b8e4f8" opacity=".5"/>
  <!-- ripples -->
  <g fill="none" stroke="#d8f2ff" stroke-width="1.8" stroke-linecap="round">
    <path d="M50 130q10-5 20 0t20 0 20 0 20 0 20 0"/>
    <path d="M60 142q8-4 16 0t16 0 16 0 16 0 16 0"/>
    <path d="M70 152q6-3 12 0t12 0 12 0 12 0 12 0"/>
  </g>
</g>
<!-- big tear drop -->
<g filter="url(#s)">
  <path d="M100 30c-14 20-24 34-24 48a24 24 0 0 0 48 0c0-14-10-28-24-48z" fill="url(#tear)" stroke="#6aa8cc" stroke-width="2"/>
  <path d="M90 62c-4 6-4 14 0 20" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".8"/>
  <ellipse cx="112" cy="58" rx="4" ry="7" fill="#fff" opacity=".5"/>
</g>
<!-- water lily -->
<g transform="translate(145 125)">
  <ellipse cx="0" cy="8" rx="18" ry="5" fill="#5a9a58" opacity=".5"/>
  <g fill="#f4a8c8">
    <ellipse cx="0" cy="-4" rx="5" ry="10"/>
    <ellipse cx="-7" cy="0" rx="5" ry="10" transform="rotate(-40 -7 0)"/>
    <ellipse cx="7" cy="0" rx="5" ry="10" transform="rotate(40 7 0)"/>
    <ellipse cx="-5" cy="6" rx="5" ry="9" transform="rotate(-80 -5 6)"/>
    <ellipse cx="5" cy="6" rx="5" ry="9" transform="rotate(80 5 6)"/>
  </g>
  <circle cx="0" cy="2" r="4" fill="#ffe080"/>
</g>
</svg>""")

w('rose', r"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
<defs>
  <radialGradient id="bg" cx="50%" cy="35%" r="75%"><stop offset="0%" stop-color="#fff6f6"/><stop offset="100%" stop-color="#f0dcdc"/></radialGradient>
  <linearGradient id="petal" x1="0" y1="0" x2="0.3" y2="1"><stop offset="0%" stop-color="#ffb0c8"/><stop offset="100%" stop-color="#e05070"/></linearGradient>
  <linearGradient id="petal2" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#ff90a8"/><stop offset="100%" stop-color="#c83858"/></linearGradient>
  <linearGradient id="stem" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="#5a9a50"/><stop offset="100%" stop-color="#3a7030"/></linearGradient>
  <filter id="s" x="-5%" y="-5%" width="110%" height="130%"><feDropShadow dx="0" dy="2" stdDeviation="2" flood-color="#000" flood-opacity=".18"/></filter>
</defs>
<rect width="200" height="200" rx="18" fill="url(#bg)"/>
<!-- leaves background -->
<g fill="#6aaa5a" opacity=".25">
  <ellipse cx="35" cy="160" rx="30" ry="12" transform="rotate(-30 35 160)"/>
  <ellipse cx="165" cy="150" rx="28" ry="11" transform="rotate(25 165 150)"/>
</g>
<g filter="url(#s)">
  <!-- stem -->
  <path d="M100 95v85" stroke="url(#stem)" stroke-width="6" stroke-linecap="round"/>
  <!-- thorns -->
  <path d="M100 130l-8-4M100 150l8-4M100 165l-7-3" stroke="#4a8038" stroke-width="2" stroke-linecap="round"/>
  <!-- leaves -->
  <g>
    <path d="M100 140c-20-4-34-16-40-30 18 2 34 12 40 30z" fill="#6ab85a" stroke="#3a7a30" stroke-width="1.5"/>
    <path d="M100 140c-12-4-22-12-28-22" fill="none" stroke="#8ad078" stroke-width="1"/>
    <path d="M100 158c20-4 34-16 40-30-18 2-34 12-40 30z" fill="#5aaa4a" stroke="#3a7a30" stroke-width="1.5"/>
    <path d="M100 158c12-4 22-12 28-22" fill="none" stroke="#7ac068" stroke-width="1"/>
  </g>
  <!-- rose bloom -->
  <!-- outer petals -->
  <g fill="url(#petal)" stroke="#c04868" stroke-width="1.2">
    <ellipse cx="100" cy="52" rx="14" ry="22"/>
    <ellipse cx="78" cy="62" rx="14" ry="22" transform="rotate(-50 78 62)"/>
    <ellipse cx="122" cy="62" rx="14" ry="22" transform="rotate(50 122 62)"/>
    <ellipse cx="72" cy="84" rx="14" ry="20" transform="rotate(-90 72 84)"/>
    <ellipse cx="128" cy="84" rx="14" ry="20" transform="rotate(90 128 84)"/>
    <ellipse cx="84" cy="100" rx="13" ry="18" transform="rotate(-130 84 100)"/>
    <ellipse cx="116" cy="100" rx="13" ry="18" transform="rotate(130 116 100)"/>
  </g>
  <!-- middle petals -->
  <g fill="url(#petal2)" stroke="#b03858" stroke-width="1">
    <ellipse cx="100" cy="60" rx="11" ry="16"/>
    <ellipse cx="86" cy="70" rx="11" ry="16" transform="rotate(-45 86 70)"/>
    <ellipse cx="114" cy="70" rx="11" ry="16" transform="rotate(45 114 70)"/>
    <ellipse cx="86" cy="90" rx="10" ry="14" transform="rotate(-100 86 90)"/>
    <ellipse cx="114" cy="90" rx="10" ry="14" transform="rotate(100 114 90)"/>
  </g>
  <!-- inner swirl -->
  <path d="M100 68c-10 0-16 8-14 16 2 8 10 12 18 10 8-2 12-10 10-18-2-6-8-8-14-8z" fill="#e85878" stroke="#c04060" stroke-width="1"/>
  <path d="M100 74c-5 0-8 4-7 9 1 4 5 6 9 5 4-1 6-5 5-9-1-3-4-5-7-5z" fill="#d04868"/>
  <path d="M100 78c4 0 6 3 5 6-1 3-4 4-7 3" fill="none" stroke="#f0a0b8" stroke-width="1.5" stroke-linecap="round"/>
</g>
<!-- sparkles -->
<g fill="#f0b0c0" opacity=".7">
  <path d="M40 40l2 5 5 2-5 2-2 5-2-5-5-2 5-2z"/><path d="M165 45l1.5 4 4 1.5-4 1.5-1.5 4-1.5-4-4-1.5 4-1.5z"/>
</g>
</svg>""")

w('lantern', r"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
<defs>
  <radialGradient id="bg" cx="50%" cy="40%" r="75%"><stop offset="0%" stop-color="#2a3a4a"/><stop offset="100%" stop-color="#141e28"/></radialGradient>
  <radialGradient id="glow" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="#ffe8a0" stop-opacity=".9"/><stop offset="100%" stop-color="#ffcc40" stop-opacity="0"/></radialGradient>
  <linearGradient id="metal" x1="0" y1="0" x2="0.3" y2="1"><stop offset="0%" stop-color="#d8b060"/><stop offset="100%" stop-color="#8a6020"/></linearGradient>
  <linearGradient id="metal2" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#f0d080"/><stop offset="100%" stop-color="#a07028"/></linearGradient>
  <filter id="s" x="-5%" y="-5%" width="110%" height="130%"><feDropShadow dx="0" dy="3" stdDeviation="3" flood-color="#000" flood-opacity=".3"/></filter>
</defs>
<rect width="200" height="200" rx="18" fill="url(#bg)"/>
<!-- warm glow -->
<ellipse cx="100" cy="115" rx="70" ry="60" fill="url(#glow)"/>
<ellipse cx="100" cy="115" rx="45" ry="40" fill="#ffe8a0" opacity=".25"/>
<g filter="url(#s)">
  <!-- hanger -->
  <path d="M100 18v16" stroke="url(#metal)" stroke-width="4" stroke-linecap="round"/>
  <path d="M88 34h24" stroke="url(#metal)" stroke-width="4" stroke-linecap="round"/>
  <circle cx="100" cy="16" r="6" fill="none" stroke="url(#metal)" stroke-width="3"/>
  <!-- top cap -->
  <path d="M72 52l10-18h36l10 18z" fill="url(#metal2)" stroke="#7a5818" stroke-width="1.5" stroke-linejoin="round"/>
  <rect x="70" y="52" width="60" height="8" rx="2" fill="url(#metal)" stroke="#7a5818" stroke-width="1.2"/>
  <!-- glass body -->
  <path d="M72 60h56l-6 80c-2 10-12 18-22 18s-20-8-22-18z" fill="#fff8d8" fill-opacity=".25" stroke="url(#metal)" stroke-width="2"/>
  <!-- frame ribs -->
  <path d="M100 60v98" stroke="url(#metal)" stroke-width="2.5"/>
  <path d="M78 60l4 80M122 60l-4 80" stroke="url(#metal)" stroke-width="2"/>
  <path d="M72 90h56M74 120h52" stroke="url(#metal)" stroke-width="1.8"/>
  <!-- candle inside -->
  <g>
    <rect x="90" y="118" width="20" height="28" rx="3" fill="#f8f0e0" stroke="#e0d8c8" stroke-width="1"/>
    <path d="M90 126h20" stroke="#f0e8d8" stroke-width="1"/>
    <!-- flame -->
    <path d="M100 98c-8 10-10 18-6 24 2 4 8 6 12 2 6-6 4-18-6-26z" fill="#ffcc40"/>
    <path d="M100 104c-5 7-6 12-3 16 2 3 6 3 8 0 4-4 2-12-5-16z" fill="#fff0a0"/>
    <path d="M100 110c-2 4-3 7-1 9 1 2 3 2 4 0 2-2 1-6-3-9z" fill="#fffbe8"/>
    <!-- wick -->
    <path d="M100 120v-6" stroke="#5a4a30" stroke-width="1.5" stroke-linecap="round"/>
  </g>
  <!-- bottom -->
  <rect x="74" y="152" width="52" height="8" rx="2" fill="url(#metal)" stroke="#7a5818" stroke-width="1.2"/>
  <path d="M82 160h36l-6 10H88z" fill="url(#metal2)" stroke="#7a5818" stroke-width="1.2" stroke-linejoin="round"/>
  <ellipse cx="100" cy="172" rx="10" ry="4" fill="url(#metal)" stroke="#7a5818" stroke-width="1"/>
</g>
<!-- sparkles -->
<g fill="#ffe8a0">
  <circle cx="35" cy="70" r="2" opacity=".8"/><circle cx="165" cy="80" r="1.8" opacity=".7"/>
  <circle cx="45" cy="160" r="1.5" opacity=".6"/><circle cx="160" cy="150" r="2.2" opacity=".6"/>
  <path d="M30 120l1.5 4 4 1.5-4 1.5-1.5 4-1.5-4-4-1.5 4-1.5z" opacity=".5"/>
  <path d="M172 120l1.5 4 4 1.5-4 1.5-1.5 4-1.5-4-4-1.5 4-1.5z" opacity=".5"/>
</g>
</svg>""")
