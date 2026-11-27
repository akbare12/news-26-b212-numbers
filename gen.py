#!/usr/bin/env python3
"""b212 numbers variant — THE WORLD IN ONE DAY, Thursday 26 November 2026.
Fresh build for news-image-20261126. Renders entry.png (1024x1024, <1 MiB).
Stdlib-free render deps: only Pillow at build time; main.py copies the PNG.
"""
import os, sys, math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

CREAM = (247, 241, 227); PAPER = (252, 248, 238); NAVY = (20, 38, 74)
RED = (176, 30, 36); GOLD = (196, 154, 46); INK = (26, 26, 26)
GREY = (90, 90, 90); TAN = (214, 196, 160); TAN_D = (190, 168, 128)
SEA = (168, 196, 205); LINE = (120, 110, 90)

FD = "/usr/share/fonts/truetype/dejavu/"
def font(name, size):
    MAX_FONT.append(size)
    return ImageFont.truetype(FD + name, size)
SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)

# ---------- content data (all 26 Nov 2026 unless tagged 25 Nov) ----------
HEROES = [
    dict(n=1, badge="C", region="NEW YORK", head="Macy's 100th parade postponed by weather",
         deck="The centenary parade is delayed for the first time ever over weather, as a storm brings 60 mph gusts.",
         why="WHY IT MATTERS: The first weather delay in 100 years; the parade moves to Sat 28 Nov, 08:30 ET.",
         src="Reuters", art="macys"),
    dict(n=2, badge="C", region="MUMBAI", head="Mumbai marks 18 years since the 26/11 attacks",
         deck="India honours the victims of the 2008 Mumbai attacks on the 18th anniversary, with memorials citywide.",
         why="WHY IT MATTERS: The anniversary falls on a day of fresh security warnings across India.",
         src="Reuters", art="mumbai"),
    dict(n=3, badge="R", region="CHESS", head="Gukesh plays the Rio Variation in Game 3",
         deck="World champion Gukesh opens Game 3 with the sharp Rio Variation as the match reaches its middlegame.",
         why="WHY IT MATTERS: Game 3 at 14:00 UTC sets the tone for the championship fight.",
         src="Reuters", art="chess"),
]
CARDS = [
    dict(n=4, badge="C", region="GAZA", head="Israel kills senior Hamas education official",
         deck="Strike in Deir al-Balah kills Khaled Abu Nada; 9 die.",
         src="Reuters", art="gaza"),
    dict(n=5, badge="C", region="KYIV", head="Russian missile hits Kyiv mall, 7 wounded",
         deck="Ballistic missile hits a Kyiv mall as 113 drones attack.",
         src="Reuters", art="kyiv"),
    dict(n=6, badge="C", region="BOGOR", head="Flooded gold mine: 13 dead, 13 missing",
         deck="Illegal gold mine floods in Bogor; 13 dead, 13 missing.",
         src="Reuters", art="bogor"),
    dict(n=7, badge="R", region="N. KOREA", head="Kim tours nuclear plant, urges tactical arms",
         deck="Kim visits a nuclear plant, urges tactical nuclear use.",
         src="KCNA via AP", art="nkorea"),
    dict(n=8, badge="C", region="LONDON", head="UK net migration falls to 77,000",
         deck="Net migration falls to 77,000, lowest since 1997: ONS.",
         src="ONS", art="ukmig"),
    dict(n=9, badge="R", region="BANGKOK", head="Oil depot blast in Bangkok hurts 7",
         deck="Bangkok oil depot blast injures seven; fire tamed fast.",
         src="Civitas Times", art="bangkok"),
    dict(n=10, badge="C", region="COLOGNE", head="Two held over synagogue attack plot",
         deck="Two Iraqi suspects held in Cologne over synagogue plot.",
         src="AP", art="cologne"),
    dict(n=11, badge="R", region="MOSCOW", head="Russia approves record post-Soviet arms budget",
         deck="Russia approves record post-Soviet military budget.",
         src="Reuters", art="russia"),
    dict(n=12, badge="CL", region="STRAIT OF HORMUZ", head="IRGC: tankers hit sea mines",
         deck="IRGC claims two tankers hit sea mines in the Strait; a 2M-barrel supertanker among them. Claim unverified.",
         src="Tasnim via Reuters", art="hormuz"),
    dict(n=13, badge="C", region="RIYADH", head="Saudi coalition hits 50 Houthi targets",
         deck="Saudi coalition destroys 50 Houthi targets in Yemen.",
         src="Reuters", art="saudi"),
]
ALSO = [
    (14, "C", "Iraq PM cracks down on two powerful armed factions"),
    (15, "C", "Australia-Fiji treaties enter into force"),
    (16, "R", "US and Qatar to help Venezuela clear bank arrears"),
    (17, "R", "Schaeffler sells 6.5% stake in Indian unit for $330m"),
    (18, "R", "QBE Insurance reports 9% rise in nine-month premiums"),
    (19, "R", "Norse Atlantic halts all flights, warns of bankruptcy"),
    (20, "R", "Kenya court halts US-backed Ebola facility"),
    (21, "R", "Kushner calls Putin a \u201csignificant figure\u201d"),
    (22, "R", "Copernicus confirms longest stretch above 2\u00b0C warming"),
    (23, "C", "Spain heads to snap election on Sunday"),
    (24, "R", "Eisenkot wins first Israel coalition deal \u00b7 25 Nov"),
    (25, "R", "Merz warns Russia\u2019s ambitions go beyond Ukraine \u00b7 25 Nov"),
    (26, "CL", "Poundland enters administration, 11,000 jobs at risk \u00b7 25 Nov"),
    (27, "CL", "Malaysia sues Google for $146m over harmful content \u00b7 25 Nov"),
    (28, "R", "US Bitcoin funds hit record $4.94bn Nov outflows \u00b7 25 Nov"),
    (29, "R", "Ukraine drones hit Savasleyka airbase, 5 jets damaged \u00b7 25 Nov"),
    (30, "CL", "Tanker reports projectile blast 50 nm west of Dubai \u00b7 25 Nov"),
    (31, "CL", "Tanker attacked 18 nm east of Khasab, crew safe \u00b7 25 Nov"),
    (32, "CL", "Saudi defences destroy missiles bound for Riyadh \u00b7 25 Nov"),
    (33, "CL", "Houthis claim strike on Ras Tanura refinery \u00b7 25 Nov"),
    (34, "CL", "SpaceX FCC approval for 1m orbital modules \u00b7 25 Nov"),
    (35, "R", "Judge urges dropping Case 4000 bribery charge \u00b7 25 Nov"),
    (36, "R", "Gold falls to $3,572/oz, down 0.2% on Thursday"),
    (37, "R", "Trump demands probe into GDP data"),
]
DATECHECK = [
    ("COP31 fails with no deal", "22 Nov"),
    ("Shenzhou-24 launches", "25 Nov"),
    ("Cartagena hostages freed", "25 Nov"),
    ("Australia-Solomon pact", "25 Nov"),
    ("Nvidia shares slide 3.9%", "25 Nov"),
    ("UNRWA update", "25 Nov"),
    ("Huawei convicted", "24 Nov"),
]
UTC_STRIP = [
    ("07:45", "Bangkok blast"),
    ("07:50", "Norse halts flights"),
    ("09:30", "UK migration"),
    ("13:30", "NBC 2025 rerun"),
    ("14:00", "Gukesh Game 3"),
    ("15:00", "NYC wind warning"),
    ("16:00", "Spain explainer"),
]
STRIP6 = [
    ("$93.8", "BRENT CRUDE / BARREL"),
    ("+0.9%", "BRENT RISES THURSDAY"),
    ("60", "MPH NYC WIND GUSTS"),
    ("1M", "SPACEX ORBITAL MODULES"),
    ("430", "IN THE DAY'S NEWS"),
    ("2M", "BARREL SUPERTANKER"),
]
REGIONS = [("EUROPE", 11, (20, 38, 74)), ("MIDDLE EAST", 10, (176, 30, 36)),
           ("ASIA", 7, (196, 154, 46)), ("N. AMERICA", 5, (46, 110, 90)),
           ("OCEANIA", 2, (120, 80, 140)), ("AFRICA", 1, (150, 90, 30)),
           ("S. AMERICA", 1, (60, 120, 60))]
PINS = [  # (story no, city, lon, lat)
    (1, "New York", -74.0, 40.7), (2, "Mumbai", 72.9, 19.1),
    (4, "Gaza", 34.45, 31.5), (5, "Kyiv", 30.5, 50.4),
    (6, "Bogor", 106.8, -6.6), (8, "London", -0.13, 51.5),
    (9, "Bangkok", 100.5, 13.75), (10, "Cologne", 6.96, 50.94),
    (13, "Riyadh", 46.7, 24.6), (14, "Baghdad", 44.4, 33.3),
]

# ---------- world map polygons (lon, lat) — dotted/tan, realistic continents ----------
NA = [(-168,66),(-150,70),(-130,71),(-115,68),(-95,69),(-85,66),(-75,62),(-65,60),
      (-55,52),(-60,47),(-70,44),(-72,41),(-76,39),(-80,32),(-85,30),(-90,21),
      (-97,16),(-95,19),(-105,20),(-110,23),(-115,30),(-120,34),(-125,40),
      (-125,49),(-135,58),(-150,60),(-165,60)]
SA = [(-80,10),(-75,11),(-70,12),(-62,10),(-52,5),(-50,0),(-40,-5),(-35,-8),
      (-40,-20),(-48,-28),(-58,-35),(-65,-40),(-70,-50),(-73,-54),(-70,-45),
      (-72,-30),(-75,-20),(-80,-5)]
AFRICA = [(-17,15),(-10,30),(-5,35),(10,37),(20,32),(30,31),(35,28),(40,15),
          (43,11),(48,11),(51,12),(44,0),(40,-10),(35,-20),(32,-29),(25,-34),
          (18,-35),(15,-27),(12,-18),(13,-10),(9,4),(-8,4)]
EURASIA = [(-10,36),(-9,43),(-2,48),(0,51),(5,54),(8,58),(12,56),(18,57),
           (22,59),(28,60),(30,65),(40,68),(55,68),(70,72),(80,73),(90,75),
           (100,76),(110,74),(120,73),(130,72),(140,72),(150,70),(160,69),
           (170,67),(178,65),(170,60),(162,58),(156,51),(142,52),(140,46),
           (135,43),(130,42),(127,40),(122,38),(120,32),(115,23),(110,20),
           (108,18),(105,10),(103,8),(100,8),(98,10),(95,16),(92,21),(90,22),
           (86,20),(80,15),(77,8),(75,13),(72,20),(68,23),(66,25),(62,25),
           (58,26),(56,27),(52,28),(48,30),(44,29),(41,24),(39,18),(43,12),
           (48,14),(54,16),(58,20),(59,23),(57,26),(54,26),(50,29),(48,30),
           (44,29),(40,20),(38,22),(35,28),(33,31),(30,36),(27,37),(23,36),
           (19,40),(15,44),(12,45),(8,44),(3,43),(0,39),(-2,37),(-6,36)]
UK = [(-5,50),(-3,53),(-5,56),(-3,58),(-1,57),(0,53),(1,51)]
AUS = [(113,-22),(114,-30),(115,-35),(120,-34),(125,-33),(130,-32),(135,-35),
       (138,-35),(140,-38),(145,-38),(150,-37),(153,-32),(153,-27),(150,-23),
       (146,-19),(142,-15),(142,-11),(137,-12),(135,-15),(132,-12),(130,-13),
       (126,-14),(122,-17),(118,-20)]
SUMATRA = [(95,5),(98,3),(101,0),(104,-3),(106,-6),(104,-6),(100,-2),(97,2)]
JAVA = [(105,-5.5),(108,-6.3),(112,-6.5),(114,-7.5),(114,-9),(110,-8.5),(106,-7.5)]
BORNEO = [(109,1),(112,4),(116,6),(118,2),(117,-2),(114,-3),(110,-2)]
NEWGUINEA = [(131,-1),(136,-2),(141,-3),(146,-6),(150,-9),(147,-9),(142,-8),
             (138,-7),(134,-4)]
JAPAN = [(130,31),(133,34),(137,35),(140,38),(141,42),(143,44),(140,40),
         (137,37),(132,33)]
LAND = [NA, SA, AFRICA, EURASIA, UK, AUS, SUMATRA, JAVA, BORNEO, NEWGUINEA, JAPAN]

def point_in_poly(lon, lat, poly):
    inside = False
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]; x2, y2 = poly[(i + 1) % n]
        if (y1 > lat) != (y2 > lat):
            xin = x1 + (lat - y1) * (x2 - x1) / (y2 - y1)
            if lon < xin:
                inside = not inside
    return inside

def on_land(lon, lat):
    return any(point_in_poly(lon, lat, p) for p in LAND)

# ---------- text helpers ----------
RENDERED = []  # (kind, text, bbox) — every item that must appear on the page
MAX_FONT = [0]

def track(kind, text, bbox):
    RENDERED.append((kind, text, bbox))

def wrap(d, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_lines(d, lines, x, y, fnt, color, lh=None, align="left", width=None):
    if lh is None:
        lh = int(fnt.size * 1.25)
    for ln in lines:
        if align == "center":
            d.text((x + (width - d.textlength(ln, font=fnt)) / 2, y), ln, font=fnt, fill=color)
        else:
            d.text((x, y), ln, font=fnt, fill=color)
        y += lh
    return y

def fit_lines(d, text, fnt, width, max_lines):
    """Wrap; shrink font one step at a time until it fits max_lines."""
    f = fnt
    while f.size > 7:
        lines = wrap(d, text, f, width)
        if len(lines) <= max_lines:
            return lines, f
        f = font(f.path if hasattr(f, "path") else "DejaVuSans.ttf", f.size - 1) \
            if False else ImageFont.truetype(FD + "DejaVuSans.ttf", f.size - 1)
    return wrap(d, text, f, width), f

# ---------- scene art (one drawn scene per story; no text inside art) ----------
def art_bg(d, box, sky, ground=None):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=sky)
    if ground:
        d.rectangle([x0, y1 - (y1 - y0) // 3, x1, y1], fill=ground)

def badge(d, box, n, color=RED):
    x0, y0, x1, y1 = box
    cx, cy, r = x0 + 13, y0 + 13, 11
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color, outline=(255, 255, 255), width=2)
    f = SANS_B(12)
    t = str(n)
    d.text((cx - d.textlength(t, font=f) / 2, cy - 8), t, font=f, fill=(255, 255, 255))

def draw_art(d, box, kind, n):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    if kind == "macys":
        art_bg(d, box, (135, 175, 205), (70, 80, 95))
        for i, bx in enumerate([x0 + 6, x0 + w // 3, x0 + 2 * w // 3]):
            d.rectangle([bx, y0 + h * 0.35, bx + w // 5, y1 - h // 3], fill=(52, 62, 78))
            for wy in range(3):
                d.rectangle([bx + 3, y0 + h * 0.4 + wy * 12, bx + w // 5 - 3, y0 + h * 0.4 + wy * 12 + 6], fill=(240, 210, 90))
        d.ellipse([x0 + w * 0.28, y0 + 4, x0 + w * 0.78, y0 + h * 0.55], fill=(214, 48, 70), outline=(120, 20, 30), width=2)
        d.ellipse([x0 + w * 0.36, y0 + 8, x0 + w * 0.55, y0 + h * 0.3], fill=(250, 240, 210))
        d.line([x0 + w * 0.3, y0 + h * 0.55, x0 + w * 0.3, y0 + h * 0.75], fill=(60, 40, 30), width=2)
        d.line([x0 + w * 0.75, y0 + h * 0.55, x0 + w * 0.75, y0 + h * 0.75], fill=(60, 40, 30), width=2)
    elif kind == "mumbai":
        art_bg(d, box, (38, 42, 66), (20, 22, 34))
        d.polygon([(x0 + w * 0.15, y1 - h // 3), (x0 + w * 0.5, y0 + 6), (x0 + w * 0.85, y1 - h // 3)], fill=(90, 70, 60))
        d.rectangle([x0 + w * 0.44, y0 + h * 0.3, x0 + w * 0.56, y1 - h // 3], fill=(60, 48, 42))
        for i in range(5):
            cx = x0 + w * (0.12 + i * 0.19)
            d.ellipse([cx - 4, y1 - 22, cx + 4, y1 - 10], fill=(240, 180, 60))
            d.polygon([(cx, y1 - 34), (cx - 5, y1 - 20), (cx + 5, y1 - 20)], fill=(250, 200, 80))
    elif kind == "chess":
        art_bg(d, box, (60, 50, 40))
        sq = w // 8
        for r in range(4):
            for c in range(8):
                col = (235, 225, 200) if (r + c) % 2 == 0 else (90, 60, 40)
                d.rectangle([x0 + c * sq, y0 + r * (h // 4), x0 + (c + 1) * sq, y0 + (r + 1) * (h // 4)], fill=col)
        d.ellipse([x0 + w * 0.42, y0 + h * 0.15, x0 + w * 0.58, y0 + h * 0.55], fill=(250, 250, 250), outline=(40, 40, 40), width=2)
        d.ellipse([x0 + w * 0.62, y0 + h * 0.45, x0 + w * 0.76, y0 + h * 0.8], fill=(30, 30, 30), outline=(200, 200, 200), width=2)
    elif kind == "gaza":
        art_bg(d, box, (200, 150, 110), (120, 95, 70))
        for i, bx in enumerate([x0 + 4, x0 + w * 0.3, x0 + w * 0.6]):
            d.rectangle([bx, y0 + h * 0.35 + i * 6, bx + w * 0.26, y1 - h // 3], fill=(150, 130, 105))
            d.rectangle([bx + 4, y0 + h * 0.4 + i * 6, bx + w * 0.26 - 4, y0 + h * 0.4 + i * 6 + 5], fill=(60, 50, 40))
        d.ellipse([x0 + w * 0.6, y0 + 2, x0 + w * 0.95, y0 + h * 0.45], fill=(120, 115, 110))
        d.ellipse([x0 + w * 0.5, y0 + h * 0.2, x0 + w * 0.8, y0 + h * 0.55], fill=(150, 145, 140))
    elif kind == "kyiv":
        art_bg(d, box, (90, 110, 150), (70, 75, 80))
        d.rectangle([x0 + w * 0.15, y0 + h * 0.4, x0 + w * 0.85, y1 - h // 3], fill=(170, 160, 140))
        d.polygon([(x0 + w * 0.1, y0 + h * 0.4), (x0 + w * 0.5, y0 + h * 0.15), (x0 + w * 0.9, y0 + h * 0.4)], fill=(120, 60, 50))
        for i in range(4):
            d.rectangle([x0 + w * (0.2 + i * 0.16), y0 + h * 0.55, x0 + w * (0.3 + i * 0.16), y0 + h * 0.7], fill=(240, 200, 90))
        d.line([x0 + w * 0.8, y0 + 2, x0 + w * 0.55, y0 + h * 0.35], fill=(250, 240, 200), width=3)
        d.ellipse([x0 + w * 0.5, y0 + h * 0.28, x0 + w * 0.62, y0 + h * 0.45], fill=(250, 200, 60))
    elif kind == "bogor":
        art_bg(d, box, (40, 70, 45), (30, 45, 30))
        d.polygon([(x0, y1), (x0 + w * 0.5, y0 + 4), (x1, y1)], fill=(25, 35, 25))
        d.rectangle([x0 + w * 0.42, y0 + h * 0.45, x0 + w * 0.58, y1], fill=(15, 20, 15))
        d.ellipse([x0 + w * 0.3, y0 + h * 0.55, x0 + w * 0.7, y0 + h * 0.95], fill=(70, 130, 180))
        d.line([x0 + w * 0.2, y0 + h * 0.3, x0 + w * 0.8, y0 + h * 0.3], fill=(180, 150, 90), width=3)
    elif kind == "nkorea":
        art_bg(d, box, (150, 60, 55), (80, 80, 85))
        d.rectangle([x0 + w * 0.12, y0 + h * 0.45, x0 + w * 0.5, y1 - h // 4], fill=(110, 110, 115))
        d.polygon([(x0 + w * 0.55, y1 - h // 4), (x0 + w * 0.62, y0 + h * 0.2), (x0 + w * 0.69, y1 - h // 4)], fill=(90, 90, 95))
        d.polygon([(x0 + w * 0.72, y1 - h // 4), (x0 + w * 0.79, y0 + h * 0.3), (x0 + w * 0.86, y1 - h // 4)], fill=(90, 90, 95))
        cx, cy = x0 + w * 0.82, y0 + h * 0.3
        d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], outline=(250, 220, 90), width=3)
        for a in (0, 60, 120):
            ang = math.radians(a)
            d.line([cx, cy, cx + 12 * math.cos(ang), cy + 12 * math.sin(ang)], fill=(250, 220, 90), width=2)
    elif kind == "ukmig":
        art_bg(d, box, (140, 170, 200), (90, 100, 110))
        d.rectangle([x0 + w * 0.42, y0 + h * 0.1, x0 + w * 0.58, y1 - h // 4], fill=(120, 100, 70))
        d.polygon([(x0 + w * 0.4, y0 + h * 0.1), (x0 + w * 0.5, y0 + 2), (x0 + w * 0.6, y0 + h * 0.1)], fill=(90, 75, 50))
        d.ellipse([x0 + w * 0.44, y0 + h * 0.18, x0 + w * 0.56, y0 + h * 0.38], fill=(250, 245, 220))
        d.line([x0 + w * 0.1, y0 + h * 0.8, x0 + w * 0.3, y0 + h * 0.6, x0 + w * 0.55, y0 + h * 0.7, x0 + w * 0.9, y0 + h * 0.4], fill=(176, 30, 36), width=3)
    elif kind == "bangkok":
        art_bg(d, box, (200, 170, 120), (100, 90, 70))
        for i in range(3):
            bx = x0 + w * (0.08 + i * 0.3)
            d.rectangle([bx, y0 + h * 0.45, bx + w * 0.24, y1 - h // 4], fill=(180, 180, 175), outline=(90, 90, 90), width=1)
            d.ellipse([bx, y0 + h * 0.38, bx + w * 0.24, y0 + h * 0.5], fill=(150, 150, 145))
        d.polygon([(x0 + w * 0.7, y0 + h * 0.45), (x0 + w * 0.78, y0 + h * 0.15), (x0 + w * 0.86, y0 + h * 0.45)], fill=(250, 140, 40))
        d.polygon([(x0 + w * 0.74, y0 + h * 0.45), (x0 + w * 0.78, y0 + h * 0.3), (x0 + w * 0.82, y0 + h * 0.45)], fill=(250, 210, 60))
    elif kind == "cologne":
        art_bg(d, box, (150, 170, 200), (110, 105, 95))
        for bx in (x0 + w * 0.18, x0 + w * 0.68):
            d.rectangle([bx, y0 + h * 0.35, bx + w * 0.12, y1 - h // 4], fill=(140, 130, 115))
            d.polygon([(bx, y0 + h * 0.35), (bx + w * 0.06, y0 + 2), (bx + w * 0.12, y0 + h * 0.35)], fill=(90, 80, 65))
        d.rectangle([x0 + w * 0.3, y0 + h * 0.55, x0 + w * 0.7, y1 - h // 4], fill=(160, 150, 135))
        d.ellipse([x0 + w * 0.45, y0 + h * 0.6, x0 + w * 0.55, y0 + h * 0.85], fill=(60, 60, 70))
    elif kind == "russia":
        art_bg(d, box, (160, 60, 55), (90, 80, 75))
        for i, bx in enumerate([x0 + w * 0.12, x0 + w * 0.38, x0 + w * 0.64]):
            d.rectangle([bx, y0 + h * 0.5, bx + w * 0.2, y1 - h // 4], fill=(200, 180, 150))
            d.ellipse([bx - 2, y0 + h * 0.32, bx + w * 0.2 + 2, y0 + h * 0.55], fill=(196, 154, 46))
        d.line([x0 + w * 0.1, y0 + h * 0.75, x0 + w * 0.35, y0 + h * 0.55, x0 + w * 0.6, y0 + h * 0.65, x0 + w * 0.9, y0 + h * 0.35], fill=(250, 240, 220), width=3)
    elif kind == "hormuz":
        art_bg(d, box, (60, 80, 110), (30, 60, 90))
        d.rectangle([x0 + w * 0.1, y0 + h * 0.5, x0 + w * 0.9, y0 + h * 0.68], fill=(40, 40, 45))
        d.rectangle([x0 + w * 0.35, y0 + h * 0.3, x0 + w * 0.65, y0 + h * 0.5], fill=(60, 60, 65))
        d.polygon([(x0 + w * 0.7, y0 + h * 0.3), (x0 + w * 0.76, y0 + h * 0.05), (x0 + w * 0.82, y0 + h * 0.3)], fill=(250, 140, 40))
        d.polygon([(x0 + w * 0.72, y0 + h * 0.3), (x0 + w * 0.76, y0 + h * 0.18), (x0 + w * 0.8, y0 + h * 0.3)], fill=(250, 210, 60))
        d.ellipse([x0 + w * 0.2, y0 + h * 0.72, x0 + w * 0.3, y0 + h * 0.82], fill=(90, 130, 170))
        d.ellipse([x0 + w * 0.45, y0 + h * 0.1, x0 + w * 0.55, y0 + h * 0.22], fill=(30, 30, 30))
        for dx, dy in ((0, 0), (6, 5), (-6, 5)):
            d.line([x0 + w * 0.5 + dx - 4, y0 + h * 0.16 + dy, x0 + w * 0.5 + dx + 4, y0 + h * 0.16 + dy], fill=(30, 30, 30), width=2)
    elif kind == "saudi":
        art_bg(d, box, (220, 180, 120), (190, 150, 90))
        d.polygon([(x0, y1 - h // 3), (x0 + w * 0.4, y0 + h * 0.45), (x0 + w * 0.8, y1 - h // 3)], fill=(200, 165, 100))
        d.polygon([(x0 + w * 0.5, y1 - h // 3), (x0 + w * 0.85, y0 + h * 0.35), (x1, y1 - h // 3)], fill=(185, 150, 88))
        d.ellipse([x0 + w * 0.78, y0 + 4, x0 + w * 0.95, y0 + h * 0.3], fill=(250, 220, 130))
        d.polygon([(x0 + w * 0.2, y0 + h * 0.25), (x0 + w * 0.35, y0 + h * 0.2), (x0 + w * 0.3, y0 + h * 0.32)], fill=(70, 75, 80))
        d.line([x0 + w * 0.2, y0 + h * 0.25, x0 + w * 0.1, y0 + h * 0.35], fill=(120, 120, 120), width=2)
    badge(d, box, n)

# ---------- layout + render ----------
TITLE_SIZE = 58
STRIP_Y = (112, 172); UTC_Y = (206, 236); HERO_Y = (242, 452)
CARD_ROWS = [(458, 563), (569, 674)]; MAP_Y = (680, 940); ALSO_X = 576
DC_Y = (946, 984)

def render():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    # top rule + kicker
    d.rectangle([0, 0, W, 4], fill=NAVY)
    d.rectangle([0, H - 4, W, H], fill=NAVY)
    kick = "T H E   W O R L D   I N   O N E   D A Y"
    kf = SANS_B(13)
    d.text(((W - d.textlength(kick, font=kf)) / 2, 12), kick, font=kf, fill=NAVY)
    # giant serif date title — largest text on the page
    tf = SERIF_B(TITLE_SIZE)
    part1, part2 = "Thursday ", "26 November 2026"
    w1 = d.textlength(part1, font=tf); w2 = d.textlength(part2, font=tf)
    tx = (W - w1 - w2) / 2
    d.text((tx, 32), part1, font=tf, fill=NAVY)
    d.text((tx + w1, 32), part2, font=tf, fill=RED)
    track("title", "Thursday 26 November 2026", (tx, 32, tx + w1 + w2, 32 + TITLE_SIZE))
    sf = SANS(10)
    sub = "37 STORIES FROM SEVEN REGIONS  —  ALL IN ONE DAY"
    d.text(((W - d.textlength(sub, font=sf)) / 2, 96), sub, font=sf, fill=GREY)
    # strip of 6 big numbers
    cell_w = (W - 16) / 6
    nf, lf = SANS_B(34), SANS(9)
    for i, (num, lab) in enumerate(STRIP6):
        cx = 8 + i * cell_w
        d.text((cx + (cell_w - d.textlength(num, font=nf)) / 2, 114), num, font=nf, fill=NAVY)
        d.text((cx + (cell_w - d.textlength(lab, font=lf)) / 2, 152), lab, font=lf, fill=GREY)
        track("strip", num, (cx, 114, cx + cell_w, 168))
        if i:
            d.line([cx, 116, cx, 166], fill=LINE, width=1)
    d.line([8, 172, W - 8, 172], fill=NAVY, width=2)
    # region bar — coloured chips with counts
    rf = SANS_B(10)
    rx = 8
    ry = 178
    for name, cnt, col in REGIONS:
        t = "%s %d" % (name, cnt)
        tw = d.textlength(t, font=rf) + 16
        d.rectangle([rx, ry, rx + tw, ry + 22], fill=col)
        d.text((rx + 8, ry + 5), t, font=rf, fill=(255, 255, 255))
        rx += tw + 6
    track("regions", "EUROPE 11 MIDDLE EAST 10 ASIA 7 N. AMERICA 5 OCEANIA 2 AFRICA 1 S. AMERICA 1", (8, ry, rx, ry + 22))
    # THE DAY IN UTC strip — all 7 items must fit fully (b205 truncation bug)
    uy0, uy1 = UTC_Y
    d.rectangle([8, uy0, W - 8, uy1], fill=(238, 226, 196), outline=NAVY, width=1)
    uf, ul = SANS_B(11), SANS(9)
    lab = "THE DAY IN UTC"
    lw = d.textlength(lab, font=uf) + 16
    d.rectangle([8, uy0, 8 + lw, uy1], fill=NAVY)
    d.text((16, uy0 + 7), lab, font=uf, fill=(255, 255, 255))
    avail = (W - 16) - lw
    cw = avail / len(UTC_STRIP)
    for i, (tm, what) in enumerate(UTC_STRIP):
        cx = 8 + lw + i * cw
        t = tm + "  " + what
        assert d.textlength(t, font=ul) <= cw - 6, "UTC item too wide: %s" % t
        d.text((cx + 3, uy0 + 3), tm, font=uf, fill=RED)
        d.text((cx + 3 + d.textlength(tm + "  ", font=uf), uy0 + 4), what, font=ul, fill=NAVY)
        track("utc", t, (cx, uy0, cx + cw, uy1))
    # heroes — 3 equal columns, art on top
    hy0, hy1 = HERO_Y
    hw = 328
    for i, hro in enumerate(HEROES):
        hx = 8 + i * (hw + 8)
        d.rectangle([hx, hy0, hx + hw, hy1], outline=NAVY, width=1)
        art = (hx + 1, hy0 + 1, hx + hw - 1, hy0 + 85)
        draw_art(d, art, hro["art"], hro["n"])
        track("heroart", hro["art"], art)
        y = hy0 + 90
        kf2 = SANS_B(9)
        d.text((hx + 8, y), hro["region"] + "  [" + hro["badge"] + "]", font=kf2, fill=RED)
        y += 14
        hf = SERIF_B(15)
        for ln in wrap(d, hro["head"], hf, hw - 16):
            d.text((hx + 8, y), ln, font=hf, fill=NAVY); y += 17
        df = SANS(10)
        for ln in wrap(d, hro["deck"], df, hw - 16):
            d.text((hx + 8, y), ln, font=df, fill=INK); y += 12
        y += 2
        wf = SANS(9)
        for ln in wrap(d, hro["why"], wf, hw - 16):
            d.text((hx + 8, y), ln, font=wf, fill=GREY); y += 11
        d.text((hx + 8, hy1 - 14), "Source: " + hro["src"], font=SANS(8), fill=GREY)
        track("hero", hro["head"], (hx, hy0, hx + hw, hy1))
        track("herosrc", hro["src"], (hx, hy1 - 14, hx + hw, hy1))
    # cards — 10, two rows of five; art >= 40% of card height
    card_art_frac = []
    for ri, (cy0, cy1) in enumerate(CARD_ROWS):
        for ci in range(5):
            c = CARDS[ri * 5 + ci]
            cx = 8 + ci * 203
            cw2 = 197
            d.rectangle([cx, cy0, cx + cw2, cy1], outline=NAVY, width=1)
            ah = 44
            art = (cx + 1, cy0 + 1, cx + cw2 - 1, cy0 + 1 + ah)
            draw_art(d, art, c["art"], c["n"])
            card_art_frac.append((c["n"], ah, cy1 - cy0))
            track("cardart", c["art"], art)
            y = cy0 + 1 + ah + 3
            hf = SANS_B(11)
            for ln in wrap(d, c["head"], hf, cw2 - 10)[:2]:
                d.text((cx + 5, y), ln, font=hf, fill=NAVY); y += 12
            df = SANS(8) if c["n"] == 12 else SANS(9)
            max_deck = 4 if c["n"] == 12 else 2
            dlh = 9 if c["n"] == 12 else 10
            for ln in wrap(d, c["deck"], df, cw2 - 10)[:max_deck]:
                d.text((cx + 5, y), ln, font=df, fill=INK); y += dlh
            d.text((cx + 5, cy1 - 10), "[%s] Source: %s" % (c["badge"], c["src"]), font=SANS(8), fill=GREY)
            track("card", c["head"], (cx, cy0, cx + cw2, cy1))
            track("cardsrc", c["src"], (cx, cy1 - 12, cx + cw2, cy1))
    # map panel (left) + ALSO (right)
    my0, my1 = MAP_Y
    mx0, mx1 = 8, 568
    d.rectangle([mx0, my0, mx1, my1], outline=NAVY, width=1)
    mf = SANS_B(11)
    d.text((mx0 + 8, my0 + 5), "THE WORLD — WHERE IT HAPPENED", font=mf, fill=NAVY)
    mapx0, mapy0, mapx1, mapy1 = mx0 + 6, my0 + 24, mx1 - 6, my1 - 30
    d.rectangle([mapx0, mapy0, mapx1, mapy1], fill=SEA)
    mw, mh = mapx1 - mapx0, mapy1 - mapy0
    lon2x = lambda lo: mapx0 + (lo + 180) / 360.0 * mw
    lat2y = lambda la: mapy0 + (84 - la) / 142.0 * mh
    for poly in LAND:
        pts = [(lon2x(lo), lat2y(la)) for lo, la in poly]
        d.polygon(pts, fill=TAN)
    step = 4
    gx, gy = mapx0, mapy0
    while gy < mapy1:
        gx = mapx0
        while gx < mapx1:
            lo = (gx - mapx0) / mw * 360.0 - 180
            la = 84 - (gy - mapy0) / mh * 142.0
            if on_land(lo, la):
                d.ellipse([gx - 1, gy - 1, gx + 1, gy + 1], fill=TAN_D)
            gx += step
        gy += step
    pin_xy = {}
    for n, city, lo, la in PINS:
        px, py = lon2x(lo), lat2y(la)
        pin_xy[n] = (px, py)
        r = 4
        d.ellipse([px - r, py - r, px + r, py + r], fill=RED, outline=(255, 255, 255), width=1)
        f7 = SANS_B(7)
        t = str(n)
        d.text((px - d.textlength(t, font=f7) / 2, py - 4), t, font=f7, fill=(255, 255, 255))
        track("pin", "%d %s" % (n, city), (px - r, py - r, px + r, py + r))
    leg = "PINS: " + "  ·  ".join("%d %s" % (n, c) for n, c, _, _ in PINS)
    d.text((mx0 + 8, my1 - 24), leg, font=SANS(8), fill=NAVY)
    track("maplegend", leg, (mx0 + 8, my1 - 24, mx1 - 8, my1 - 8))
    # ALSO — 24 items, one line each
    ax = ALSO_X
    d.text((ax, my0 + 5), "ALSO IN THE WORLD — 24 MORE STORIES", font=mf, fill=NAVY)
    d.line([ax, my0 + 22, W - 8, my0 + 22], fill=NAVY, width=1)
    af = SANS(9)
    ay = my0 + 28
    for n, bdg, txt in ALSO:
        t = "%d [%s] %s" % (n, bdg, txt)
        assert d.textlength(t, font=af) <= (W - 8 - ax), "ALSO too wide: %s" % t
        d.text((ax, ay), t, font=af, fill=INK)
        track("also", t, (ax, ay, W - 8, ay + 10))
        ay += 10
    # DATE CHECK — red-bordered box
    dy0, dy1 = DC_Y
    d.rectangle([8, dy0, W - 8, dy1], outline=RED, width=2)
    dcf = SANS_B(10)
    title = "DATE CHECK — LEFT OUT ON PURPOSE:"
    d.text((14, dy0 + 4), title, font=dcf, fill=RED)
    tx0 = 14 + d.textlength(title, font=dcf) + 8
    itemf = SANS(9)
    line1, line2 = [], []
    cur_w = 0
    for name, dt in DATECHECK:
        t = "%s — %s" % (name, dt)
        wdt = d.textlength(t + "   ·   ", font=itemf)
        if tx0 + cur_w + wdt <= W - 16 and len(line1) < 4:
            line1.append(t); cur_w += wdt
        else:
            line2.append(t)
    y = dy0 + 4
    x = tx0
    for t in line1:
        d.text((x, y), t, font=itemf, fill=INK)
        track("datecheck", t, (x, y, x + d.textlength(t, font=itemf), y + 11))
        x += d.textlength(t + "   ·   ", font=itemf)
    y = dy0 + 21
    x = 14
    for t in line2:
        d.text((x, y), t, font=itemf, fill=INK)
        track("datecheck", t, (x, y, x + d.textlength(t, font=itemf), y + 11))
        x += d.textlength(t + "   ·   ", font=itemf)
    # HOW SURE legend + footer
    hy = 990
    hs = "HOW SURE:  [C] CONFIRMED = 2+ outlets  ·  [R] REPORTED = 1 outlet  ·  [CL] CLAIM = one side, unverified  ·  OFFICIAL = authority statement"
    d.text((8, hy), hs, font=SANS(9), fill=NAVY)
    track("howsure", hs, (8, hy, 8 + d.textlength(hs, font=SANS(9)), hy + 11))
    ft = "Sources: Reuters · AP · AFP · CNN · BBC · ONS · KCNA · FCC · Tasnim  —  Thursday 26 November 2026 · THE WORLD IN ONE DAY"
    ff = SANS(8)
    d.text(((W - d.textlength(ft, font=ff)) / 2, hy + 14), ft, font=ff, fill=GREY)
    return img, card_art_frac, pin_xy, (mapx0, mapy0, mapx1, mapy1)

# ---------- asserts + main ----------
def run_asserts(img, card_art_frac, pin_xy, mapbox):
    kinds = {}
    for k, t, b in RENDERED:
        kinds.setdefault(k, []).append((t, b))
    assert len(kinds.get("hero", [])) == 3, kinds.keys()
    assert len(kinds.get("card", [])) == 10
    assert len(kinds.get("also", [])) == 24
    assert len(kinds.get("datecheck", [])) == 7
    assert len(kinds.get("utc", [])) == 7
    assert len(kinds.get("strip", [])) == 6
    assert len(kinds.get("cardsrc", [])) == 10
    assert len(kinds.get("herosrc", [])) == 3
    assert len(kinds.get("howsure", [])) == 1
    nums = [h["n"] for h in HEROES] + [c["n"] for c in CARDS] + [a[0] for a in ALSO]
    assert sorted(nums) == list(range(1, 38)), nums
    for k, t, (x0, y0, x1, y1) in RENDERED:
        assert 0 <= x0 and x1 <= W and 0 <= y0 and y1 <= H, (k, t, (x0, y0, x1, y1))
    assert TITLE_SIZE == 58 and max(MAX_FONT) == 58, sorted(set(MAX_FONT))
    strip_txt = [t for t, _ in kinds["strip"]]
    for num, _ in STRIP6:
        assert num in strip_txt, num
    for n, ah, ch in card_art_frac:
        assert ah >= 0.40 * ch, (n, ah, ch)
    px = img.load()
    mx0, my0, mx1, my1 = mapbox
    green = tot = 0
    for yy in range(my0, my1, 3):
        for xx in range(mx0, mx1, 3):
            r, g, b = px[xx, yy]
            tot += 1
            if g > r + 20 and g > b + 20:
                green += 1
    assert green / tot < 0.02, green / tot
    r, g, b = px[10, 947]
    assert r > 150 and g < 80 and b < 80, (r, g, b)
    all_text = " ".join(t for _, t, _ in RENDERED)
    for bad in ("10things", "WORLD NOW", "08:04", "09:35", "Tuesday", "Wednesday"):
        assert bad not in all_text, bad
    assert "down 8% in a month" not in all_text
    for c in CARDS:
        blob = c["head"] + " " + c["deck"]
        for bad in ("Case 4000", "bribery", "10things", "WORLD NOW"):
            assert bad not in blob, (c["n"], bad)
    hormuz = CARDS[8]
    assert hormuz["deck"] == ("IRGC claims two tankers hit sea mines in the Strait; "
                               "a 2M-barrel supertanker among them. Claim unverified.")
    for bad in ("Khasab", "UKMTO", "Dubai"):
        assert bad not in hormuz["deck"], bad
    gold = [t for t, _ in kinds["also"] if "Gold falls" in t]
    assert len(gold) == 1 and "down 0.2% on Thursday" in gold[0], gold
    for n, bdg, txt in ALSO:
        if 24 <= n <= 35:
            assert "25 Nov" in txt, (n, txt)
    for n, city, lo, la in PINS:
        assert on_land(lo, la), (n, city, lo, la)
    items = list(pin_xy.items())
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            (x1, y1), (x2, y2) = items[i][1], items[j][1]
            dist = math.hypot(x1 - x2, y1 - y2)
            assert dist >= 10, (items[i][0], items[j][0], round(dist, 1))
    leg = kinds["maplegend"][0][0]
    for n, _, _, _ in PINS:
        assert (" %d " % n) in leg or leg.startswith("PINS: %d " % n), n
    assert [t for t, _ in kinds["utc"]] == [tm + "  " + w for tm, w in UTC_STRIP]
    # no silent truncation: every deck/headline/why must fit its allotted lines
    dd = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    for hro in HEROES:
        assert len(wrap(dd, hro["head"], SERIF_B(15), 312)) <= 2, hro["n"]
        assert len(wrap(dd, hro["deck"], SANS(10), 312)) <= 2, hro["n"]
        assert len(wrap(dd, hro["why"], SANS(9), 312)) <= 2, hro["n"]
    for c in CARDS:
        assert len(wrap(dd, c["head"], SANS_B(11), 187)) <= 2, c["n"]
        assert len(wrap(dd, c["deck"], SANS(8) if c["n"] == 12 else SANS(9), 187)) <= (4 if c["n"] == 12 else 2), c["n"]
    print("ALL ASSERTS PASS: 37 stories (3 hero + 10 cards + 24 also), 7 utc, 7 datecheck, 10 pins")

def main():
    import hashlib
    img, caf, pxy, mbox = render()
    img.save(OUT, optimize=True)
    run_asserts(img, caf, pxy, mbox)
    h1 = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    RENDERED.clear()
    img2, _, _, _ = render()
    img2.save("/tmp/b212-entry2.png", optimize=True)
    h2 = hashlib.sha256(open("/tmp/b212-entry2.png", "rb").read()).hexdigest()
    assert h1 == h2, "non-deterministic render: %s vs %s" % (h1, h2)
    size = os.path.getsize(OUT)
    assert size < 1024 * 1024, size
    print("entry.png %dx%d %d bytes sha256=%s deterministic OK" % (W, H, size, h1))

if __name__ == "__main__":
    main()
