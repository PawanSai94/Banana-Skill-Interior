# Leg + floor-stop plan for east (A-H) and south (H-K) base runs. Coords: inches; x east+, y south+, east wall x=0, south wall y=177.
S=4; M=120
EAST=[("1",0.5,24),("2",24.5,24),("3",48.5,36),("4",84.5,15),("5",99.5,30),("6",130,47)]   # (num, start y, width) along east wall
SOUTH=[("7",27,18),("8",45,36),("9",81,18)]  # (num, start from H going west, width)
DEPTH=24; FRONT_IN=3.5; BACK_IN=3; SIDE_IN=1.5; STOP=21.5
W=int((164+2)*S+2*M)+60; H=int(225*S+2*M)+40
X=lambda x: M+(x+164)*S
Y=lambda y: M+(y+44)*S
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Helvetica, Arial, sans-serif">',f'<rect width="{W}" height="{H}" fill="#fff"/>',
f'<text x="40" y="40" font-size="22" font-weight="700" fill="#222">Cabinet legs, floor stop line &amp; windows — east and south walls</text>',
f'<text x="40" y="64" font-size="13" fill="#555">Estimate for IKEA SEKTION base cabinets on legs (±1"). Red dots = legs. Green = LVP goes here. Hatched = no flooring needed (under cabinets).</text>']
# finished floor area (whole room region shown) green
o.append(f'<rect x="{X(-164)}" y="{Y(-40)}" width="{164*S}" height="{217*S}" fill="#e3f3e1"/>')
o.append(f'<line x1="{X(-164)}" y1="{Y(0)}" x2="{X(-30)}" y2="{Y(0)}" stroke="#9bbf98" stroke-dasharray="8 6"/>')
o.append(f'<text x="{X(-90)}" y="{Y(-22)}" font-size="16" font-weight="700" fill="#2c7a2c" text-anchor="middle">DINING ROOM — floor runs all the way to the east wall</text>')
o.append(f'<text x="{X(-90)}" y="{Y(-16)}" font-size="12" fill="#2c7a2c" text-anchor="middle">(¼" gap at the wall, hidden by baseboard / shoe molding)</text>')
o.append(f'<line x1="{X(0)}" y1="{Y(-40)}" x2="{X(0)}" y2="{Y(0)}" stroke="#222" stroke-width="8"/>')
# cabinet footprints (no floor zone up to STOP)
def nofloor(x0,y0,x1,y1):
    o.append(f'<rect x="{X(min(x0,x1))}" y="{Y(min(y0,y1))}" width="{abs(x1-x0)*S}" height="{abs(y1-y0)*S}" fill="url(#h)" stroke="none"/>')
o.insert(2,'<defs><pattern id="h" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="10" height="10" fill="#f3efe6"/><line x1="0" y1="0" x2="0" y2="10" stroke="#c9bfa8" stroke-width="3"/></pattern></defs>')
nofloor(0,0.5,-STOP,177)            # east run
nofloor(-STOP,177,-99,177-STOP)      # south run up to DW
legs=[]
def box_east(n,y0,w):
    o.append(f'<rect x="{X(-DEPTH)}" y="{Y(y0)}" width="{DEPTH*S}" height="{w*S}" fill="none" stroke="#333" stroke-width="1.5" stroke-dasharray="5 3"/>')
    o.append(f'<text x="{X(-DEPTH/2)}" y="{Y(y0+w/2)+5}" font-size="14" font-weight="700" fill="#333" text-anchor="middle">#{n}{" (stovetop)" if n == "3" else ""}</text>')
    for yy in (y0+SIDE_IN, y0+w-SIDE_IN):
        for xx in (-BACK_IN, -(DEPTH-FRONT_IN)): legs.append((xx,yy))
    if w>=30:
        for xx in (-BACK_IN, -(DEPTH-FRONT_IN)): legs.append((xx,y0+w/2))
def box_south(n,x0,w):
    o.append(f'<rect x="{X(-(x0+w))}" y="{Y(177-DEPTH)}" width="{w*S}" height="{DEPTH*S}" fill="none" stroke="#333" stroke-width="1.5" stroke-dasharray="5 3"/>')
    o.append(f'<text x="{X(-(x0+w/2))}" y="{Y(177-DEPTH/2)+5}" font-size="14" font-weight="700" fill="#333" text-anchor="middle">#{n}</text>')
    for xx in (-(x0+SIDE_IN), -(x0+w-SIDE_IN)):
        for yy in (177-BACK_IN, 177-(DEPTH-FRONT_IN)): legs.append((xx,yy))
    if w>=30:
        for yy in (177-BACK_IN, 177-(DEPTH-FRONT_IN)): legs.append((-(x0+w/2),yy))
for e in EAST: box_east(*e)
for s in SOUTH: box_south(*s)
# DW bay
o.append(f'<rect x="{X(-123)}" y="{Y(177-DEPTH)}" width="{24*S}" height="{DEPTH*S}" fill="none" stroke="#2e6f9e" stroke-width="1.5" stroke-dasharray="5 3"/>')
o.append(f'<text x="{X(-111)}" y="{Y(177-14)}" font-size="13" font-weight="700" fill="#1f4e6b" text-anchor="middle">DW</text><text x="{X(-111)}" y="{Y(177-9)}" font-size="10" fill="#1f4e6b" text-anchor="middle">floor all the</text><text x="{X(-111)}" y="{Y(177-6)}" font-size="10" fill="#1f4e6b" text-anchor="middle">way to the wall</text>')
for xx,yy in legs: o.append(f'<circle cx="{X(xx)}" cy="{Y(yy)}" r="5" fill="#c0392b"/>')
# stop lines
o.append(f'<polyline points="{X(0)},{Y(0.5)} {X(-STOP)},{Y(0.5)} {X(-STOP)},{Y(177-STOP)}" fill="none" stroke="#2c7a2c" stroke-width="3"/>')
o.append(f'<text x="{X(-STOP)-8}" y="{Y(-6)}" font-size="11" font-weight="700" fill="#2c7a2c" text-anchor="end">At A: floor runs up to the open end of cabinet #1; the finished end panel sits on the floor</text>')
o.append(f'<line x1="{X(-STOP)}" y1="{Y(177-STOP)}" x2="{X(-99)}" y2="{Y(177-STOP)}" stroke="#2c7a2c" stroke-width="3"/>')
o.append(f'<text x="{X(-STOP)-8}" y="{Y(60)}" font-size="13" font-weight="700" fill="#2c7a2c" text-anchor="end">FLOOR STOPS {STOP}" FROM EAST WALL →</text>')
o.append(f'<text x="{X(-60)}" y="{Y(177-STOP)-28}" font-size="13" font-weight="700" fill="#2c7a2c" text-anchor="middle">FLOOR STOPS {STOP}" FROM SOUTH WALL</text>')
# walls
o.append(f'<line x1="{X(0)}" y1="{Y(0)}" x2="{X(0)}" y2="{Y(177)}" stroke="#222" stroke-width="8"/><line x1="{X(0)}" y1="{Y(177)}" x2="{X(-123.5)}" y2="{Y(177)}" stroke="#222" stroke-width="8"/>')
# windows: east B-C (3.5-39.5) and F-G (93-129) from A; south window 2" in from I and J (x -47 to -79)
WIN_E=[("B","C",3.5,39.5),("F","G",93,129)]
for a,b,y0,y1 in WIN_E:
    o.append(f'<rect x="{X(0)-6}" y="{Y(y0)}" width="12" height="{(y1-y0)*S}" fill="#cfe4f2" stroke="#2e6f9e" stroke-width="2"/>')
    for yy in (y0,y1):
        o.append(f'<line x1="{X(0)}" y1="{Y(yy)}" x2="{X(-30)}" y2="{Y(yy)}" stroke="#2e6f9e" stroke-width="1.5" stroke-dasharray="6 4"/>')
    o.append(f'<text x="{X(0)+22}" y="{Y((y0+y1)/2)}" font-size="13" font-weight="700" fill="#2e6f9e" transform="rotate(90 {X(0)+22} {Y((y0+y1)/2)})" text-anchor="middle">WINDOW {a}–{b} · 36" · {y0:g}"–{y1:g}" from A</text>')
x0,x1=-47,-79
o.append(f'<rect x="{X(x1)}" y="{Y(177)-6}" width="{(x0-x1)*S}" height="12" fill="#cfe4f2" stroke="#2e6f9e" stroke-width="2"/>')
for xx in (x0,x1):
    o.append(f'<line x1="{X(xx)}" y1="{Y(177)}" x2="{X(xx)}" y2="{Y(177-30)}" stroke="#2e6f9e" stroke-width="1.5" stroke-dasharray="6 4"/>')
o.append(f'<text x="{X((x0+x1)/2)}" y="{Y(177)+44}" font-size="13" font-weight="700" fill="#2e6f9e" text-anchor="middle">SINK WINDOW 32" · 47"–79" from H</text>')
# stovetop D-E marker
o.append(f'<rect x="{X(-22)}" y="{Y(48.5)}" width="{20*S}" height="{36*S}" fill="none" stroke="#555" stroke-width="2"/>')
# cabinet edge positions along walls
marks = sorted({e for n,y0,w in EAST for e in (y0, y0+w)} - {177})
for yy in marks:
    if yy == 129.5:
        o.append(f'<text x="{X(-DEPTH)-6}" y="{Y(yy)-2}" font-size="10" fill="#333" text-anchor="end">129.5" | 130" corner</text>')
    elif yy != 130:
        o.append(f'<text x="{X(-DEPTH)-6}" y="{Y(yy)+4}" font-size="10" fill="#333" text-anchor="end">{yy:g}"</text>')
for n,xs,w in SOUTH:
    for xx in (xs, xs+w):
        o.append(f'<text x="{X(-xx)}" y="{Y(177-DEPTH)-4}" font-size="10" fill="#333" text-anchor="middle">{xx:g}"</text>')
for lbl,x,y in [("A",0,0),("B",0,3.5),("C",0,39.5),("D",0,48.5),("E",0,84.5),("F",0,93),("G",0,129),("H",0,177),("I",-45,177),("J",-81,177),("K",-123.5,177)]:
    o.append(f'<circle cx="{X(x)}" cy="{Y(y)}" r="5" fill="#222"/><text x="{X(x)+10}" y="{Y(y)+(18 if y==177 else -6)}" font-size="15" font-weight="700" fill="#222">{lbl}</text>')
o.append(f'<text x="{X(-150)}" y="{Y(30)}" font-size="13" fill="#2c7a2c">LVP everywhere in green,</text><text x="{X(-150)}" y="{Y(34)}" font-size="13" fill="#2c7a2c">incl. pantry, fridge alcove,</text><text x="{X(-150)}" y="{Y(38)}" font-size="13" fill="#2c7a2c">up to the west-wall raised box</text>')
o.append(f'<text x="40" y="{H-80}" font-size="12" fill="#555">Blue = windows (dashed lines carry the window edges across the cabinets). Small numbers = cabinet edges in inches from A (east wall) or from H (south wall).</text>')
o.append(f'<text x="40" y="{H-60}" font-size="12" fill="#555">Legs (est.): 1½" in from each cabinet side, 3" from the wall and 3½" behind the cabinet front (≈ 20½" from the wall); 30"+ cabinets get a middle pair.</text>')
o.append(f'<text x="40" y="{H-40}" font-size="12" fill="#555">Floor stops 21½" from the wall — about 1" in front of the front legs — and the toe kick (≈ 22" from the wall) covers the edge and the ¼" expansion gap.</text>')
o.append('</svg>')
open('/home/user/Banana-Skill-Interior/floorplans/floor_legs_plan.svg','w').write("\n".join(o))
print(W,H,len(legs))
