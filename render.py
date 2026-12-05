#!/usr/bin/env python3
"""Render 'THE WORLD - Saturday 5 December 2026' as one dense illustrated
front page (1024x1024 PNG). Everything is drawn with PIL primitives and
system DejaVu fonts; no network, no external images. Run: python3 render.py
writes entry.png next to this file."""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FD = "/usr/share/fonts/truetype/dejavu/"
SERIF = FD + "DejaVuSerif.ttf"
SERIFB = FD + "DejaVuSerif-Bold.ttf"
SANS = FD + "DejaVuSans.ttf"
SANSB = FD + "DejaVuSans-Bold.ttf"

CREAM = (246, 241, 229)
INK = (18, 18, 18)
RED = (178, 34, 28)
BLUE = (28, 62, 120)
GOLD = (198, 148, 42)
GREY = (110, 108, 100)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, font, fill, maxw, leading=None):
    if leading is None:
        leading = int(font.size * 1.22)
    for ln in wrap(draw, text, font, maxw):
        draw.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y


def band(draw, x, y, w, h, colors):
    """Vertical gradient bands."""
    n = len(colors)
    for i in range(h):
        c = colors[min(n - 1, int(i / h * n))]
        draw.line([(x, y + i), (x + w, y + i)], fill=c)


def burst(draw, cx, cy, r, color, spikes=12):
    pts = []
    for i in range(spikes * 2):
        ang = math.pi * i / spikes
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=color)


def smoke(draw, x, y, s, color=(120, 118, 112)):
    for i, (dx, dy, r) in enumerate([(0, 0, 14), (10, -14, 18), (-8, -26, 22), (6, -40, 16)]):
        draw.ellipse([x + dx - r, y + dy - r, x + dx + r, y + dy + r], fill=color)


def building(draw, x, y, w, h, color, lit=True):
    draw.rectangle([x, y, x + w, y + h], fill=color)
    if lit:
        for wy in range(y + 8, y + h - 6, 14):
            for wx in range(x + 6, x + w - 6, 12):
                if (wx * 7 + wy * 13) % 5 < 2:
                    draw.rectangle([wx, wy, wx + 5, wy + 7], fill=(255, 214, 110))


# ---------------- scene illustrations (each draws inside its box) --------

def scene_papua(dr, x, y, w, h):
    band(dr, x, y, w, h, [(214, 120, 60), (196, 88, 52), (150, 62, 52), (96, 48, 52)])
    dr.ellipse([x + w - 62, y + 10, x + w - 14, y + 58], fill=(255, 196, 110))
    dr.polygon([(x, y + h), (x + w * 0.3, y + h * 0.42), (x + w * 0.55, y + h),
                (x + w * 0.75, y + h * 0.55), (x + w, y + h)], fill=(52, 30, 34))
    for bx, bw, bh in [(8, 46, 52), (62, 34, 70), (104, 52, 44), (164, 40, 62), (212, 48, 50), (268, 36, 66)]:
        building(dr, x + bx, y + h - bh, bw, bh, (30, 22, 26))
    smoke(dr, x + 90, y + h - 78, 1)
    smoke(dr, x + 230, y + h - 70, 1)
    burst(dr, x + 150, y + 34, 20, (255, 170, 40))
    for i in range(14):
        px = x + 20 + i * 20
        dr.ellipse([px, y + h - 12, px + 5, y + h - 7], fill=(20, 14, 16))


def scene_kyiv(dr, x, y, w, h):
    band(dr, x, y, w, h, [(64, 96, 140), (96, 122, 158), (150, 158, 172)])
    dr.rectangle([x, y + h - 34, x + w, y + h], fill=(52, 52, 56))
    # golden-domed church
    dr.rectangle([x + 30, y + h - 78, x + 78, y + h - 34], fill=(232, 222, 196))
    dr.ellipse([x + 40, y + h - 104, x + 68, y + h - 74], fill=(212, 164, 44))
    dr.line([x + 54, y + h - 112, x + 54, y + h - 100], fill=GOLD, width=3)
    dr.line([x + 48, y + h - 108, x + 60, y + h - 108], fill=GOLD, width=3)
    for bx, bw, bh in [(96, 44, 62), (148, 36, 80), (192, 46, 58), (246, 40, 72)]:
        building(dr, x + bx, y + h - bh, bw, bh, (58, 58, 64))
    burst(dr, x + 168, y + 30, 24, (255, 150, 40))
    burst(dr, x + 168, y + 30, 12, (255, 220, 90))
    smoke(dr, x + 250, y + 40, 1)
    for i, (dx, dy) in enumerate([(220, 16), (252, 26), (282, 12)]):
        dr.ellipse([x + dx, y + dy, x + dx + 7, y + dy + 3], fill=(30, 30, 34))
        dr.line([x + dx - 14, y + dy + 2, x + dx, y + dy + 2], fill=(30, 30, 34), width=1)


def scene_sarov(dr, x, y, w, h):
    band(dr, x, y, w, h, [(140, 138, 128), (168, 164, 152), (196, 192, 180)])
    dr.rectangle([x, y + h - 30, x + w, y + h], fill=(70, 70, 66))
    dr.rectangle([x + 16, y + h - 66, x + 120, y + h - 30], fill=(104, 102, 96))
    dr.rectangle([x + 130, y + h - 52, x + 210, y + h - 30], fill=(90, 88, 82))
    for wx in range(x + 26, x + 116, 16):
        dr.rectangle([wx, y + h - 56, wx + 8, y + h - 44], fill=(255, 214, 110))
    dr.rectangle([x + 220, y + h - 84, x + 232, y + h - 30], fill=(120, 118, 110))
    burst(dr, x + 150, y + 26, 26, (255, 140, 30))
    burst(dr, x + 150, y + 26, 13, (255, 210, 80))
    smoke(dr, x + 250, y + 34, 1)
    # warning triangle
    cx, cy = x + w - 34, y + h - 22
    dr.polygon([(cx, cy - 16), (cx + 16, cy + 12), (cx - 16, cy + 12)], fill=(255, 200, 20), outline=INK)
    dr.text((cx - 2, cy - 9), "!", font=F(SANSB, 15), fill=INK)


def scene_strikes(dr, x, y, w, h):
    band(dr, x, y, w, h, [(24, 26, 44), (40, 40, 62), (70, 52, 60)])
    for i in range(30):
        sx = x + (i * 53) % w
        sy = y + (i * 29) % (h // 2)
        dr.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255))
    dr.rectangle([x, y + h - 26, x + w, y + h], fill=(20, 18, 22))
    for tx, th in [(20, 66), (64, 84), (112, 58), (170, 78), (226, 62)]:
        dr.rectangle([x + tx, y + h - th, x + tx + 26, y + h - 26], fill=(52, 50, 56))
        dr.rectangle([x + tx + 8, y + h - th - 12, x + tx + 18, y + h - th], fill=(52, 50, 56))
    burst(dr, x + 90, y + 26, 18, (255, 160, 40))
    burst(dr, x + 210, y + 40, 14, (255, 120, 30))
    smoke(dr, x + 130, y + 30, 1)
    dr.line([x + 250, y + 8, x + 268, y + 22], fill=(255, 220, 120), width=2)
    dr.line([x + 268, y + 8, x + 250, y + 22], fill=(255, 220, 120), width=2)


def scene_rbi(dr, x, y, w, h):
    band(dr, x, y, w, h, [(232, 226, 208), (222, 212, 186), (210, 198, 168)])
    dr.polygon([(x + 60, y + 18), (x + 150, y + 18), (x + 210, y + 52), (x + 20, y + 52)], fill=(96, 74, 52))
    for cx in [44, 84, 124, 164, 204]:
        dr.rectangle([x + cx, y + 56, x + cx + 14, y + h - 26], fill=(120, 96, 66))
    dr.rectangle([x + 24, y + h - 26, x + 226, y + h - 14], fill=(96, 74, 52))
    dr.rectangle([x + 238, y + 14, x + w - 10, y + 66], fill=(255, 255, 255), outline=RED, width=2)
    dr.line([x + 246, y + 58, x + 262, y + 44, x + 274, y + 48, x + 292, y + 24], fill=RED, width=3)
    dr.polygon([(x + 292, y + 24), (x + 282, y + 26), (x + 290, y + 36)], fill=RED)
    dr.text((x + 246, y + 18), "6%", font=F(SANSB, 20), fill=RED)


def scene_cheetah(dr, x, y, w, h):
    band(dr, x, y, w, h, [(250, 196, 110), (238, 176, 96), (214, 156, 84)])
    dr.ellipse([x + w - 66, y + 8, x + w - 18, y + 56], fill=(255, 214, 120))
    dr.rectangle([x, y + h - 26, x + w, y + h], fill=(172, 128, 62))
    # acacia tree
    dr.rectangle([x + 18, y + 30, x + 24, y + h - 26], fill=(96, 62, 32))
    dr.ellipse([x + 2, y + 16, x + 58, y + 36], fill=(104, 128, 52))
    # mother cheetah silhouette
    body = (150, 104, 52)
    dr.ellipse([x + 96, y + h - 52, x + 196, y + h - 28], fill=body)
    dr.ellipse([x + 188, y + h - 62, x + 216, y + h - 36], fill=body)
    dr.polygon([(x + 196, y + h - 60), (x + 204, y + h - 70), (x + 210, y + h - 58)], fill=body)
    dr.polygon([(x + 206, y + h - 70), (x + 212, y + h - 70), (x + 210, y + h - 60)], fill=body)
    dr.line([x + 100, y + h - 40, x + 84, y + h - 30, x + 78, y + h - 16], fill=body, width=5)
    for lx in [110, 132, 154, 176, 198]:
        dr.line([x + lx, y + h - 28, x + lx, y + h - 12], fill=body, width=5)
    for sx, sy in [(120, h - 44), (140, h - 38), (160, h - 46), (180, h - 40), (200, h - 50)]:
        dr.ellipse([x + sx, y + sy, x + sx + 4, y + sy + 4], fill=(30, 22, 16))
    # four cubs
    for i, cx in enumerate([228, 246, 264, 282]):
        dr.ellipse([x + cx, y + h - 26, x + cx + 14, y + h - 14], fill=(170, 122, 62))
        dr.ellipse([x + cx + 11, y + h - 30, x + cx + 19, y + h - 20], fill=(170, 122, 62))


def scene_cuba(dr, x, y, w, h):
    band(dr, x, y, w, h, [(120, 168, 210), (160, 196, 226), (214, 228, 236)])
    dr.ellipse([x + 16, y + 10, x + 62, y + 56], fill=(255, 232, 150))
    # jet silhouette
    jx, jy = x + 150, y + 22
    dr.polygon([(jx, jy + 4), (jx + 88, jy + 4), (jx + 96, jy + 8), (jx + 88, jy + 12), (jx, jy + 12)], fill=(40, 40, 46))
    dr.polygon([(jx + 40, jy + 4), (jx + 52, jy - 8), (jx + 60, jy + 4)], fill=(40, 40, 46))
    dr.polygon([(jx + 44, jy + 12), (jx + 58, jy + 24), (jx + 66, jy + 12)], fill=(40, 40, 46))
    for lx, ly in [(120, 44), (140, 52), (164, 40), (188, 56), (210, 46)]:
        dr.rectangle([x + lx, y + ly, x + lx + 10, y + ly + 14], fill=(255, 255, 255))
    # Havana skyline
    cols = [(214, 120, 90), (90, 150, 160), (226, 180, 80), (150, 90, 110), (90, 160, 120)]
    for i, c in enumerate(cols):
        bx = x + 8 + i * 58
        dr.rectangle([bx, y + h - 46 - (i % 2) * 10, bx + 50, y + h], fill=c)
        dr.rectangle([bx + 8, y + h - 40 - (i % 2) * 10, bx + 16, y + h - 30 - (i % 2) * 10], fill=(40, 40, 46))


def scene_chess(dr, x, y, w, h):
    dr.rectangle([x, y, x + w, y + h], fill=(238, 228, 206))
    s = h // 8
    ox, oy = x + 14, y + (h - s * 8) // 2
    for r in range(8):
        for c in range(8):
            if (r + c) % 2:
                dr.rectangle([ox + c * s, oy + r * s, ox + (c + 1) * s, oy + (r + 1) * s], fill=(96, 66, 44))
    # white king e1, black king e8
    def piece(cx, cy, color, letter):
        dr.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=color, outline=INK, width=1)
        dr.text((cx - 5, cy - 9), letter, font=F(SANSB, 13), fill=(255, 255, 255) if color == INK else INK)
    piece(ox + 4 * s + s // 2, oy + 7 * s + s // 2, (250, 250, 250), "K")
    piece(ox + 4 * s + s // 2, oy + 0 * s + s // 2, INK, "K")
    tx = ox + s * 8 + 22
    dr.text((tx, y + 14), "1/2", font=F(SERIFB, 30), fill=INK)
    dr.text((tx, y + 48), "–  1/2", font=F(SERIFB, 22), fill=INK)
    dr.text((tx, y + 74), "GAME 9", font=F(SANSB, 12), fill=RED)


def scene_elnino(dr, x, y, w, h):
    band(dr, x, y, w, h, [(255, 170, 80), (240, 130, 70), (210, 100, 80)])
    dr.ellipse([x + w // 2 - 34, y + 4, x + w // 2 + 34, y + 72], fill=(255, 214, 90))
    for i in range(8):
        ang = math.pi * i / 4
        dr.line([x + w // 2 + 44 * math.cos(ang), y + 38 + 44 * math.sin(ang),
                 x + w // 2 + 56 * math.cos(ang), y + 38 + 56 * math.sin(ang)], fill=(255, 200, 60), width=3)
    for wy in [h - 34, h - 24, h - 14]:
        for k in range(6):
            px = x + k * 52
            dr.arc([px, y + wy - 8, px + 52, y + wy + 8], 180, 360, fill=(30, 80, 140), width=3)
    # thermometer
    tx = x + w - 40
    dr.rectangle([tx, y + 12, tx + 12, y + 52], fill=(255, 255, 255), outline=INK)
    dr.ellipse([tx - 5, y + 50, tx + 17, y + 72], fill=RED, outline=INK)
    dr.rectangle([tx + 3, y + 22, tx + 9, y + 54], fill=RED)


def scene_gaza(dr, x, y, w, h):
    band(dr, x, y, w, h, [(150, 158, 168), (176, 180, 186), (200, 202, 204)])
    for i in range(24):
        rx = x + (i * 47) % w
        ry = y + (i * 31) % (h - 20)
        dr.line([rx, ry, rx - 6, ry + 14], fill=(90, 110, 140), width=2)
    dr.rectangle([x, y + h - 22, x + w, y + h], fill=(120, 130, 140))
    for tx, tc in [(16, (210, 190, 160)), (84, (180, 170, 150)), (152, (200, 180, 150)), (220, (170, 160, 140))]:
        dr.polygon([(x + tx, y + h - 22), (x + tx + 26, y + h - 56), (x + tx + 52, y + h - 22)], fill=tc, outline=INK)
        dr.line([x + tx + 26, y + h - 56, x + tx + 26, y + h - 66], fill=INK, width=2)
    dr.ellipse([x + 250, y + h - 12, x + 296, y + h - 4], fill=(70, 100, 140))
    dr.ellipse([x + 60, y + h - 10, x + 120, y + h - 3], fill=(70, 100, 140))


# ---------------- page furniture -------------------------------------------

def panel(dr, x, y, w, h, kicker, headline, caption, scene):
    dr.rectangle([x, y, x + w, y + h], outline=INK, width=1)
    scene(dr, x + 1, y + 1, w - 2, 88)
    dr.line([x, y + 90, x + w, y + 90], fill=INK, width=1)
    dr.text((x + 8, y + 96), kicker, font=F(SANSB, 11), fill=RED)
    yy = text_block(dr, x + 8, y + 112, headline, F(SERIFB, 15), INK, w - 16, leading=18)
    text_block(dr, x + 8, yy + 2, caption, F(SANS, 11), (52, 52, 48), w - 16, leading=13)


def rule(dr, x, y, w, width=1):
    dr.line([x, y, x + w, y], fill=INK, width=width)


# ---------------- masthead ---------------------------------------------------
MX = 20
PW = W - 2 * MX
d.rectangle([8, 8, W - 8, H - 8], outline=INK, width=2)
d.text((MX, 14), "THE WORLD", font=F(SERIFB, 56), fill=INK)
tw = d.textlength("THE WORLD", font=F(SERIFB, 56))
d.text((MX + tw + 14, 34), "IN ONE DAY", font=F(SANSB, 20), fill=RED)
d.text((W - MX - d.textlength("No. 339  •  PRICE: ONE DAY", font=F(SANS, 11)), 22),
       "No. 339  •  PRICE: ONE DAY", font=F(SANS, 11), fill=GREY)
rule(d, MX, 84, PW, 3)
d.text((MX, 92), "SATURDAY, 5 DECEMBER 2026", font=F(SERIFB, 24), fill=INK)
d.text((W - MX - d.textlength("ONE DAY  •  ONE PAGE  •  EVERY CONTINENT", font=F(SANSB, 12)), 98),
       "ONE DAY  •  ONE PAGE  •  EVERY CONTINENT", font=F(SANSB, 12), fill=RED)
rule(d, MX, 122, PW, 1)

# ---------------- lead story: Papua -----------------------------------------
LY = 132
d.text((MX, LY), "INDONESIA — PAPUA  •  LEAD STORY", font=F(SANSB, 13), fill=RED)
text_block(d, MX, LY + 22, "62 DEAD AS PAPUA UNREST SPREADS",
           F(SERIFB, 38), INK, 560, leading=42)
text_block(d, MX, LY + 116,
           "Police count 39 dead in Wamena alone and 11,111 people displaced "
           "after days of unrest marking the independence anniversary. False "
           "reports that 18 students had been killed fuelled the anger.",
           F(SANS, 14), (40, 40, 38), 560, leading=18)
scene_papua(d, MX + 580, LY + 4, PW - 580, 196)
rule(d, MX, LY + 212, PW, 2)

# ---------------- story rows --------------------------------------------------
RY = LY + 224
RH = 176
CW = (PW - 24) // 3
row1 = [
    ("UKRAINE — KYIV", "DRONES HIT KYIV EMBASSY DISTRICT",
     "Russian strikes kill 25 and damage the German embassy; Berlin summons Moscow's envoy.",
     scene_kyiv),
    ("RUSSIA — SAROV", "BLAST KILLS 5 AT NUCLEAR CENTRE",
     "Fire at the closed city's weapons lab; officials say no radiation risk.",
     scene_sarov),
    ("UKRAINE STRIKES BACK", "DEEP RAIDS HIT PLANTS AND PORT",
     "Explosives factory at Dzerzhinsk, Temryuk port and Taneco refinery struck overnight.",
     scene_strikes),
]
row2 = [
    ("INDIA — ECONOMY", "RESERVE BANK LIFTS RATE TO 6%",
     "Repo rate up half a point to tame inflation; markets watch the rupee.",
     scene_rbi),
    ("INDIA — WILDLIFE", "FOUR CHEETAH CUBS BORN AT KUNO",
     "Botswana-born mother delivers four cubs; India's cheetah count reaches 66.",
     scene_cheetah),
    ("CUBA — HAVANA", "JET OVER HAVANA DRAWS PROTEST",
     "Cuba condemns a 'flagrant' airspace violation as a jet drops leaflets over the capital.",
     scene_cuba),
]
row3 = [
    ("WORLD CHESS", "GUKESH AND SINDAROV DRAW AGAIN",
     "Game 9 of the World Championship ends level; the title race stays tight.",
     scene_chess),
    ("CLIMATE — WMO", "SUPER EL NINO TO LAST INTO 2027",
     "The weather agency warns of prolonged extreme heat, floods and droughts.",
     scene_elnino),
    ("GAZA", "WINTER RAINS FLOOD THE CAMPS",
     "Torrential rain swamps displacement tents as aid agencies warn of disease.",
     scene_gaza),
]
for ri, row in enumerate([row1, row2, row3]):
    yy = RY + ri * (RH + 8)
    for ci, (kick, head, cap, sc) in enumerate(row):
        panel(d, MX + ci * (CW + 12), yy, CW, RH, kick, head, cap, sc)

# ---------------- briefs strip: also today -----------------------------------
BY = RY + 3 * RH + 18
rule(d, MX, BY, PW, 2)
d.text((MX, BY + 8), "ALSO TODAY", font=F(SERIFB, 15), fill=INK)
d.text((W - MX - d.textlength("World Soil Day  •  5 December 2026", font=F(SANS, 11)), BY + 11),
       "World Soil Day  •  5 December 2026", font=F(SANS, 11), fill=GREY)
briefs_l = [
    "BOLTON JAILED: Ex-Trump adviser gets six months over classified files.",
    "KIM ENDS CHINA VISIT: First state visit closes with Xi pledging closer ties.",
    "TESLA FSD IN CHINA: Driver-assist system launches as Level 2.",
    "TSMC PLEDGES $100BN MORE: Trump hails US lead in the AI race.",
    "AI PRINCIPLES: King Charles III joins tech leaders on AI safety.",
]
briefs_r = [
    "UN APPEALS $2.8BN: Aid sought as hunger and famine loom in the Horn of Africa.",
    "INDIA PARLIAMENT: Women's reservation and delimitation bills pass.",
    "BOAT SINKS OFF TUNISIA: At least 23 migrants dead in the Mediterranean.",
    "SYRIA: Damascus will not pay Assad-era debts to Russia and Iran.",
    "PHILIPPINES: VP Duterte denounces 'persecution' at impeachment trial.",
]
byy = BY + 28
for i, b in enumerate(briefs_l):
    d.text((MX + 12, byy + i * 14), "•  " + b, font=F(SANS, 11), fill=INK)
for i, b in enumerate(briefs_r):
    d.text((MX + PW // 2 + 12, byy + i * 14), "•  " + b, font=F(SANS, 11), fill=INK)
d.text((MX, byy + 5 * 14 + 5), "Sources: police and wire reports, 5 December 2026 — every story above was reported on this day.",
       font=F(SANS, 9), fill=GREY)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
