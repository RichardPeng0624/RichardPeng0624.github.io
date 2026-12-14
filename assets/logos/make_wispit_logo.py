import math, sys, random
out = sys.argv[1]
RED, BLK, CRM, OCH = "#C23B30", "#1A1714", "#EFE4CC", "#B28D40"
cx, cy, tilt, inc = 300, 255, -24, 0.52   # disk centre, position angle, axis ratio

def on_ellipse(r, th_deg):
    t = math.radians(th_deg); x, y = r*math.cos(t), r*inc*math.sin(t)
    a = math.radians(tilt)
    return cx + x*math.cos(a) - y*math.sin(a), cy + x*math.sin(a) + y*math.cos(a)

bx, by = on_ellipse(190, 232)          # planet b in the gap
ccx, ccy = on_ellipse(98, 18)         # planet c, close in
# slit: diagonal line through planet b, steep angle
ang = math.radians(50); L = 900
sx1, sy1 = bx - L*math.cos(ang), by - L*math.sin(ang)
sx2, sy2 = bx + L*math.cos(ang), by + L*math.sin(ang)
# spectrum-like curve along the slit direction: jagged continuum + sharp absorption lines
rng = random.Random(7)
ux, uy = math.cos(ang), math.sin(ang); px, py = -uy, ux
# (position along the curve from planet b [px], depth, width); placed in the cream gaps
# between rings / wordmark so they stay visible; the last two groups pile up like a CO bandhead
lines = [(-236, 24, 2.4), (-227, 30, 2.4), (-218, 18, 2.4),
         (49, 12, 2.4), (182, 12, 2.4),
         (253, 14, 2.2), (260, 20, 2.2), (266, 26, 2.2), (271, 30, 2.2),
         (446, 16, 2.4), (455, 24, 2.4), (462, 30, 2.4), (468, 34, 2.4)]
spec = []
for i in range(0, 1201):
    t = -420 + i*1.0
    f = 3.0*math.sin(t/41.0) + 1.0*math.sin(t/6.3 + 1.3) + rng.uniform(-0.4, 0.4)
    for t0, depth, w in lines:
        f -= depth*math.exp(-0.5*((t - t0)/w)**2)
    spec.append((bx + t*ux + f*px, by + t*uy + f*py))
spec_pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in spec)
# red wedge along the slit, tip just short of planet b
d = 34; tip = (bx + d*math.cos(ang+math.pi), by + d*math.sin(ang+math.pi))
base_c = (bx + 210*math.cos(ang+math.pi), by + 210*math.sin(ang+math.pi))
nx, ny = -math.sin(ang), math.cos(ang); w = 34
wedge = [tip, (base_c[0]+w*nx, base_c[1]+w*ny), (base_c[0]-w*nx, base_c[1]-w*ny)]
pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in wedge)

def ring(r, sw, extra=""):
    return f'<ellipse cx="0" cy="0" rx="{r}" ry="{r*inc:.1f}" fill="none" stroke="{BLK}" stroke-width="{sw}" {extra}/>'

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600" width="600" height="600">
  <rect width="600" height="600" fill="{CRM}"/>
  <!-- spectrum through planet b -->
  <polyline points="{spec_pts}" fill="none" stroke="{BLK}" stroke-width="7.5" stroke-linejoin="round"/>
  <!-- multi-ringed disk -->
  <g transform="translate({cx},{cy}) rotate({tilt})">
    {ring(262, 30)}
    {ring(222, 6)}
    {ring(150, 22)}
    {ring(98, 5, 'stroke-dasharray="14 9"')}
  </g>
  <!-- red wedge pointing at b -->
  <polygon points="{pts}" fill="{RED}"/>
  <!-- star -->
  <circle cx="{cx}" cy="{cy}" r="42" fill="{RED}"/>
  <circle cx="{cx}" cy="{cy}" r="42" fill="none" stroke="{BLK}" stroke-width="5"/>
  <!-- planet c -->
  <circle cx="{ccx:.1f}" cy="{ccy:.1f}" r="11" fill="{BLK}"/>
  <!-- planet b -->
  <circle cx="{bx:.1f}" cy="{by:.1f}" r="27" fill="none" stroke="{OCH}" stroke-width="8"/>
  <circle cx="{bx:.1f}" cy="{by:.1f}" r="17" fill="{RED}"/>
  <!-- wordmark -->
  <g transform="translate(0,505) skewX(-12)">
    <rect x="40" y="-58" width="414" height="96" fill="{BLK}"/>
    <rect x="462" y="-58" width="100" height="96" fill="{RED}"/>
  </g>
  <text x="64" y="535" font-family="DIN Condensed" font-weight="bold" font-size="104" letter-spacing="6" fill="{CRM}">WISPIT</text>
  <text x="486" y="535" font-family="DIN Condensed" font-weight="bold" font-size="104" fill="{CRM}">2</text>
</svg>'''
open(out, "w").write(svg)
print(f"b at {bx:.0f},{by:.0f}; c at {ccx:.0f},{ccy:.0f}")
