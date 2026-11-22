import os

sketch_dir = r'D:\RepoTools\GitHub\uitm-course\IML310\documents\references\riz_sketches'
os.makedirs(sketch_dir, exist_ok=True)

# 1. sketch_p62_camera_optics.svg
svg_p62 = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 650" width="100%" height="100%">
  <defs>
    <style>
      .title { font-family: 'Segoe UI', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #1e293b; }
      .subtitle { font-family: 'Segoe UI', Arial, sans-serif; font-size: 15px; font-weight: 600; fill: #334155; }
      .label { font-family: 'Segoe UI', Arial, sans-serif; font-size: 14px; fill: #0f172a; }
      .small { font-family: 'Segoe UI', Arial, sans-serif; font-size: 12px; fill: #64748b; }
      .line { stroke: #0f172a; stroke-width: 2; fill: none; }
      .dashed { stroke: #e11d48; stroke-width: 2; stroke-dasharray: 6 4; fill: none; }
      .box { fill: #f8fafc; stroke: #334155; stroke-width: 2; }
      .lens { fill: #38bdf8; stroke: #0284c7; stroke-width: 2; opacity: 0.8; }
    </style>
  </defs>

  <rect width="100%" height="100%" fill="#ffffff" rx="8" stroke="#e2e8f0" stroke-width="2"/>
  <text x="30" y="40" class="title">Projek Khas III — How the Camera Works</text>
  <text x="30" y="65" class="subtitle">Logbook Appendix Page 62 (Facsimile Diagram)</text>

  <!-- Left: Tripod Setup -->
  <g transform="translate(60, 110)">
    <text x="10" y="0" class="subtitle">1. Physical Rig Setup</text>
    
    <!-- Tripod Legs -->
    <line x1="70" y1="300" x2="15" y2="440" class="line" stroke-width="3"/>
    <line x1="70" y1="300" x2="70" y2="450" class="line" stroke-width="3"/>
    <line x1="70" y1="300" x2="125" y2="440" class="line" stroke-width="3"/>
    <line x1="30" y1="380" x2="110" y2="380" class="line" stroke-width="1.5"/>
    
    <!-- Central Pole -->
    <line x1="70" y1="180" x2="70" y2="300" class="line" stroke-width="4" stroke="#475569"/>
    <!-- Height indicator / Lock -->
    <rect x="63" y="225" width="14" height="16" fill="#0284c7" rx="2"/>
    <text x="85" y="238" class="small">4.5 ft (Height)</text>

    <!-- Phone / Base Bracket -->
    <rect x="50" y="100" width="40" height="80" class="box" rx="4"/>
    <circle cx="70" cy="165" r="4" fill="#94a3b8"/>
    <text x="98" y="145" class="label">Phone / Controller</text>

    <!-- 360 Camera Unit on top -->
    <rect x="58" y="48" width="24" height="52" fill="#1e293b" rx="6"/>
    <circle cx="70" cy="65" r="7" fill="#38bdf8"/>
    <text x="98" y="75" class="label" font-weight="bold">360° Dual-Lens Camera</text>
  </g>

  <!-- Right Top: Lens Cross Section -->
  <g transform="translate(380, 110)">
    <text x="0" y="0" class="subtitle">2. Back-to-Back Opposed Fisheye Lenses</text>
    
    <!-- Camera Body Top View -->
    <rect x="120" y="25" width="40" height="70" class="box" rx="8" fill="#f1f5f9"/>
    
    <!-- Lens A (Left) -->
    <path d="M 120,40 Q 95,60 120,80 Z" class="lens"/>
    <text x="45" y="65" class="label" font-weight="bold">Lens A</text>
    <line x1="90" y1="60" x2="105" y2="60" class="line"/>

    <!-- Lens B (Right) -->
    <path d="M 160,40 Q 185,60 160,80 Z" class="lens"/>
    <text x="200" y="65" class="label" font-weight="bold">Lens B</text>
    <line x1="190" y1="60" x2="175" y2="60" class="line"/>
  </g>

  <!-- Right Middle: Optical Field of View & Stitching -->
  <g transform="translate(380, 240)">
    <text x="0" y="10" class="subtitle">3. Dual Hemispherical FOV &amp; Blind Spot Stitching</text>
    
    <!-- Lens A Field of View (Top) -->
    <path d="M 40,85 Q 180,-10 320,85 Z" fill="#bae6fd" opacity="0.6" stroke="#0284c7" stroke-width="1.5"/>
    <text x="165" y="45" class="label" font-weight="bold" fill="#0369a1">sight (Lens A)</text>

    <!-- Lens B Field of View (Bottom) -->
    <path d="M 40,85 Q 180,180 320,85 Z" fill="#bae6fd" opacity="0.6" stroke="#0284c7" stroke-width="1.5"/>
    <text x="165" y="135" class="label" font-weight="bold" fill="#0369a1">sight (Lens B)</text>

    <!-- Overlap / Stitching Lines at boundaries -->
    <line x1="40" y1="20" x2="40" y2="150" class="dashed"/>
    <line x1="320" y1="20" x2="320" y2="150" class="dashed"/>
    <text x="330" y="90" class="label" fill="#e11d48" font-weight="bold">stitching seam</text>

    <!-- Camera Center -->
    <rect x="165" y="75" width="30" height="20" fill="#0f172a" rx="4"/>
    <ellipse cx="165" cy="85" rx="4" ry="7" fill="#38bdf8"/>
    <ellipse cx="195" cy="85" rx="4" ry="7" fill="#38bdf8"/>
  </g>

  <!-- Bottom: 3D Spherical Equirectangular Stitching Result -->
  <g transform="translate(380, 450)">
    <text x="0" y="10" class="subtitle">4. Stitched 360° Spherical Output</text>
    
    <!-- Sphere with Lat/Long lines -->
    <circle cx="180" cy="70" r="55" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>
    <ellipse cx="180" cy="70" rx="55" ry="20" fill="none" stroke="#0284c7" stroke-width="1.5" stroke-dasharray="4 3"/>
    <ellipse cx="180" cy="70" rx="25" ry="55" fill="none" stroke="#0284c7" stroke-width="1.5" stroke-dasharray="4 3"/>
    
    <!-- Cardinal Expansion Arrows -->
    <line x1="180" y1="10" x2="180" y2="2" class="line" stroke-width="2" stroke="#0284c7"/>
    <line x1="180" y1="130" x2="180" y2="138" class="line" stroke-width="2" stroke="#0284c7"/>
    <line x1="120" y1="70" x2="112" y2="70" class="line" stroke-width="2" stroke="#0284c7"/>
    <line x1="240" y1="70" x2="248" y2="70" class="line" stroke-width="2" stroke="#0284c7"/>
    
    <text x="260" y="75" class="small">Seamless 360° × 180° Sphere</text>
  </g>
</svg>"""

with open(os.path.join(sketch_dir, 'sketch_p62_camera_optics.svg'), 'w', encoding='utf-8') as f:
    f.write(svg_p62)

# 2. sketch_p63_virtual_tour_workflow.svg
svg_p63 = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 680" width="100%" height="100%">
  <defs>
    <style>
      .title { font-family: 'Segoe UI', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #1e293b; }
      .subtitle { font-family: 'Segoe UI', Arial, sans-serif; font-size: 15px; font-weight: 600; fill: #334155; }
      .label { font-family: 'Segoe UI', Arial, sans-serif; font-size: 14px; fill: #0f172a; }
      .box { fill: #f8fafc; stroke: #3b82f6; stroke-width: 2; rx: 8px; }
      .decision { fill: #fef3c7; stroke: #f59e0b; stroke-width: 2; }
      .action-pass { fill: #dcfce7; stroke: #16a34a; stroke-width: 2; rx: 6px; }
      .action-fail { fill: #fee2e2; stroke: #dc2626; stroke-width: 2; rx: 6px; }
      .num { font-weight: bold; fill: #1d4ed8; font-size: 15px; }
      .arrow { stroke: #64748b; stroke-width: 2; fill: none; marker-end: url(#arrowhead); }
    </style>
    <marker id="arrowhead" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto">
      <polygon points="0 0, 8 3, 0 6" fill="#64748b" />
    </marker>
  </defs>

  <rect width="100%" height="100%" fill="#ffffff" rx="8" stroke="#e2e8f0" stroke-width="2"/>
  <text x="30" y="40" class="title">Projek Khas II — Protocol / Workflow</text>
  <text x="30" y="65" class="subtitle">Logbook Appendix Page 63 (Facsimile Diagram)</text>

  <!-- Workflow Steps Column -->
  <g transform="translate(60, 95)">
    <!-- Step 1 -->
    <rect x="0" y="0" width="300" height="42" class="box"/>
    <text x="15" y="26" class="num">①</text>
    <text x="40" y="26" class="label" font-weight="600">Identify shoot points</text>

    <line x1="150" y1="42" x2="150" y2="58" class="arrow"/>

    <!-- Step 2 -->
    <rect x="0" y="60" width="300" height="42" class="box"/>
    <text x="15" y="86" class="num">②</text>
    <text x="40" y="86" class="label" font-weight="600">Mark shoot points</text>

    <line x1="150" y1="102" x2="150" y2="118" class="arrow"/>

    <!-- Step 3 -->
    <rect x="0" y="120" width="300" height="42" class="box"/>
    <text x="15" y="146" class="num">③</text>
    <text x="40" y="146" class="label" font-weight="600">Shoot the pictures</text>

    <line x1="150" y1="162" x2="150" y2="178" class="arrow"/>

    <!-- Step 4 -->
    <rect x="0" y="180" width="300" height="42" class="box"/>
    <text x="15" y="206" class="num">④</text>
    <text x="40" y="206" class="label" font-weight="600">Rename files</text>

    <line x1="150" y1="222" x2="150" y2="238" class="arrow"/>

    <!-- Step 5 -->
    <rect x="0" y="240" width="300" height="42" class="box"/>
    <text x="15" y="266" class="num">⑤</text>
    <text x="40" y="266" class="label" font-weight="600">Classify and Catalogue</text>

    <line x1="150" y1="282" x2="150" y2="298" class="arrow"/>

    <!-- Step 6 -->
    <rect x="0" y="300" width="300" height="42" class="box"/>
    <text x="15" y="326" class="num">⑥</text>
    <text x="40" y="326" class="label" font-weight="600">Program</text>

    <line x1="150" y1="342" x2="150" y2="358" class="arrow"/>

    <!-- Step 7 -->
    <rect x="0" y="360" width="300" height="42" class="box"/>
    <text x="15" y="386" class="num">⑦</text>
    <text x="40" y="386" class="label" font-weight="600">Publish</text>

    <line x1="150" y1="402" x2="150" y2="418" class="arrow"/>

    <!-- Step 8: Audit -->
    <rect x="0" y="420" width="300" height="42" class="box" stroke="#d97706"/>
    <text x="15" y="446" class="num" fill="#b45309">⑧</text>
    <text x="40" y="446" class="label" font-weight="bold" fill="#b45309">Audit</text>
  </g>

  <!-- Right: Audit Branches -->
  <g transform="translate(420, 480)">
    <!-- Pass branch -->
    <path d="M -60,35 L 40,0" class="arrow" stroke="#16a34a"/>
    <rect x="50" y="-20" width="240" height="42" class="action-pass"/>
    <text x="65" y="6" class="label" font-weight="bold" fill="#15803d">If pass → PUSH</text>

    <!-- Fail branch -->
    <path d="M -60,40 L 40,70" class="arrow" stroke="#dc2626"/>
    <rect x="50" y="50" width="240" height="42" class="action-fail"/>
    <text x="65" y="76" class="label" font-weight="bold" fill="#b91c1c">If not → Fix it and audit again</text>
    
    <!-- Loopback arrow from fail to Audit -->
    <path d="M 290,70 Q 320,70 320,40 Q 320,10 180,10" fill="none" stroke="#dc2626" stroke-width="1.5" stroke-dasharray="4 3"/>
  </g>

  <!-- Repository Badge at Bottom -->
  <g transform="translate(60, 600)">
    <rect x="0" y="0" width="680" height="45" fill="#f1f5f9" rx="8" stroke="#cbd5e1" stroke-width="1"/>
    <text x="20" y="28" class="label" font-weight="bold" fill="#334155">Repository:</text>
    <text x="120" y="28" class="label" fill="#2563eb" text-decoration="underline">github.com/aplikasi-perpustakaan</text>
  </g>
</svg>"""

with open(os.path.join(sketch_dir, 'sketch_p63_virtual_tour_workflow.svg'), 'w', encoding='utf-8') as f:
    f.write(svg_p63)

# 3. sketch_p64_virtual_tour_equipment.svg
svg_p64 = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 680" width="100%" height="100%">
  <defs>
    <style>
      .title { font-family: 'Segoe UI', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #1e293b; }
      .subtitle { font-family: 'Segoe UI', Arial, sans-serif; font-size: 15px; font-weight: 600; fill: #334155; }
      .label { font-family: 'Segoe UI', Arial, sans-serif; font-size: 14px; fill: #0f172a; }
      .desc { font-family: 'Segoe UI', Arial, sans-serif; font-size: 13px; fill: #475569; }
      .line { stroke: #0f172a; stroke-width: 2; fill: none; }
      .tape-blue { stroke: #2563eb; stroke-width: 6; stroke-linecap: round; }
    </style>
  </defs>

  <rect width="100%" height="100%" fill="#ffffff" rx="8" stroke="#e2e8f0" stroke-width="2"/>
  <text x="30" y="40" class="title">Projek Khas I — PPAPP 360° Virtual Tour (Equipment)</text>
  <text x="30" y="65" class="subtitle">Logbook Appendix Page 64 (Facsimile Diagram)</text>

  <!-- Left: Rig Setup -->
  <g transform="translate(60, 100)">
    <rect x="0" y="0" width="320" height="540" fill="#f8fafc" rx="8" stroke="#e2e8f0"/>
    <text x="20" y="30" class="subtitle">Equipment Assembly</text>

    <!-- 360 Camera Unit -->
    <rect x="135" y="60" width="30" height="40" fill="#1e293b" rx="6"/>
    <circle cx="150" cy="75" r="7" fill="#38bdf8"/>
    <text x="180" y="80" class="label" font-weight="bold">360° Camera</text>
    <line x1="175" y1="75" x2="165" y2="75" class="line"/>

    <!-- Smartphone Controller -->
    <rect x="125" y="110" width="50" height="90" fill="#ffffff" stroke="#334155" stroke-width="2" rx="6"/>
    <rect x="130" y="118" width="40" height="70" fill="#e2e8f0"/>
    <circle cx="150" cy="193" r="3" fill="#64748b"/>
    <text x="185" y="155" class="label">phone</text>
    <line x1="180" y1="150" x2="175" y2="150" class="line"/>

    <!-- Bubble Level Tool -->
    <rect x="110" y="215" width="80" height="28" fill="#fef08a" stroke="#ca8a04" stroke-width="2" rx="4"/>
    <circle cx="140" cy="229" r="6" fill="#84cc16"/>
    <line x1="150" y1="215" x2="150" y2="243" stroke="#ca8a04" stroke-width="1.5"/>
    <text x="200" y="234" class="label">Level.</text>
    <line x1="195" y1="230" x2="190" y2="230" class="line"/>

    <!-- Tripod Legs and Stand -->
    <line x1="150" y1="243" x2="150" y2="360" class="line" stroke-width="4" stroke="#475569"/>
    <!-- Lock L -->
    <rect x="144" y="310" width="12" height="15" fill="#0284c7" rx="2"/>
    <text x="165" y="322" class="desc">Lock (L)</text>
    
    <line x1="150" y1="360" x2="80" y2="490" class="line" stroke-width="3"/>
    <line x1="150" y1="360" x2="150" y2="500" class="line" stroke-width="3"/>
    <line x1="150" y1="360" x2="220" y2="490" class="line" stroke-width="3"/>
    <line x1="105" y1="440" x2="195" y2="440" class="line" stroke-width="1.5"/>
    <text x="230" y="420" class="label">Tripod</text>

    <!-- Blue Tape Roll -->
    <circle cx="70" cy="275" r="22" fill="#dbeafe" stroke="#2563eb" stroke-width="3"/>
    <circle cx="70" cy="275" r="10" fill="#ffffff" stroke="#2563eb" stroke-width="2"/>
    <text x="100" y="275" class="label" fill="#1d4ed8" font-weight="bold">Blue Automotive</text>
    <text x="100" y="293" class="label" fill="#1d4ed8" font-weight="bold">Tape</text>
  </g>

  <!-- Right: Tape Ground Markings -->
  <g transform="translate(420, 100)">
    <rect x="0" y="0" width="320" height="540" fill="#f8fafc" rx="8" stroke="#e2e8f0"/>
    <text x="20" y="30" class="subtitle">Floor Tape Marking System</text>

    <!-- Mark 1: Shoot Point (Blue X) -->
    <g transform="translate(30, 70)">
      <line x1="20" y1="20" x2="70" y2="70" class="tape-blue"/>
      <line x1="70" y1="20" x2="20" y2="70" class="tape-blue"/>
      <text x="100" y="40" class="label" font-weight="bold" fill="#1e3a8a">Blue ╳</text>
      <text x="100" y="60" class="desc">→ Shoot point</text>
      <text x="100" y="78" class="desc">(Designated camera vantage)</text>
    </g>

    <!-- Separator -->
    <line x1="20" y1="190" x2="300" y2="190" stroke="#cbd5e1" stroke-width="1"/>

    <!-- Mark 2: Finished Shoot Point (Blue /) -->
    <g transform="translate(30, 220)">
      <line x1="20" y1="70" x2="70" y2="20" class="tape-blue"/>
      <text x="100" y="40" class="label" font-weight="bold" fill="#1e3a8a">Blue ╱</text>
      <text x="100" y="60" class="desc">→ Finished shoot point</text>
      <text x="100" y="78" class="desc">(Captured and cleared)</text>
    </g>

    <!-- Separator -->
    <line x1="20" y1="340" x2="300" y2="340" stroke="#cbd5e1" stroke-width="1"/>

    <!-- Mark 3: Problematic Shoot Point (Blue *) -->
    <g transform="translate(30, 370)">
      <line x1="20" y1="20" x2="70" y2="70" class="tape-blue"/>
      <line x1="70" y1="20" x2="20" y2="70" class="tape-blue"/>
      <line x1="10" y1="45" x2="80" y2="45" class="tape-blue"/>
      <text x="100" y="40" class="label" font-weight="bold" fill="#1e3a8a">Blue ✱ (Asterisk)</text>
      <text x="100" y="60" class="desc">→ Problematic shoot point</text>
      <text x="100" y="78" class="desc">(Lighting issue, obstruction, or</text>
      <text x="100" y="96" class="desc">customer unwilling to move)</text>
    </g>
  </g>
</svg>"""

with open(os.path.join(sketch_dir, 'sketch_p64_virtual_tour_equipment.svg'), 'w', encoding='utf-8') as f:
    f.write(svg_p64)

# 4. sketch_p68_rj45_and_hierarchy.svg
svg_p68 = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 680" width="100%" height="100%">
  <defs>
    <style>
      .title { font-family: 'Segoe UI', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #1e293b; }
      .subtitle { font-family: 'Segoe UI', Arial, sans-serif; font-size: 15px; font-weight: 600; fill: #334155; }
      .label { font-family: 'Segoe UI', Arial, sans-serif; font-size: 14px; fill: #0f172a; }
      .wire-text { font-family: 'Segoe UI', Arial, sans-serif; font-size: 13px; font-weight: 600; }
      .box { fill: #f8fafc; stroke: #334155; stroke-width: 2; rx: 6px; }
      .arrow { stroke: #64748b; stroke-width: 2; fill: none; marker-end: url(#arrow68); }
    </style>
    <marker id="arrow68" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto">
      <polygon points="0 0, 8 3, 0 6" fill="#64748b" />
    </marker>
  </defs>

  <rect width="100%" height="100%" fill="#ffffff" rx="8" stroke="#e2e8f0" stroke-width="2"/>
  <text x="30" y="40" class="title">Logbook Appendix Page 68 — RJ45 Cable &amp; Library Hierarchy</text>

  <!-- Left: RJ45 Cable -->
  <g transform="translate(40, 75)">
    <rect x="0" y="0" width="340" height="560" fill="#f8fafc" rx="8" stroke="#e2e8f0"/>
    <text x="20" y="30" class="subtitle">(F) RJ45 Cable Pinout (T568B)</text>

    <!-- 8 Wires -->
    <!-- 1: White-Orange -->
    <rect x="30" y="55" width="110" height="18" fill="#ffedd5" stroke="#ea580c" stroke-dasharray="6 4" stroke-width="2" rx="3"/>
    <text x="155" y="70" class="wire-text" fill="#c2410c">1. orange lines (W-O)</text>

    <!-- 2: Orange -->
    <rect x="30" y="85" width="110" height="18" fill="#ea580c" rx="3"/>
    <text x="155" y="100" class="wire-text" fill="#c2410c">2. orange full</text>

    <!-- 3: White-Green -->
    <rect x="30" y="115" width="110" height="18" fill="#dcfce7" stroke="#16a34a" stroke-dasharray="6 4" stroke-width="2" rx="3"/>
    <text x="155" y="130" class="wire-text" fill="#15803d">3. green lines (W-G)</text>

    <!-- 4: Blue -->
    <rect x="30" y="145" width="110" height="18" fill="#2563eb" rx="3"/>
    <text x="155" y="160" class="wire-text" fill="#1d4ed8">4. blue</text>

    <!-- 5: White-Blue -->
    <rect x="30" y="175" width="110" height="18" fill="#dbeafe" stroke="#2563eb" stroke-dasharray="6 4" stroke-width="2" rx="3"/>
    <text x="155" y="190" class="wire-text" fill="#1d4ed8">5. blue lines (W-B)</text>

    <!-- 6: Green -->
    <rect x="30" y="205" width="110" height="18" fill="#16a34a" rx="3"/>
    <text x="155" y="220" class="wire-text" fill="#15803d">6. green</text>

    <!-- 7: White-Brown -->
    <rect x="30" y="235" width="110" height="18" fill="#fef3c7" stroke="#78350f" stroke-dasharray="6 4" stroke-width="2" rx="3"/>
    <text x="155" y="250" class="wire-text" fill="#78350f">7. brown lines (W-Br)</text>

    <!-- 8: Brown -->
    <rect x="30" y="265" width="110" height="18" fill="#78350f" rx="3"/>
    <text x="155" y="280" class="wire-text" fill="#78350f">8. brown</text>

    <!-- Modular Jack Plug & Crimper Diagram -->
    <g transform="translate(60, 315)">
      <text x="0" y="0" class="subtitle" font-size="13px">Connector Insertion &amp; Crimper</text>
      <!-- Cable -->
      <rect x="10" y="25" width="60" height="20" fill="#94a3b8" rx="2"/>
      <line x1="70" y1="35" x2="95" y2="35" stroke="#0f172a" stroke-width="2"/>
      <!-- RJ45 Plug -->
      <path d="M 95,15 L 145,15 L 145,55 L 95,55 L 95,45 L 85,45 L 85,25 L 95,25 Z" fill="#e2e8f0" stroke="#334155" stroke-width="2"/>
      <!-- Locking Tab -->
      <path d="M 120,55 L 135,75 L 145,75" fill="none" stroke="#334155" stroke-width="2"/>
      <!-- Insertion Arrow -->
      <line x1="40" y1="80" x2="130" y2="80" class="arrow" stroke="#dc2626"/>
      <text x="35" y="105" class="label" font-size="12px" fill="#dc2626">Push cable fully into jack pins</text>
      <text x="35" y="125" class="label" font-size="12px" fill="#334155">Clamp with RJ45 crimper tool</text>
    </g>
  </g>

  <!-- Right: Library Hierarchy -->
  <g transform="translate(420, 75)">
    <rect x="0" y="0" width="340" height="560" fill="#f8fafc" rx="8" stroke="#e2e8f0"/>
    <text x="20" y="30" class="subtitle">(G) LIBRARY HIERARCHY</text>

    <!-- Node 1: PUSAT (HQ) -->
    <g transform="translate(30, 50)">
      <rect x="0" y="0" width="130" height="50" class="box" fill="#eff6ff" stroke="#2563eb"/>
      <text x="18" y="30" class="label" font-weight="bold" fill="#1e40af">PUSAT</text>
      <!-- Icon HQ Building -->
      <g transform="translate(160, 5)">
        <rect x="0" y="0" width="40" height="40" fill="#cbd5e1" stroke="#334155" stroke-width="1.5"/>
        <line x1="0" y1="10" x2="40" y2="10" stroke="#334155"/>
        <line x1="0" y1="20" x2="40" y2="20" stroke="#334155"/>
        <line x1="0" y1="30" x2="40" y2="30" stroke="#334155"/>
        <text x="48" y="25" class="wire-text">HQ (Seberang Jaya)</text>
      </g>
    </g>

    <line x1="95" y1="150" x2="95" y2="175" class="arrow"/>

    <!-- Node 2: CAWANGAN -->
    <g transform="translate(30, 150)">
      <rect x="0" y="0" width="130" height="50" class="box" fill="#eff6ff" stroke="#2563eb"/>
      <text x="10" y="30" class="label" font-weight="bold" fill="#1e40af">CAWANGAN</text>
      <!-- Icon Branch -->
      <g transform="translate(160, 5)">
        <path d="M 0,15 L 20,0 L 40,15 L 40,40 L 0,40 Z" fill="#e2e8f0" stroke="#334155" stroke-width="1.5"/>
        <text x="48" y="25" class="wire-text">Branch (e.g. Bertam)</text>
      </g>
    </g>

    <line x1="95" y1="250" x2="95" y2="275" class="arrow"/>

    <!-- Node 3: PEKAN -->
    <g transform="translate(30, 250)">
      <rect x="0" y="0" width="130" height="50" class="box" fill="#eff6ff" stroke="#2563eb"/>
      <text x="18" y="30" class="label" font-weight="bold" fill="#1e40af">PEKAN</text>
      <!-- Icon Town -->
      <g transform="translate(160, 5)">
        <rect x="0" y="10" width="40" height="30" fill="#e2e8f0" stroke="#334155" stroke-width="1.5"/>
        <polygon points="-5,10 20,-2 45,10" fill="#cbd5e1" stroke="#334155" stroke-width="1.5"/>
        <text x="48" y="25" class="wire-text">Town (e.g. Bagan Ajam)</text>
      </g>
    </g>

    <line x1="95" y1="350" x2="95" y2="375" class="arrow"/>

    <!-- Node 4: PUSAT BELI-BELAH -->
    <g transform="translate(30, 350)">
      <rect x="0" y="0" width="130" height="50" class="box" fill="#eff6ff" stroke="#2563eb"/>
      <text x="5" y="22" class="label" font-weight="bold" font-size="12px" fill="#1e40af">PUSAT</text>
      <text x="5" y="38" class="label" font-weight="bold" font-size="12px" fill="#1e40af">BELI-BELAH</text>
      <!-- Icon Mall -->
      <g transform="translate(160, 5)">
        <rect x="0" y="5" width="45" height="35" fill="#f1f5f9" stroke="#334155" stroke-width="1.5"/>
        <path d="M 0,5 L 22,-5 L 45,5 Z" fill="#e2e8f0" stroke="#334155"/>
        <rect x="15" y="20" width="15" height="20" fill="#3b82f6" opacity="0.4"/>
        <text x="52" y="25" class="wire-text">Mall (e.g. AEON Alma, Komtar)</text>
      </g>
    </g>

    <line x1="95" y1="450" x2="95" y2="475" class="arrow"/>

    <!-- Node 5: DESA -->
    <g transform="translate(30, 450)">
      <rect x="0" y="0" width="130" height="50" class="box" fill="#eff6ff" stroke="#2563eb"/>
      <text x="24" y="30" class="label" font-weight="bold" fill="#1e40af">DESA</text>
      <!-- Icon Village Hut -->
      <g transform="translate(160, 5)">
        <polygon points="5,15 20,2 35,15" fill="#fed7aa" stroke="#78350f" stroke-width="1.5"/>
        <rect x="10" y="15" width="20" height="15" fill="#ffedd5" stroke="#78350f" stroke-width="1.5"/>
        <line x1="8" y1="30" x2="8" y2="38" stroke="#78350f" stroke-width="2"/>
        <line x1="32" y1="30" x2="32" y2="38" stroke="#78350f" stroke-width="2"/>
        <text x="48" y="25" class="wire-text">Village / Rural (e.g. Penanti)</text>
      </g>
    </g>
  </g>
</svg>"""

with open(os.path.join(sketch_dir, 'sketch_p68_rj45_and_hierarchy.svg'), 'w', encoding='utf-8') as f:
    f.write(svg_p68)

# 5. sketch_p69_reference_jacketing_mother.svg
svg_p69 = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 680" width="100%" height="100%">
  <defs>
    <style>
      .title { font-family: 'Segoe UI', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #1e293b; }
      .subtitle { font-family: 'Segoe UI', Arial, sans-serif; font-size: 15px; font-weight: 600; fill: #334155; }
      .label { font-family: 'Segoe UI', Arial, sans-serif; font-size: 14px; fill: #0f172a; }
      .desc { font-family: 'Segoe UI', Arial, sans-serif; font-size: 13px; fill: #475569; }
      .box { fill: #f8fafc; stroke: #334155; stroke-width: 2; rx: 6px; }
      .table-header { fill: #f1f5f9; font-weight: bold; font-size: 13px; fill: #1e293b; }
    </style>
  </defs>

  <rect width="100%" height="100%" fill="#ffffff" rx="8" stroke="#e2e8f0" stroke-width="2"/>
  <text x="30" y="40" class="title">Logbook Appendix Page 69 — Technical Processing Specifications</text>

  <!-- Left: Jacketing & Reference Books -->
  <g transform="translate(40, 75)">
    <rect x="0" y="0" width="340" height="560" fill="#f8fafc" rx="8" stroke="#e2e8f0"/>
    
    <!-- Section C: Book Jacketing -->
    <g transform="translate(20, 25)">
      <text x="0" y="0" class="subtitle">(C) Book Jacketing</text>
      <rect x="0" y="15" width="300" height="40" fill="#eff6ff" stroke="#3b82f6" rx="4"/>
      <text x="12" y="40" class="label" font-weight="600" fill="#1d4ed8">→ For books priced RM100 and above.</text>
    </g>

    <!-- Separator -->
    <line x1="20" y1="100" x2="320" y2="100" stroke="#cbd5e1" stroke-width="1"/>

    <!-- Section D: Reference Books -->
    <g transform="translate(20, 125)">
      <text x="0" y="0" class="subtitle">(D)* Reference Books</text>
      
      <!-- Spine Label Diagram -->
      <g transform="translate(30, 20)">
        <rect x="0" y="0" width="80" height="100" fill="#ffffff" stroke="#0f172a" stroke-width="2" rx="4"/>
        <line x1="0" y1="33" x2="80" y2="33" stroke="#cbd5e1"/>
        <line x1="0" y1="66" x2="80" y2="66" stroke="#cbd5e1"/>
        <text x="35" y="24" class="label" font-weight="bold">R</text>
        <text x="14" y="54" class="label" font-weight="bold">633.73</text>
        <text x="25" y="88" class="label" font-weight="bold">FAI</text>
        
        <!-- Annotations -->
        <line x1="85" y1="22" x2="115" y2="22" stroke="#64748b" stroke-width="1.5"/>
        <text x="120" y="26" class="desc">→ Reference indicator</text>

        <line x1="85" y1="52" x2="115" y2="52" stroke="#64748b" stroke-width="1.5"/>
        <text x="120" y="56" class="desc">→ DDC Call Number</text>

        <line x1="85" y1="85" x2="115" y2="85" stroke="#64748b" stroke-width="1.5"/>
        <text x="120" y="89" class="desc">→ Author Cutter / Code</text>
      </g>

      <!-- Chop mark requirement -->
      <g transform="translate(10, 150)">
        <text x="0" y="0" class="label" font-weight="600">Two chop marks made on:</text>
        <text x="15" y="22" class="desc">• Title page</text>
        <text x="15" y="42" class="desc">• Final page</text>

        <!-- Rubber Stamp Facsimile -->
        <g transform="translate(10, 65)">
          <rect x="0" y="0" width="240" height="55" fill="#fdf2f8" stroke="#be185d" stroke-width="2.5" rx="4"/>
          <rect x="4" y="4" width="232" height="47" fill="none" stroke="#be185d" stroke-width="1"/>
          <text x="32" y="26" class="label" font-weight="bold" fill="#be185d" font-size="13px">UNTUK RUJUKAN SAHAJA</text>
          <text x="44" y="44" class="label" font-weight="bold" fill="#be185d" font-size="13px">FOR REFERENCE ONLY</text>
        </g>
      </g>
    </g>
  </g>

  <!-- Right: IBU / MOTHER Chief Copy -->
  <g transform="translate(420, 75)">
    <rect x="0" y="0" width="340" height="560" fill="#f8fafc" rx="8" stroke="#e2e8f0"/>
    <text x="20" y="30" class="subtitle">(E) IBU / MOTHER (Master Copy)</text>
    <text x="20" y="55" class="desc">Each book has the chief copy.</text>
    <text x="20" y="75" class="desc">Usually placed at PUSAT @ Seberang Jaya.</text>
    <text x="20" y="95" class="desc">Below is the routing tracking stamp used to</text>
    <text x="20" y="115" class="desc">signify processing status:</text>

    <!-- Table Form Facsimile -->
    <g transform="translate(20, 140)">
      <rect x="0" y="0" width="300" height="150" fill="#ffffff" stroke="#334155" stroke-width="2"/>
      
      <!-- Columns: PROSES (150px) | NAMA (80px) | TARIKH (70px) -->
      <line x1="150" y1="0" x2="150" y2="150" stroke="#334155" stroke-width="1.5"/>
      <line x1="230" y1="0" x2="230" y2="150" stroke="#334155" stroke-width="1.5"/>
      
      <!-- Header -->
      <rect x="0" y="0" width="300" height="35" fill="#f1f5f9"/>
      <line x1="0" y1="35" x2="300" y2="35" stroke="#334155" stroke-width="2"/>
      <text x="45" y="23" class="table-header">PROSES</text>
      <text x="170" y="23" class="table-header">NAMA</text>
      <text x="242" y="23" class="table-header">TARIKH</text>

      <!-- Row 1: Penerimaan -->
      <line x1="0" y1="73" x2="300" y2="73" stroke="#cbd5e1" stroke-width="1"/>
      <text x="15" y="58" class="label" font-size="13px">Penerimaan</text>

      <!-- Row 2: Katalog / Add Item -->
      <line x1="0" y1="112" x2="300" y2="112" stroke="#cbd5e1" stroke-width="1"/>
      <text x="15" y="97" class="label" font-size="13px">Katalog / Add Item</text>

      <!-- Row 3: Pemeriksaan / Proses -->
      <text x="15" y="136" class="label" font-size="13px">Pemeriksaan / Proses</text>
    </g>

    <!-- Stamp Facsimile in right section -->
    <g transform="translate(45, 340)">
      <rect x="0" y="0" width="250" height="60" fill="#fdf2f8" stroke="#be185d" stroke-width="2.5" rx="4"/>
      <rect x="4" y="4" width="242" height="52" fill="none" stroke="#be185d" stroke-width="1"/>
      <text x="35" y="28" class="label" font-weight="bold" fill="#be185d" font-size="13px">UNTUK RUJUKAN SAHAJA</text>
      <text x="47" y="48" class="label" font-weight="bold" fill="#be185d" font-size="13px">FOR REFERENCE ONLY</text>
    </g>
  </g>
</svg>"""

with open(os.path.join(sketch_dir, 'sketch_p69_reference_jacketing_mother.svg'), 'w', encoding='utf-8') as f:
    f.write(svg_p69)

# 6. sketch_p70_sticker_and_rfid_placement.svg
svg_p70 = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 680" width="100%" height="100%">
  <defs>
    <style>
      .title { font-family: 'Segoe UI', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #1e293b; }
      .subtitle { font-family: 'Segoe UI', Arial, sans-serif; font-size: 15px; font-weight: 600; fill: #334155; }
      .label { font-family: 'Segoe UI', Arial, sans-serif; font-size: 14px; fill: #0f172a; }
      .desc { font-family: 'Segoe UI', Arial, sans-serif; font-size: 13px; fill: #475569; }
      .line { stroke: #0f172a; stroke-width: 2; fill: none; }
      .dim { stroke: #e11d48; stroke-width: 1.5; stroke-dasharray: 4 3; }
      .sticker { fill: #fef08a; stroke: #ca8a04; stroke-width: 1.5; rx: 3px; }
      .rfid { fill: #bbf7d0; stroke: #16a34a; stroke-width: 2; rx: 4px; }
    </style>
  </defs>

  <rect width="100%" height="100%" fill="#ffffff" rx="8" stroke="#e2e8f0" stroke-width="2"/>
  <text x="30" y="40" class="title">LOG APPENDIX — BPPK Notes: Sticker &amp; RFID Placement</text>
  <text x="30" y="65" class="subtitle">Logbook Appendix Page 70 (Facsimile Diagram)</text>

  <!-- Left: Sticker Placements -->
  <g transform="translate(40, 90)">
    <rect x="0" y="0" width="340" height="545" fill="#f8fafc" rx="8" stroke="#e2e8f0"/>
    <text x="20" y="30" class="subtitle">(A) Sticker Placements</text>

    <!-- 1. Title Page Placement -->
    <g transform="translate(30, 55)">
      <text x="0" y="0" class="label" font-weight="bold">1. Title Page (Halaman Tajuk)</text>
      <!-- Book Outline -->
      <rect x="15" y="15" width="110" height="150" fill="#ffffff" stroke="#334155" stroke-width="2" rx="3"/>
      <text x="45" y="70" class="desc" font-weight="600">Title</text>
      <text x="43" y="90" class="desc" font-weight="600">Page</text>
      
      <!-- Barcode Sticker at bottom left of Title Page -->
      <rect x="25" y="125" width="55" height="20" class="sticker"/>
      <line x1="30" y1="130" x2="30" y2="140" stroke="#ca8a04" stroke-width="1.5"/>
      <line x1="35" y1="130" x2="35" y2="140" stroke="#ca8a04" stroke-width="1.5"/>
      <line x1="40" y1="130" x2="40" y2="140" stroke="#ca8a04" stroke-width="1.5"/>
      <line x1="45" y1="130" x2="45" y2="140" stroke="#ca8a04" stroke-width="1.5"/>
      
      <!-- Dimension 2.5cm -->
      <line x1="85" y1="165" x2="85" y2="145" class="dim"/>
      <line x1="82" y1="165" x2="88" y2="165" stroke="#e11d48"/>
      <line x1="82" y1="145" x2="88" y2="145" stroke="#e11d48"/>
      <text x="95" y="158" class="desc" font-weight="bold" fill="#e11d48">2.5 cm</text>

      <!-- Label -->
      <text x="140" y="138" class="label" font-weight="bold">① Barcode Sticker</text>
    </g>

    <!-- Separator -->
    <line x1="20" y1="260" x2="320" y2="260" stroke="#cbd5e1" stroke-width="1"/>

    <!-- 2. Spine Sticker Placement -->
    <g transform="translate(30, 280)">
      <text x="0" y="0" class="label" font-weight="bold">2. Book Spine (Tulang Buku)</text>
      <!-- Spine Outline -->
      <rect x="35" y="15" width="28" height="180" fill="#ffffff" stroke="#334155" stroke-width="2" rx="2"/>
      
      <!-- Call Number Spine Sticker -->
      <rect x="37" y="145" width="24" height="30" class="sticker"/>
      <text x="42" y="160" font-size="10px" font-weight="bold">F</text>
      <text x="40" y="170" font-size="8px">PLY</text>

      <!-- Dimension 2.5cm -->
      <line x1="70" y1="195" x2="70" y2="175" class="dim"/>
      <line x1="67" y1="195" x2="73" y2="195" stroke="#e11d48"/>
      <line x1="67" y1="175" x2="73" y2="175" stroke="#e11d48"/>
      <text x="80" y="188" class="desc" font-weight="bold" fill="#e11d48">2.5 cm</text>

      <!-- Label -->
      <text x="80" y="130" class="label" font-weight="bold">② Call Number</text>
      <text x="95" y="148" class="label" font-weight="bold">Spine Sticker</text>
    </g>
  </g>

  <!-- Right: RFID Tag Placement -->
  <g transform="translate(420, 90)">
    <rect x="0" y="0" width="340" height="545" fill="#f8fafc" rx="8" stroke="#e2e8f0"/>
    <text x="20" y="30" class="subtitle">(B) RFID Placement</text>

    <!-- Open Book from Back Diagram -->
    <g transform="translate(25, 60)">
      <!-- Left Page -->
      <path d="M 20,40 Q 80,30 140,35 L 140,250 Q 80,240 20,250 Z" fill="#ffffff" stroke="#334155" stroke-width="2"/>
      <!-- Right Page (Back Cover) -->
      <path d="M 140,35 Q 200,30 260,40 L 260,250 Q 200,240 140,250 Z" fill="#ffffff" stroke="#334155" stroke-width="2"/>
      
      <!-- Book Gutter / Inner Hinge -->
      <line x1="140" y1="35" x2="140" y2="250" stroke="#0f172a" stroke-width="3"/>

      <!-- RFID Tag in Inner Gutter -->
      <rect x="135" y="80" width="10" height="110" class="rfid"/>
      
      <!-- Arrow to Tag -->
      <path d="M 240,65 Q 180,65 148,82" fill="none" stroke="#16a34a" stroke-width="2" marker-end="url(#arrowhead)"/>
      <text x="180" y="60" class="label" font-weight="bold" fill="#15803d">RFID Tag</text>
    </g>

    <!-- Guidelines Checklist -->
    <g transform="translate(30, 335)">
      <rect x="0" y="0" width="280" height="175" fill="#f0fdf4" rx="6" stroke="#86efac" stroke-width="1.5"/>
      <text x="15" y="28" class="subtitle" fill="#166534">Placement Rules:</text>
      
      <circle cx="25" cy="55" r="4" fill="#16a34a"/>
      <text x="38" y="60" class="label" font-weight="bold">2nd page from back cover</text>

      <circle cx="25" cy="95" r="4" fill="#16a34a"/>
      <text x="38" y="95" class="label" font-weight="bold">Make sure text readable</text>
      <text x="38" y="113" class="desc">(Do not obscure printed matter)</text>

      <circle cx="25" cy="145" r="4" fill="#16a34a"/>
      <text x="38" y="145" class="label" font-weight="bold">Max 3 pages from back</text>
      <text x="38" y="163" class="desc">cover (threshold constraint)</text>
    </g>
  </g>
</svg>"""

with open(os.path.join(sketch_dir, 'sketch_p70_sticker_and_rfid_placement.svg'), 'w', encoding='utf-8') as f:
    f.write(svg_p70)

print('All 6 SVG sketches generated successfully!')
