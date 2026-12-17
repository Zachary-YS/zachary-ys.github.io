"""Generate the beach / seagull / sunset hero painting as SVG (ukiyo-e layout, oil-paint palette)."""
import random, math, sys
random.seed(7)
W, H, HOR = 1600, 720, 470          # canvas and horizon
SX, SY, SR = 1130, 372, 112          # sun

def bez(p0, p1, p2, p3, t):
    u = 1 - t
    return (u**3*p0[0] + 3*u*u*t*p1[0] + 3*u*t*t*p2[0] + t**3*p3[0],
            u**3*p0[1] + 3*u*u*t*p1[1] + 3*u*t*t*p2[1] + t**3*p3[1])

# shoreline as two cubic segments
SEG = [((540, 720), (640, 672), (820, 634), (1060, 614)),
       ((1060, 614), (1300, 594), (1480, 590), (1600, 588))]
def shore(n=120):
    pts = []
    for s in SEG:
        for i in range(n):
            pts.append(bez(*s, i / n))
    pts.append(SEG[-1][3])
    return pts
SH = shore()
shore_d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in SH)

out = []
o = out.append
o(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
o('''<defs>
  <filter id="rough" x="-6%" y="-6%" width="112%" height="112%">
    <feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="4" result="n"/>
    <feDisplacementMap in="SourceGraphic" in2="n" scale="7" xChannelSelector="R" yChannelSelector="G"/>
  </filter>
  <filter id="roughFine" x="-6%" y="-20%" width="112%" height="140%">
    <feTurbulence type="fractalNoise" baseFrequency="0.09" numOctaves="2" seed="9" result="n"/>
    <feDisplacementMap in="SourceGraphic" in2="n" scale="4" xChannelSelector="R" yChannelSelector="G"/>
  </filter>
  <filter id="streakLight" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="0.0022 0.085" numOctaves="3" seed="11"/>
    <feColorMatrix type="matrix" values="0 0 0 0 0.99  0 0 0 0 0.95  0 0 0 0 0.86  3.6 0 0 0 -2.15"/>
  </filter>
  <filter id="streakWarm" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="0.003 0.11" numOctaves="3" seed="23"/>
    <feColorMatrix type="matrix" values="0 0 0 0 0.95  0 0 0 0 0.62  0 0 0 0 0.38  0 3.4 0 0 -1.85"/>
  </filter>
  <filter id="streakSea" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="0.0035 0.16" numOctaves="3" seed="5"/>
    <feColorMatrix type="matrix" values="0 0 0 0 0.66  0 0 0 0 0.77  0 0 0 0 0.83  3.4 0 0 0 -1.9"/>
  </filter>
  <filter id="streakDeep" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="0.004 0.14" numOctaves="3" seed="31"/>
    <feColorMatrix type="matrix" values="0 0 0 0 0.07  0 0 0 0 0.19  0 0 0 0 0.29  0 3.2 0 0 -1.7"/>
  </filter>
  <filter id="sandGrain" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="0.75" numOctaves="2" seed="3"/>
    <feColorMatrix type="matrix" values="0 0 0 0 0.52  0 0 0 0 0.38  0 0 0 0 0.22  2.6 0 0 0 -1.15"/>
  </filter>
  <filter id="grain" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="2"/>
    <feColorMatrix type="matrix" values="0 0 0 0 0.30  0 0 0 0 0.24  0 0 0 0 0.16  2.2 0 0 0 -1.0"/>
  </filter>
  <filter id="mottle" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="0.006" numOctaves="3" seed="17"/>
    <feColorMatrix type="matrix" values="0 0 0 0 0.55  0 0 0 0 0.45  0 0 0 0 0.30  1.6 0 0 0 -0.72"/>
  </filter>
  <filter id="halo" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="18"/></filter>

  <linearGradient id="skyTop" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#1E4663" stop-opacity=".58"/>
    <stop offset=".34" stop-color="#1E4663" stop-opacity=".22"/>
    <stop offset=".62" stop-color="#1E4663" stop-opacity="0"/>
  </linearGradient>
  <radialGradient id="glow" gradientUnits="userSpaceOnUse" cx="1130" cy="380" r="780"
                  gradientTransform="translate(1130 380) scale(1 .52) translate(-1130 -380)">
    <stop offset="0" stop-color="#F8CB82" stop-opacity=".98"/>
    <stop offset=".2" stop-color="#F2AA66" stop-opacity=".8"/>
    <stop offset=".48" stop-color="#E7895E" stop-opacity=".38"/>
    <stop offset="1" stop-color="#E7895E" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="horizonGlow" gradientUnits="userSpaceOnUse" cx="1130" cy="468" r="980"
                  gradientTransform="translate(1130 468) scale(1 .16) translate(-1130 -468)">
    <stop offset="0" stop-color="#FAD9A2" stop-opacity=".95"/>
    <stop offset=".55" stop-color="#F3C28C" stop-opacity=".45"/>
    <stop offset="1" stop-color="#F3C28C" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="sea" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#557C96"/>
    <stop offset=".22" stop-color="#2D5876"/>
    <stop offset=".6" stop-color="#1E4663"/>
    <stop offset="1" stop-color="#173A54"/>
  </linearGradient>
  <radialGradient id="seaGlow" gradientUnits="userSpaceOnUse" cx="1130" cy="474" r="560"
                  gradientTransform="translate(1130 474) scale(1 .3) translate(-1130 -474)">
    <stop offset="0" stop-color="#F0A35F" stop-opacity=".62"/>
    <stop offset=".5" stop-color="#D9845A" stop-opacity=".22"/>
    <stop offset="1" stop-color="#D9845A" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="sand" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#EDD7AA"/>
    <stop offset=".55" stop-color="#E2C18D"/>
    <stop offset="1" stop-color="#D3AC74"/>
  </linearGradient>
  <linearGradient id="cloud" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#FBF1DC"/>
    <stop offset="1" stop-color="#F2C99A"/>
  </linearGradient>
  <radialGradient id="sunPaint" cx=".42" cy=".38" r=".7">
    <stop offset="0" stop-color="#DE5636"/>
    <stop offset=".7" stop-color="#CC3B2E"/>
    <stop offset="1" stop-color="#B8322A"/>
  </radialGradient>
  <clipPath id="skyClip"><rect x="0" y="0" width="1600" height="470"/></clipPath>
  <clipPath id="seaClip"><rect x="0" y="470" width="1600" height="250"/></clipPath>
  <clipPath id="sunClip"><circle cx="1130" cy="372" r="112"/></clipPath>
''')
beach_d = shore_d + " L1600,720 L540,720 Z"
o(f'  <clipPath id="beachClip"><path d="{beach_d}"/></clipPath>')
o('</defs>')

# ---- sky
o('<rect width="1600" height="720" fill="#F3ECD8"/>')
o('<rect width="1600" height="470" fill="url(#skyTop)"/>')
o('<rect width="1600" height="720" fill="url(#glow)" clip-path="url(#skyClip)"/>')
o('<rect width="1600" height="720" fill="url(#horizonGlow)" clip-path="url(#skyClip)"/>')
o('<g clip-path="url(#skyClip)"><rect width="1600" height="470" filter="url(#streakLight)" opacity=".26"/>'
  '<rect x="380" y="120" width="1220" height="350" filter="url(#streakWarm)" opacity=".34"/></g>')

# ---- distant headlands (far right)
o('<path d="M1210,470 C1260,461 1310,455 1370,454 C1430,453 1500,450 1600,452 L1600,470 Z" fill="#8AA3B5" opacity=".55" filter="url(#rough)"/>')
o('<path d="M1338,470 C1366,461 1388,447 1418,442 C1456,436 1488,428 1528,430 C1562,432 1586,437 1600,439 L1600,470 Z" fill="#3F6585" opacity=".9" filter="url(#rough)"/>')

# ---- sun with halo
o(f'<circle cx="{SX}" cy="{SY}" r="{SR+40}" fill="#F3A65E" opacity=".35" filter="url(#halo)"/>')
o(f'<circle cx="{SX}" cy="{SY}" r="{SR}" fill="url(#sunPaint)" filter="url(#rough)"/>')
o(f'<g clip-path="url(#sunClip)"><rect x="{SX-SR}" y="{SY-SR}" width="{2*SR}" height="{2*SR}" filter="url(#grain)" opacity=".45"/>'
  f'<rect x="{SX-SR}" y="{SY-SR}" width="{2*SR}" height="{2*SR}" filter="url(#streakWarm)" opacity=".35"/></g>')

# ---- soft painted sunset streaks (oil) + puffy woodblock clouds
o('<filter id="soft" x="-20%" y="-200%" width="140%" height="500%"><feGaussianBlur stdDeviation="5"/></filter>')
for (cx, cy, rx, ry, c, op) in [(430, 372, 300, 8, "#F0B48A", .42), (760, 318, 210, 6, "#EBA68A", .30),
                                (300, 300, 180, 5, "#F3C9A0", .28), (1460, 404, 170, 6, "#F0B07E", .4),
                                (980, 452, 260, 5, "#F6CF98", .55)]:
    o(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{c}" opacity="{op}" filter="url(#soft)"/>')

def cloud(x0, x1, base, hmax, seed, curls):
    rnd = random.Random(seed)
    circles = []
    x = x0
    while x < x1:
        r = rnd.uniform(0.55, 1.0) * hmax
        if x - x0 < hmax or x1 - x < hmax: r *= 0.7
        circles.append((x + r * 0.9, base - r * 0.55, r))
        x += r * 1.35
    body = f'<rect x="{x0+hmax*0.4:.1f}" y="{base-hmax*0.55:.1f}" width="{x1-x0-hmax*0.4:.1f}" height="{hmax*0.55:.1f}" rx="{hmax*0.27:.1f}"/>'
    circ = "".join(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}"/>' for cx, cy, r in circles)
    clip_id = f"cb{seed}"
    parts = [f'<clipPath id="{clip_id}"><rect x="0" y="0" width="1600" height="{base:.1f}"/></clipPath>',
             f'<g clip-path="url(#{clip_id})" filter="url(#roughFine)">',
             f'<g fill="none" stroke="#1E4663" stroke-opacity=".42" stroke-width="5">{body}{circ}</g>',
             f'<g fill="url(#cloud)">{body}{circ}</g>']
    for (cx, cy, r) in [circles[i] for i in curls if i < len(circles)]:
        rr = r * 0.42
        parts.append(f'<path d="M{cx+rr:.1f},{cy+r*0.15:.1f} a{rr:.1f},{rr:.1f} 0 1 0 {-rr:.1f},{rr:.1f} '
                     f'a{rr*0.55:.1f},{rr*0.55:.1f} 0 1 0 {rr*0.1:.1f},{-rr*1.05:.1f}" fill="none" stroke="#1E4663" '
                     f'stroke-opacity=".38" stroke-width="1.6" stroke-linecap="round"/>')
    parts.append('</g>')
    parts.append(f'<path d="M{x0+hmax*0.5:.1f},{base-1.5:.1f} H{x1-hmax*0.2:.1f}" stroke="#1E4663" stroke-opacity=".42" stroke-width="2.2" filter="url(#roughFine)"/>')
    return "".join(parts)
o(cloud(934, 1372, 424, 30, 3, (1, 4)))
o(cloud(1250, 1530, 300, 22, 8, (2,)))

# ---- sea
o('<rect x="0" y="470" width="1600" height="250" fill="url(#sea)"/>')
o('<rect x="0" y="470" width="1600" height="250" fill="url(#seaGlow)"/>')
o('<g clip-path="url(#seaClip)"><rect x="0" y="470" width="1600" height="250" filter="url(#streakSea)" opacity=".5"/>'
  '<rect x="0" y="470" width="1600" height="250" filter="url(#streakDeep)" opacity=".45"/></g>')
o('<rect x="0" y="467.5" width="1600" height="3.5" fill="#F7D9A6" opacity=".75" filter="url(#roughFine)"/>')

# sun reflection: oil-paint dabs on the water
cols = ["#CC3B2E", "#E57E3E", "#F2B05E", "#F7D08E", "#E0563A"]
for i in range(17):
    y = 477 + i * 8.6 + random.uniform(-1.5, 1.5)
    w = 230 * (1 - i / 21) * random.uniform(0.55, 1.05)
    x = SX - w / 2 + random.uniform(-10, 10) * (1 + i / 6)
    h = random.uniform(3.2, 6.0)
    c = cols[i % len(cols)] if i > 1 else "#F7D08E"
    op = 0.92 - i * 0.03
    o(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{h/2:.1f}" fill="{c}" opacity="{op:.2f}" filter="url(#roughFine)"/>')
for _ in range(26):  # loose dabs around the column
    y = random.uniform(480, 600)
    spread = 40 + (y - 470) * 0.9
    x = SX + random.uniform(-spread, spread)
    w = random.uniform(10, 38); h = random.uniform(2, 4)
    o(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{h/2:.1f}" fill="{random.choice(cols)}" opacity="{random.uniform(.45,.8):.2f}"/>')

# mid-sea crest marks
for (x, y, s) in [(420, 548, 1.0), (735, 566, 0.9), (965, 528, 0.8), (1330, 540, 0.85), (1500, 516, 0.7), (180, 520, 0.7)]:
    o(f'<path transform="translate({x},{y}) scale({s})" d="M0,0 q14,-9 28,0 q14,9 28,0" fill="none" stroke="#F3ECD8" '
      f'stroke-opacity=".62" stroke-width="2.4" stroke-linecap="round"/>')

# ---- beach
o(f'<path d="{beach_d}" fill="url(#sand)"/>')
o('<g clip-path="url(#beachClip)"><rect x="540" y="580" width="1060" height="140" filter="url(#sandGrain)" opacity=".42"/></g>')
for _ in range(9):  # dry-brush strokes along the beach
    t0 = random.uniform(0.15, 0.85)
    i0 = int(t0 * (len(SH) - 1)); i1 = min(len(SH) - 1, i0 + random.randint(18, 40))
    dy = random.uniform(26, 110)
    d = "M" + " L".join(f"{x:.1f},{y+dy:.1f}" for x, y in SH[i0:i1:3])
    o(f'<path d="{d}" fill="none" stroke="#C99A62" stroke-opacity="{random.uniform(.18,.32):.2f}" stroke-width="{random.uniform(2,4):.1f}" '
      f'stroke-linecap="round" filter="url(#roughFine)" clip-path="url(#beachClip)"/>')
# wet sand reflecting the sunset
o(f'<path d="{shore_d}" fill="none" stroke="#EBCDA0" stroke-width="26" stroke-opacity=".85" transform="translate(0,13)" clip-path="url(#beachClip)" filter="url(#roughFine)"/>')
o(f'<path d="{shore_d}" fill="none" stroke="#F2B878" stroke-width="7" stroke-opacity=".45" transform="translate(0,18)" clip-path="url(#beachClip)" filter="url(#roughFine)"/>')
# foam edge
o(f'<path d="{shore_d}" fill="none" stroke="#FBF5E6" stroke-width="5" stroke-linecap="round" filter="url(#roughFine)"/>')

# ukiyo-e scalloped foam just offshore
scal = []
step = 9
for i in range(0, len(SH) - step, step):
    (x0, y0), (x1, y1) = SH[i], SH[i + step]
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 - 11
    scal.append(f"M{x0:.1f},{y0-6:.1f} Q{mx:.1f},{my-6:.1f} {x1:.1f},{y1-6:.1f}")
o(f'<path d="{" ".join(scal)}" fill="none" stroke="#FBF5E6" stroke-opacity=".9" stroke-width="2.4" stroke-linecap="round"/>')
scal2 = []
for i in range(4, len(SH) - step, step):
    (x0, y0), (x1, y1) = SH[i], SH[i + step]
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 - 9
    scal2.append(f"M{x0:.1f},{y0-24:.1f} Q{mx:.1f},{my-24:.1f} {x1:.1f},{y1-24:.1f}")
o(f'<path d="{" ".join(scal2)}" fill="none" stroke="#DDE7EC" stroke-opacity=".55" stroke-width="1.8" stroke-linecap="round"/>')
for _ in range(90):  # spray dots
    x, y = random.choice(SH[5:-5])
    o(f'<circle cx="{x+random.uniform(-6,6):.1f}" cy="{y-random.uniform(8,34):.1f}" r="{random.uniform(1.1,2.8):.1f}" '
      f'fill="#FBF5E6" opacity="{random.uniform(.55,.95):.2f}"/>')

# ---- seagulls (sumi ink)
GULL = "M-26,3 C-20,-6 -11,-9 -3,1 Q0,4 3,1 C11,-9 20,-6 26,3"
for (x, y, s, r) in [(905, 238, 1.15, -6), (986, 196, 0.82, 5), (848, 300, 0.62, -3), (1084, 326, 0.92, 3),
                     (1292, 182, 0.55, -8), (1196, 152, 0.45, 7), (1416, 236, 0.4, 4)]:
    o(f'<path transform="translate({x},{y}) rotate({r}) scale({s})" d="{GULL}" fill="none" stroke="#1F2A33" '
      f'stroke-width="{3.4/ max(s,0.6):.2f}" stroke-linecap="round" stroke-linejoin="round"/>')

# ---- paper texture over everything
o('<rect width="1600" height="720" filter="url(#grain)" opacity=".38"/>')
o('</svg>')
open(sys.argv[1], "w").write("\n".join(out))
print("wrote", sys.argv[1], sum(len(x) for x in out), "chars")
