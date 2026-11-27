# draw.py - builds entry.png for news-image-20261126 (v18).
# Dense broadsheet: every story carries context, a pinned world map, and an
# explicit DATE CHECK box fencing out other days' news. 41 stories, all broke
# or developed on Thursday 26 November 2026, from the verified set.
from PIL import Image, ImageDraw, ImageFont
import math

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIFB = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIFI = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"

W = H = 1024
BG = (247, 242, 231)
INK = (26, 24, 20)
RED = (178, 34, 28)
BLUE = (30, 70, 140)
GREY = (110, 104, 92)
DETAIL = (62, 58, 50)
BOXLINE = (120, 112, 96)
DOT = (168, 158, 138)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

def F(path, size):
    return ImageFont.truetype(path, size)

def tw(s, font):
    return d.textlength(s, font=font)

def text(x, y, s, font, color=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=color, anchor=anchor)

def fit(s, path, size, maxw, minsize=9):
    while size > minsize and tw(s, F(path, size)) > maxw:
        size -= 1
    return F(path, size)

def wrap(s, font, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(t, font) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def rule(y, x0=16, x1=1008, color=INK, width=2):
    d.line([(x0, y), (x1, y)], fill=color, width=width)

def chip(x_right, y, label, color):
    fnt = F(SERIFB, 10)
    w = tw(label, fnt) + 10
    d.rectangle([x_right - w, y, x_right, y + 15], outline=color, width=1)
    text(x_right - w + 5, y + 2, label, fnt, color)
    return w

def badge(x, y, n, r=13):
    d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=RED)
    text(x + r, y + r - 8, str(n), F(SERIFB, 13 if n < 10 else 11), (255, 252, 244), anchor="ma")

REGIONS = {"NA": (178, 34, 28), "SA": (216, 110, 40), "EU": (30, 70, 140),
           "AF": (198, 128, 30), "ME": (122, 62, 152), "AS": (30, 110, 60), "OC": (18, 128, 138)}

# ---------- Masthead ----------
rule(12, width=3)
text(512, 18, "THE WORLD ON THURSDAY", fit("THE WORLD ON THURSDAY", SERIFB, 46, 980), INK, anchor="ma")
rule(70, width=3)
text(512, 76, "THURSDAY 26 NOVEMBER 2026 - EVERY STORY BELOW BROKE OR DEVELOPED TODAY", F(SERIFB, 14), INK, anchor="ma")
sf = "Tariff shock rolls into Asia, India keeps two anniversaries on one date, and a storm threatens New York's 100th Thanksgiving parade."
for i, ln in enumerate(wrap(sf, F(SERIFI, 13), 950)):
    text(512, 96 + i * 16, ln, F(SERIFI, 13), DETAIL, anchor="ma")

# ---------- Stat strip ----------
SY = 120
boxes = [("41", "STORIES"), ("7", "REGIONS"), ("6", "AGENCIES")]
for i, (num, lab) in enumerate(boxes):
    bx = 16 + i * 333
    d.rectangle([bx, SY, bx + 325, SY + 28], outline=BOXLINE, width=1)
    text(bx + 12, SY + 4, num, F(SERIFB, 20), RED)
    text(bx + 12 + tw(num, F(SERIFB, 20)) + 7, SY + 8, lab, F(SERIFB, 13), INK)
seg = [("NA", 5), ("SA", 3), ("EU", 9), ("AF", 4), ("ME", 3), ("AS", 16), ("OC", 1)]
sx = 16
for reg, n in seg:
    wseg = 992 * n / 41
    d.rectangle([sx, SY + 34, sx + wseg, SY + 43], fill=REGIONS[reg])
    sx += wseg
tally = "N. AMERICA 5 - S. AMERICA 3 - EUROPE 9 - AFRICA 4 - MIDDLE EAST 3 - ASIA 16 - OCEANIA 1 = 41 STORIES"
text(512, SY + 47, tally, F(SERIF, 11), GREY, anchor="ma")

# ---------- World map (silhouette, pinned) ----------
MY = 398
def map_xy(lon, lat):
    return 16 + (lon + 130) * (620 / 285), MY + (78 - lat) * (160 / 120)

CONTINENTS = [
    [(-165,68),(-140,70),(-125,71),(-110,68),(-95,69),(-85,66),(-80,62),(-76,58),(-65,60),(-55,52),(-65,45),(-70,42),(-74,39),(-76,35),(-80,32),(-80,26),(-84,30),(-89,29),(-94,29),(-97,26),(-97,22),(-94,18),(-90,14),(-83,9),(-79,9),(-86,13),(-92,15),(-97,16),(-105,20),(-110,23),(-114,28),(-117,33),(-122,37),(-124,46),(-130,55),(-150,60),(-165,60)],
    [(-45,60),(-30,68),(-22,70),(-20,76),(-30,80),(-50,78),(-58,70),(-55,64)],
    [(-79,9),(-72,11),(-64,10),(-55,6),(-50,0),(-44,-3),(-35,-8),(-39,-13),(-40,-20),(-48,-26),(-52,-33),(-58,-39),(-62,-41),(-65,-45),(-67,-50),(-68,-54),(-71,-54),(-73,-46),(-73,-37),(-71,-30),(-70,-20),(-75,-15),(-79,-8),(-81,-4),(-80,1),(-77,4)],
    [(-9,43),(-9,48),(-2,49),(0,51),(3,53),(8,55),(8,57),(12,58),(18,59),(21,60),(24,64),(28,66),(31,70),(45,68),(60,69),(75,72),(90,75),(110,74),(140,72),(170,66),(178,65),(170,60),(160,55),(155,50),(142,50),(140,40),(135,35),(129,33),(122,30),(120,25),(110,20),(108,12),(105,8),(103,2),(100,6),(97,10),(92,15),(89,22),(86,20),(80,13),(77,8),(73,16),(72,20),(68,23),(61,25),(57,26),(52,26),(50,29),(48,30),(44,29),(43,33),(40,31),(36,36),(33,36),(30,36),(27,37),(23,36),(19,40),(15,38),(12,44),(10,44),(7,44),(3,43),(0,39),(-2,37),(-6,36),(-9,37),(-9,43)],
    [(-6,35),(0,36),(10,37),(20,32),(30,31),(32,31),(35,28),(38,22),(40,15),(43,12),(48,11),(51,12),(44,5),(40,-5),(40,-15),(38,-22),(35,-28),(30,-32),(25,-34),(19,-34),(17,-30),(15,-22),(13,-15),(12,-10),(13,-5),(9,0),(9,4),(-2,5),(-8,5),(-13,8),(-17,12),(-17,15),(-16,20),(-15,25),(-13,28),(-9,31),(-6,35)],
    [(95,5),(100,0),(105,-5),(106,-6),(100,2),(96,5)],
    [(109,1),(113,4),(117,6),(119,2),(116,-2),(112,-3),(109,-1)],
    [(131,-1),(136,-2),(141,-3),(146,-6),(150,-9),(147,-9),(142,-8),(136,-4),(131,-3)],
    [(105,-6),(110,-7),(114,-8),(114,-9),(106,-8)],
    [(130,31),(133,34),(137,35),(140,36),(141,40),(142,44),(144,44),(142,42),(140,38),(138,35),(135,34),(131,32)],
    [(-5,50),(-3,53),(-5,55),(-3,57),(-2,58),(-1,57),(0,54),(1,52),(-2,51),(-5,50)],
    [(113,-22),(114,-28),(115,-33),(118,-35),(124,-33),(129,-32),(132,-32),(135,-35),(137,-35),(139,-37),(140,-38),(145,-38),(147,-39),(150,-37),(153,-30),(153,-25),(151,-24),(146,-19),(142,-15),(142,-11),(140,-12),(136,-12),(135,-15),(132,-11),(130,-13),(126,-14),(122,-17),(118,-20),(113,-22)],
    [(167,-45),(170,-43),(172,-41),(174,-39),(176,-37),(174,-37),(172,-40),(169,-46),(167,-45)],
]
LAND = (233, 224, 200)
for poly in CONTINENTS:
    d.polygon([map_xy(lon, lat) for lon, lat in poly], fill=LAND, outline=(150, 140, 115))
PINS = [(1, -74, 41), (2, 77, 29), (3, 6, 46), (4, 139, 36), (5, 45, 48), (6, 105, 35),
        (7, 148, 64), (8, 116, 40), (9, 31, 49), (10, 0, 52), (11, -48, -16), (12, -67, 11), (13, 34, 31)]
for n, lon, lat in PINS:
    x, y = map_xy(lon, lat)
    d.ellipse([x - 6, y - 6, x + 8, y + 8], fill=RED)
    text(x + 1, y - 5, str(n), F(SERIFB, 9 if n < 10 else 8), (255, 252, 244), anchor="ma")
text(652, MY - 2, "WHERE THE STORIES ARE", F(SERIFB, 13), RED)
maplines = [
    "Pins 1-13 mark the leads and tiles:",
    "1 New York - 2 New Delhi - 3 Geneva",
    "4 Tokyo markets - 5 Ukraine front -",
    "6 Tiangong over China - 7 Mercury",
    "pass - 8 Beijing-US trade - 9 Ukraine",
    "energy - 10 London - 11 Brasilia -",
    "12 Caracas - 13 Gaza. Briefs: 7 regions.",
]
for i, ln in enumerate(maplines):
    text(652, MY + 20 + i * 15, ln, F(SERIF, 11), DETAIL)
rule(MY + 172, width=1)

# ---------- Leads ----------
LY = 186
LW = 325
LX = [16, 349, 682]
SH = 80

def scene_parade(x):
    y0, y1 = LY, LY + SH
    d.rectangle([x, y0, x + LW, y1], fill=(38, 48, 74), outline=INK, width=2)
    for bx, bw, bh in [(4, 34, 46), (44, 26, 64), (76, 30, 40), (238, 28, 56), (272, 24, 42), (300, 21, 52)]:
        d.rectangle([x + bx, y1 - bh, x + bx + bw, y1], fill=(16, 20, 34))
        for wy in range(y1 - bh + 5, y1 - 5, 11):
            for wx in range(x + bx + 4, x + bx + bw - 3, 9):
                d.rectangle([wx, wy, wx + 3, wy + 4], fill=(250, 220, 130))
    d.ellipse([x + 128, y0 + 10, x + 198, y0 + 60], fill=(238, 234, 220), outline=INK, width=2)
    d.ellipse([x + 154, y0 + 26, x + 163, y0 + 35], fill=INK)
    d.ellipse([x + 167, y0 + 26, x + 176, y0 + 35], fill=INK)
    d.polygon([(x + 160, y0 + 42), (x + 171, y0 + 42), (x + 165, y0 + 49)], fill=RED)
    for ly_ in (16, 30, 44):
        d.line([(x + 206, y0 + ly_), (x + 252, y0 + ly_ - 5)], fill=(170, 190, 220), width=3)
    d.rectangle([x, y1 - 19, x + 128, y1], fill=RED)
    text(x + 7, y1 - 15, "WINDS RISING", F(SERIFB, 12), (255, 252, 244))

def scene_india(x):
    y0, y1 = LY, LY + SH
    d.rectangle([x, y0, x + LW, y1], fill=(250, 240, 220), outline=INK, width=2)
    d.rectangle([x, y0, x + LW, y0 + 28], fill=(232, 140, 50))
    d.rectangle([x, y0 + 56, x + LW, y1], fill=(40, 110, 62))
    d.ellipse([x + 148, y0 + 31, x + 176, y0 + 53], outline=BLUE, width=3)
    for r in range(2):
        for i in range(9):
            cx = x + 16 + i * 34 + (r % 2) * 10
            cy = y0 + 60 + r * 10
            d.rectangle([cx + 3, cy, cx + 6, cy + 8], fill=(250, 246, 230))
            d.polygon([(cx + 4.5, cy - 3), (cx + 2, cy + 1), (cx + 7, cy + 1)], fill=(250, 180, 60))

def scene_chess(x):
    y0, y1 = LY, LY + SH
    d.rectangle([x, y0, x + LW, y1], fill=(34, 52, 40), outline=INK, width=2)
    sq = 11
    for r in range(6):
        for c in range(6):
            if (r + c) % 2 == 0:
                d.rectangle([x + 12 + c * sq, y0 + 10 + r * sq, x + 12 + (c + 1) * sq, y0 + 10 + (r + 1) * sq], fill=(232, 226, 204))
    d.rectangle([x + 112, y0 + 16, x + 182, y0 + 54], fill=(240, 238, 230), outline=INK, width=2)
    text(x + 147, y0 + 23, "1:32", F(SERIFB, 22), INK, anchor="ma")
    d.rectangle([x + 196, y0 + 16, x + 266, y0 + 54], fill=(240, 238, 230), outline=INK, width=2)
    text(x + 231, y0 + 23, "1:32", F(SERIFB, 22), RED, anchor="ma")
    d.rectangle([x + 196, y0 + 60, x + 266, y0 + 76], fill=RED)
    text(x + 231, y0 + 63, "GAME 3", F(SERIFB, 12), (255, 252, 244), anchor="ma")
    text(x + 112, y0 + 62, "GENEVA", F(SERIFB, 12), (240, 238, 230))

def lead(i, headline, context, source, badge_label, scene):
    x = LX[i]
    scene(x)
    badge(x + 7, LY + 7, i + 1)
    yy = LY + SH + 6
    for ln in wrap(headline, F(SERIFB, 20), LW - 4):
        text(x, yy, ln, F(SERIFB, 20), INK)
        yy += 24
    for ln in wrap(context, F(SERIF, 13), LW - 4):
        text(x, yy + 1, ln, F(SERIF, 13), DETAIL)
        yy += 17
    text(x, 380, "SOURCE: " + source, F(SERIF, 11), GREY)
    chip(x + LW, 378, badge_label, RED if badge_label == "CLAIM" else BLUE)

lead(0, "Storm winds threaten Macy's 100th parade",
     "A nor'easter brings gusts to New York as the parade steps off; a high-wind warning follows in the afternoon.",
     "REUTERS", "OFFICIAL", scene_parade)
lead(1, "India marks Constitution Day in New Delhi",
     "President Murmu leads Samvidhan Divas for the 1949 adoption; Mumbai marks 18 years since 26/11.",
     "ANI", "OFFICIAL", scene_india)
lead(2, "Gukesh meets Sindarov in Game 3 in Geneva",
     "The world title match is level after two draws; Game 3 is played today with Sindarov holding the white pieces.",
     "REUTERS", "OFFICIAL", scene_chess)
rule(390, width=1)

# ---------- Tiles (stories 4-13, each with context) ----------
TY = 578
TW_ = 193
TH = 108

def tile_scene(kind, x, y, w):
    h = 34
    if kind == "chart":
        d.rectangle([x, y, x + w, y + h], fill=(243, 226, 206), outline=INK, width=1)
        pts = [(x + 6, y + 10), (x + 50, y + 6), (x + 94, y + 15), (x + 138, y + 11), (x + 168, y + 24), (x + w - 8, y + 30)]
        d.line(pts, fill=RED, width=4, joint="curve")
    elif kind == "candles":
        d.rectangle([x, y, x + w, y + h], fill=(52, 58, 48), outline=INK, width=1)
        for r in range(2):
            for i in range(7):
                cx = x + 12 + i * 25 + (r % 2) * 8
                cy = y + 6 + r * 15
                d.rectangle([cx + 3, cy, cx + 6, cy + 11], fill=(238, 234, 220))
                d.polygon([(cx + 4.5, cy - 3), (cx + 2, cy + 2), (cx + 7, cy + 2)], fill=(250, 180, 60))
    elif kind == "orbit":
        d.rectangle([x, y, x + w, y + h], fill=(24, 28, 52), outline=INK, width=1)
        d.ellipse([x + w - 56, y + 5, x + w - 14, y + 33], fill=(168, 164, 158), outline=(90, 88, 84), width=1)
        d.arc([x + 18, y - 4, x + w - 28, y + h + 6], start=200, end=330, fill=(250, 205, 60), width=3)
        d.rectangle([x + 16, y + 15, x + 34, y + 22], fill=(200, 204, 214))
    elif kind == "bolt":
        d.rectangle([x, y, x + w, y + h], fill=(44, 52, 68), outline=INK, width=1)
        d.polygon([(x + w // 2 + 7, y + 3), (x + w // 2 - 7, y + 21), (x + w // 2 + 1, y + 21), (x + w // 2 - 3, y + 35), (x + w // 2 + 14, y + 17), (x + w // 2 + 5, y + 17)], fill=(250, 205, 60))
    elif kind == "env":
        d.rectangle([x, y, x + w, y + h], fill=(240, 236, 224), outline=INK, width=1)
        d.rectangle([x + 30, y + 6, x + w - 30, y + 32], outline=INK, width=2)
        d.line([(x + 30, y + 6), (x + w // 2, y + 20), (x + w - 30, y + 6)], fill=INK, width=2)
        d.ellipse([x + w - 50, y + 21, x + w - 39, y + 32], fill=RED)
    elif kind == "drop":
        d.rectangle([x, y, x + w, y + h], fill=(190, 214, 232), outline=INK, width=1)
        d.polygon([(x + 38, y + 32), (x + 54, y + 5), (x + 70, y + 32)], outline=INK, width=3)
        d.polygon([(x + w - 56, y + 9), (x + w - 49, y + 21), (x + w - 50, y + 27), (x + w - 40, y + 27), (x + w - 38, y + 21)], fill=(250, 205, 60))
    elif kind == "bank":
        d.rectangle([x, y, x + w, y + h], fill=(190, 214, 232), outline=INK, width=1)
        d.polygon([(x + w // 2, y + 3), (x + 30, y + 13), (x + w - 30, y + 13)], fill=(240, 238, 230), outline=INK, width=1)
        for i in range(4):
            d.rectangle([x + 40 + i * 26, y + 16, x + 48 + i * 26, y + 31], fill=(240, 238, 230), outline=INK, width=1)
    elif kind == "burst":
        d.rectangle([x, y, x + w, y + h], fill=(70, 60, 52), outline=INK, width=1)
        cx, cy = x + w // 2, y + h // 2
        pts = []
        for k in range(16):
            ang = k * math.pi / 8
            r = 14 if k % 2 == 0 else 7
            pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
        d.polygon(pts, fill=(250, 160, 60))
    elif kind == "pct":
        d.rectangle([x, y, x + w, y + h], fill=(243, 226, 206), outline=INK, width=1)
        d.ellipse([x + 38, y + 5, x + 57, y + 24], outline=RED, width=4)
        d.ellipse([x + w - 57, y + 14, x + w - 38, y + 33], outline=RED, width=4)
        d.line([(x + w - 52, y + 6), (x + 44, y + 31)], fill=RED, width=5)
    elif kind == "sat":
        d.rectangle([x, y, x + w, y + h], fill=(24, 28, 52), outline=INK, width=1)
        d.ellipse([x + w - 62, y + 12, x + w - 6, y + 36], fill=(90, 140, 90), outline=(60, 100, 60), width=1)
        d.rectangle([x + 28, y + 13, x + 48, y + 22], fill=(200, 204, 214))
        d.rectangle([x + 11, y + 10, x + 26, y + 25], fill=(90, 120, 190))
        d.rectangle([x + 50, y + 10, x + 65, y + 25], fill=(90, 120, 190))

TILES = [
    (4, "chart", "Tariff shock rolls into Asia", "New US duties land on exporters across the region.", "REUTERS", "OFFICIAL"),
    (5, "candles", "Russia's war toll nears 500,000", "The war's dead, counted by the BBC.", "BBC", "CLAIM"),
    (6, "sat", "Pakistani astronaut joins Tiangong", "Aboard China's space station with its crew.", "REUTERS", "OFFICIAL"),
    (7, "orbit", "BepiColombo makes its close Mercury pass", "The orbiter swings close over Mercury.", "ESA/JPL", "OFFICIAL"),
    (8, "pct", "China hit with an extra 20% US tariff", "On Chinese goods entering the US.", "REUTERS", "OFFICIAL"),
    (9, "bolt", "Fresh strikes hit Ukraine energy sites", "Power infrastructure targeted, per Reuters.", "REUTERS", "WIRE"),
    (10, "env", "Britain writes to 100,000 reservists", "The letter reaches 100,000 reservists.", "BBC", "OFFICIAL"),
    (11, "drop", "Petrobras sets out a $122bn plan", "The state oil giant's spending plan.", "REUTERS", "OFFICIAL"),
    (12, "bank", "Venezuela's debt stock put at $237.5bn", "An estimate of what the country owes.", "REUTERS", "DATA"),
    (13, "burst", "Israeli strike kills Hamas chief in Gaza", "Hamas's chief in Gaza killed, per Reuters.", "REUTERS", "WIRE"),
]
for i, (num, kind, head, ctx, src, bd) in enumerate(TILES):
    tx = 16 + (i % 5) * 200
    ty = TY + (i // 5) * (TH + 8)
    tile_scene(kind, tx, ty, TW_)
    badge(tx + 4, ty + 4, num, r=11)
    yy = ty + 39
    for ln in wrap(head, F(SERIFB, 13), TW_ - 2):
        text(tx, yy, ln, F(SERIFB, 13), INK)
        yy += 15
    for ln in wrap(ctx, F(SERIF, 11), TW_ - 2):
        text(tx, yy, ln, F(SERIF, 11), DETAIL)
        yy += 12.5
    text(tx, ty + TH - 13, src, F(SERIF, 10), GREY)
    chip(tx + TW_, ty + TH - 15, bd, RED if bd == "CLAIM" else BLUE)
rule(TY + 2 * TH + 12, width=1)

# ---------- The day in UTC ----------
text(16, 814, "THE DAY IN UTC", F(SERIFB, 12), RED)
TL = [
    ("ALL DAY", "US markets shut"),
    ("ALL DAY", "Constitution Day"),
    ("13:30", "Parade, New York"),
    ("14:00", "Chess, Geneva"),
    ("15:00", "NY wind warning"),
    ("15:48", "BepiColombo pass"),
]
for i, (tm, ev) in enumerate(TL):
    tx = 148 + i * 144
    text(tx, 814, tm, F(SERIFB, 11), RED)
    text(tx, 827, ev, fit(ev, SERIF, 10, 138), INK)

# ---------- Date check ----------
DY = 842
d.rectangle([16, DY, 1008, DY + 42], outline=RED, width=2)
text(28, DY + 5, "DATE CHECK - EVERY STORY ON THIS PAGE IS DATED THURSDAY 26 NOVEMBER 2026", F(SERIFB, 12), RED)
text(28, DY + 20, "NOT TODAY: turkey pardons, Tue 24 Nov - Shenzhou-24 launch, 25 Nov - Nvidia sell-off, 25 Nov", F(SERIF, 11), DETAIL)
text(28, DY + 33, "ALSO NOT TODAY: chess Games 1-2, earlier this week - COP31, 9-20 Nov in Antalya", F(SERIF, 11), DETAIL)
lg = "BADGES: OFFICIAL = announced by the authority - DATA = figures released today - CLAIM = one side's own count - WIRE = agency report of an event"
text(512, DY + 47, lg, fit(lg, SERIF, 9, 992), GREY, anchor="ma")

# ---------- And also (stories 14-41) ----------
text(16, 900, "AND ALSO - STORIES 14-41", F(SERIFB, 12), INK)
ALSO = [
    "Sudan drone strikes kill 19 - Reuters",
    "Cairo tanker fire kills 30 - Reuters",
    "Colombia frees 20 hostages - AP",
    "Mississippi plane crash kills six - AP",
    "Lebanon opens a second airport - Reuters",
    "Ramaphosa wins his court case - BBC",
    "N. Korea expels Swiss envoy - AP",
    "Malaysia sues Google for $146m - Reuters",
    "Gold mine flood kills nine - Reuters",
    "US consumer mood brightens - Reuters",
    "Fed officials split on inflation - Reuters",
    "Canada holds its inflation line - AP",
    "Ireland neutrality fight grows - BBC",
    "UK nurses seek legal protection - BBC",
    "Solomon-Australia security pact - AP",
    "Vietnam farms go green - Reuters",
    "South Korea boosts electric cars - AP",
    "Suez Canal income recovers - AP",
    "Hardship deepens across Iran - Reuters",
    "France pushes key minerals - Reuters",
    "Poland sounds airspace alert - AP",
    "Constitution Quiz ends its run - PIB",
    "Justice Lalit reads the Preamble - ANI",
    "Constitution out in 22 languages - PIB",
    "MyGov Preamble reading, 23 languages - PIB",
    "Youth samvad in 786 districts - PIB",
    "NSG vigil at Gateway of India - ANI",
    "Amit Shah leads 26/11 tributes - ANI",
]
for i, s in enumerate(ALSO):
    col = 0 if i < 10 else (1 if i < 19 else 2)
    row = i if i < 10 else (i - 10 if i < 19 else i - 19)
    ax = 16 + col * 336
    ay = 916 + row * 10.6
    text(ax, ay, f"{i + 14}.", F(SERIFB, 12), RED)
    text(ax + 32, ay, s, fit(s, SERIF, 12, 298, minsize=10), INK)

img.save("/home/hatch/workspace/makefun/news-image-20261126/repo-v7/entry.png")
print("saved entry.png")
