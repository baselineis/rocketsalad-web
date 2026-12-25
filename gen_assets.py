#!/usr/bin/env python3
"""Generate the flat-vector SVG assets (vehicles, scenery props, gear icons) into assets/."""
import math, os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
os.makedirs(OUT, exist_ok=True)

P, PD, GL, TR, TY, RIM, AC = (
    'fill="var(--paint,#e8542f)"', 'fill="var(--paint-dark,#b53a1f)"', 'fill="var(--glass,#bfe3e0)"',
    'fill="var(--trim,#2a2433)"', 'fill="var(--tyre,#1d1a24)"', 'fill="var(--rim,#d9cfc0)"', 'fill="var(--accent,#ffd166)"',
)


def write(name, viewbox, body):
    path = os.path.join(OUT, name + ".svg")
    open(path, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}">{body}</svg>\n')


def wheel(cx):
    tread = "".join(f'<rect x="-7" y="-39" width="14" height="10" rx="2.5" transform="rotate({i*30})"/>' for i in range(12))
    lugs = "".join(
        f'<circle cx="{12.5*math.sin(math.radians(a)):.1f}" cy="{-12.5*math.cos(math.radians(a)):.1f}" r="3.6"/>' for a in range(0, 360, 72)
    )
    return (
        f'<g class="wheel" transform="translate({cx},164)"><g {TY}><circle r="34"/>{tread}</g>'
        f'<circle r="21" {RIM}/><g {TY}>{lugs}</g><circle r="5.5" {TR}/></g>'
    )


def arch(cx):
    return f'<path d="M{cx-45} 165 A45 45 0 0 1 {cx+45} 165 Z" {TR}/>'


def driver(cx, cy):
    return f'<g {TR} opacity=".55"><circle cx="{cx}" cy="{cy}" r="8.5"/><path d="M{cx-15} {cy+17} Q{cx} {cy+3} {cx+15} {cy+17} Z"/></g>'


def vehicle(name, rear, front, body):
    write("vehicle-" + name, "0 0 400 220", f'<g class="body">{body}</g>{wheel(rear)}{wheel(front)}')


# ---- shorty: boxy short-wheelbase 4x4 ----
vehicle("shorty", 122, 290, "".join([
    # spare on the back door, seen edge-on (tread facing us), not as a disc
    f'<rect x="58" y="100" width="8" height="12" rx="2" {TR}/><rect x="42" y="80" width="19" height="52" rx="7" {TY}/>'
    + "".join(f'<rect x="39.5" y="{y}" width="5" height="5" rx="1.5" {TY}/>' for y in range(86, 126, 8))
    + "".join(f'<rect x="45" y="{y}" width="13" height="2" rx="1" {RIM} opacity=".28"/>' for y in range(87, 127, 8)) ,
    f'<rect x="76" y="42" width="152" height="6" rx="3" {TR}/><rect x="88" y="46" width="5" height="8" {TR}/><rect x="208" y="46" width="5" height="8" {TR}/>',
    f'<rect x="94" y="20" width="24" height="22" rx="3" {AC}/><rect x="102" y="15" width="9" height="6" rx="1.5" {TR}/>',
    f'<rect x="128" y="27" width="76" height="15" rx="7.5" {PD}/><rect x="146" y="27" width="4" height="15" {TR}/><rect x="182" y="27" width="4" height="15" {TR}/>',
    f'<path d="M62 150 L62 62 Q62 52 72 52 L228 52 Q236 52 239 60 L250 102 L336 106 Q350 107 350 120 L350 150 Z" {P}/>',
    f'<path d="M62 128 H350 V150 H62 Z" {PD}/>',
    f'<rect x="78" y="64" width="60" height="36" rx="4" {GL}/>',
    f'<path d="M150 64 H224 Q229 64 231 69 L240 100 H150 Z" {GL}/>',
    driver(203, 82),
    f'<rect x="143" y="58" width="2.5" height="90" {PD}/><rect x="152" y="110" width="16" height="5" rx="2.5" {TR}/>',
    f'<path d="M234 44 L243 44 L259 104 L250 104 Z" {TR}/><rect x="229" y="34" width="20" height="13" rx="4" {TR}/>',
    f'<rect x="62" y="108" width="6" height="15" rx="2" {AC}/>',
    f'<rect x="338" y="111" width="12" height="12" rx="4" {AC}/>',
    arch(122), arch(290),
    f'<rect x="160" y="150" width="92" height="9" rx="2" {TR}/>',
    f'<rect x="46" y="142" width="26" height="14" rx="5" {TR}/>',
    f'<rect x="340" y="139" width="30" height="17" rx="5" {TR}/><rect x="357" y="110" width="7" height="34" rx="3.5" {TR}/><rect x="346" y="126" width="16" height="6" rx="3" {TR}/>',
    f'<circle cx="372" cy="150" r="4.5" {AC}/>',
]))

# ---- pickup: double cab with a loaded bed ----
vehicle("pickup", 112, 296, "".join([
    f'<rect x="52" y="54" width="5" height="46" rx="2.5" {TR} transform="rotate(-12 54 98)"/><rect x="36" y="42" width="15" height="18" rx="4" {TR} transform="rotate(-12 54 98)"/>',
    f'<rect x="62" y="72" width="32" height="28" rx="3" {AC}/><rect x="62" y="83" width="32" height="3" {TR} opacity=".35"/>',
    f'<rect x="97" y="80" width="26" height="20" rx="3" {PD}/>',
    f'<path d="M126 100 L136 58 L150 58 L150 66 L143 66 L135 100 Z" {TR}/><rect x="128" y="46" width="30" height="9" rx="4.5" {AC}/><rect x="128" y="53" width="30" height="5" rx="2.5" {TR}/>',
    f'<path d="M262 100 L252 42" stroke="var(--trim,#2a2433)" stroke-width="2" fill="none"/><path d="M252 42 L236 47 L253 53 Z" {AC}/>',
    f'<path d="M40 150 L40 98 L150 98 L156 64 Q158 56 166 56 L232 56 Q240 56 244 63 L262 100 L346 105 Q360 106 360 120 L360 150 Z" {P}/>',
    f'<path d="M40 128 H360 V150 H40 Z" {PD}/>',
    f'<path d="M168 66 H196 V98 H163 Z" {GL}/>',
    f'<path d="M205 66 H230 Q234 66 236 70 L250 98 H205 Z" {GL}/>',
    driver(222, 82),
    f'<rect x="199.5" y="60" width="2.5" height="88" {PD}/><rect x="150" y="98" width="2.5" height="50" {PD}/>',
    f'<rect x="170" y="108" width="15" height="5" rx="2.5" {TR}/><rect x="208" y="108" width="15" height="5" rx="2.5" {TR}/>',
    f'<rect x="40" y="103" width="6" height="15" rx="2" {AC}/>',
    f'<rect x="348" y="110" width="12" height="12" rx="4" {AC}/>',
    arch(112), arch(296),
    f'<rect x="150" y="150" width="108" height="9" rx="2" {TR}/>',
    f'<rect x="26" y="142" width="24" height="13" rx="5" {TR}/>',
    f'<rect x="350" y="139" width="30" height="17" rx="5" {TR}/><circle cx="382" cy="150" r="4.5" {AC}/>',
]))

# ---- wagon: long expedition wagon with a roof tent ----
vehicle("wagon", 104, 300, "".join([
    f'<rect x="22" y="58" width="4.5" height="90" rx="2" {TR}/>' + "".join(f'<rect x="22" y="{y}" width="12" height="3.5" {TR}/>' for y in (72, 92, 112, 132)),
    f'<rect x="44" y="48" width="192" height="6" rx="3" {TR}/><rect x="58" y="52" width="5" height="8" {TR}/><rect x="214" y="52" width="5" height="8" {TR}/>',
    f'<rect x="56" y="24" width="126" height="24" rx="7" {AC}/><rect x="84" y="24" width="5" height="24" {TR}/><rect x="150" y="24" width="5" height="24" {TR}/>',
    f'<rect x="192" y="37" width="38" height="11" rx="5.5" {TR}/><rect x="221" y="39.5" width="8" height="6" rx="3" {AC}/>',
    f'<path d="M34 150 L34 74 Q34 58 50 58 L232 58 Q240 58 244 65 L262 102 L348 107 Q362 108 362 121 L362 150 Z" {P}/>',
    f'<path d="M34 128 H362 V150 H34 Z" {PD}/>',
    f'<rect x="46" y="68" width="42" height="32" rx="4" {GL}/>',
    f'<rect x="97" y="68" width="54" height="32" rx="3" {GL}/>',
    f'<path d="M160 68 H230 Q234 68 236 72 L250 100 H160 Z" {GL}/>',
    driver(214, 84),
    f'<rect x="92" y="62" width="2.5" height="86" {PD}/><rect x="154.5" y="62" width="2.5" height="86" {PD}/>',
    f'<rect x="102" y="110" width="15" height="5" rx="2.5" {TR}/><rect x="164" y="110" width="15" height="5" rx="2.5" {TR}/>',
    f'<path d="M240 48 L249 48 L268 106 L259 106 Z" {TR}/><rect x="235" y="38" width="20" height="13" rx="4" {TR}/>',
    f'<rect x="34" y="106" width="6" height="15" rx="2" {AC}/>',
    f'<rect x="350" y="112" width="12" height="12" rx="4" {AC}/>',
    arch(104), arch(300),
    f'<rect x="142" y="150" width="120" height="9" rx="2" {TR}/>',
    f'<rect x="20" y="142" width="24" height="13" rx="5" {TR}/>',
    f'<rect x="352" y="139" width="30" height="17" rx="5" {TR}/><circle cx="384" cy="150" r="4.5" {AC}/>',
]))

# ---- scenery silhouettes (single colour: currentColor) ----
C = 'fill="currentColor"'
S = 'fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"'
write("cactus", "0 0 100 200",
      f'<g {C}><rect x="38" y="8" width="24" height="200" rx="12"/><rect x="10" y="62" width="18" height="60" rx="9"/><rect x="10" y="104" width="40" height="18" rx="9"/>'
      f'<rect x="72" y="34" width="18" height="60" rx="9"/><rect x="50" y="76" width="40" height="18" rx="9"/></g>')
write("boulders", "0 0 200 90",
      f'<g {C}><polygon points="8,90 16,54 42,36 74,46 90,90"/><polygon points="68,90 80,32 116,8 152,22 168,58 174,90"/><polygon points="150,90 160,62 182,52 196,70 200,90"/></g>')
write("snag", "0 0 100 200",
      f'<polygon points="43,200 47,38 53,38 59,200" {C}/><g {S}><path d="M50 124 L24 92 L19 64" stroke-width="6"/><path d="M51 96 L79 66 L85 40" stroke-width="6"/>'
      f'<path d="M50 68 L34 40 L36 24" stroke-width="5"/><path d="M50 46 L62 16" stroke-width="5"/><path d="M24 92 L8 88" stroke-width="4"/><path d="M79 66 L94 68" stroke-width="4"/></g>')
write("reeds", "0 0 120 100",
      f'<g {S} stroke-width="4"><path d="M16 100 Q15 60 6 26"/><path d="M30 100 Q30 50 34 8"/><path d="M46 100 Q48 64 60 34"/><path d="M62 100 Q60 58 54 20"/>'
      f'<path d="M78 100 Q80 56 76 14"/><path d="M94 100 Q96 66 108 36"/><path d="M106 100 Q104 70 96 46"/></g>'
      f'<g {C}><rect x="29" y="6" width="9" height="28" rx="4.5" transform="rotate(4 34 20)"/><rect x="72" y="12" width="9" height="28" rx="4.5" transform="rotate(-4 76 26)"/><rect x="50" y="18" width="8" height="24" rx="4" transform="rotate(-8 54 30)"/></g>')
write("signpost", "0 0 120 160",
      f'<g {C}><rect x="50" y="24" width="14" height="140" rx="2" transform="rotate(2 57 160)"/><polygon points="8,38 86,38 112,62 86,86 8,86" transform="rotate(-4 60 62)"/></g>')

# ---- gear icons (two tone: --ink + --pop) ----
I, Q = 'fill="var(--ink,#2a2433)"', 'fill="var(--pop,#ffd166)"'
IS = 'fill="none" stroke="var(--ink,#2a2433)" stroke-linecap="round" stroke-linejoin="round"'
QS = 'fill="none" stroke="var(--pop,#ffd166)" stroke-linecap="round" stroke-linejoin="round"'
write("icon-shovel", "0 0 120 120",
      f'<g transform="rotate(28 60 60)"><rect x="55.5" y="20" width="9" height="56" rx="4" {I}/><path d="M44 8 H76 V26 H68 V17 H52 V26 H44 Z" {I}/>'
      f'<path d="M42 70 H78 V92 Q78 110 60 116 Q42 110 42 92 Z" {Q}/><rect x="42" y="66" width="36" height="8" rx="3" {I}/></g>')
write("icon-winch", "0 0 120 120",
      f'<rect x="16" y="36" width="56" height="44" rx="6" {I}/><rect x="10" y="28" width="12" height="60" rx="5" {I}/><rect x="66" y="28" width="12" height="60" rx="5" {I}/>'
      + "".join(f'<rect x="{x}" y="42" width="4.5" height="32" rx="2" {Q}/>' for x in (28, 36.5, 45, 53.5))
      + f'<path d="M78 58 H96 V74" stroke-width="5" {IS}/><path d="M96 74 V84 A11 11 0 1 0 113 74" stroke-width="7" {QS}/>')
studs = "".join(f'<circle cx="{x}" cy="{y}" r="3"/>' for y in range(22, 100, 14) for x in (54, 66))
write("icon-boards", "0 0 120 120",
      f'<g transform="rotate(34 60 60)"><rect x="46" y="8" width="28" height="104" rx="8" {I} opacity=".55"/></g>'
      f'<g transform="rotate(-24 60 60)"><rect x="46" y="8" width="28" height="104" rx="8" {I}/><g {Q}>{studs}</g></g>')
write("icon-lowrange", "0 0 120 120",
      f'<rect x="18" y="68" width="84" height="40" rx="12" {I}/><rect x="34" y="82" width="52" height="12" rx="6" {Q}/>'
      f'<path d="M46 88 L68 36" stroke-width="9" {IS}/><circle cx="70" cy="28" r="16" {I}/><circle cx="70" cy="28" r="6" {Q}/>')
write("icon-difflock", "0 0 120 120",
      f'<rect x="8" y="32" width="24" height="56" rx="8" {I}/><rect x="88" y="32" width="24" height="56" rx="8" {I}/><rect x="30" y="54" width="60" height="12" {I}/>'
      f'<circle cx="60" cy="60" r="21" {I}/><rect x="49" y="58" width="22" height="16" rx="3" {Q}/><path d="M53.5 58 V52 a6.5 6.5 0 0 1 13 0 V58" stroke-width="4" {QS}/>')
write("icon-pressure", "0 0 120 120",
      f'<circle cx="46" cy="70" r="38" {I}/><circle cx="46" cy="70" r="17" {Q}/><circle cx="46" cy="70" r="6" {I}/>'
      f'<path d="M74 44 L84 36" stroke-width="6" {IS}/><circle cx="94" cy="28" r="19" {I}/><circle cx="94" cy="28" r="13" {Q}/><path d="M94 28 L101 20" stroke-width="3.5" {IS}/>')
tread = "".join(f'<rect x="-7" y="-52" width="14" height="14" rx="2.5" transform="rotate({i*360/14:.2f})"/>' for i in range(14))
write("icon-tyres", "0 0 120 120",
      f'<g transform="translate(60 60)"><g {I}><circle r="42"/>{tread}</g><circle r="23" {Q}/><circle r="8" {I}/></g>')

for old in ("pine-a", "pine-b", "pine-c"):
    p = os.path.join(OUT, old + ".svg")
    if os.path.exists(p):
        os.remove(p)
print("assets written:", sorted(os.listdir(OUT)))
