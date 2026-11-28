#!/usr/bin/env python3
"""Render 'THE WORLD TODAY' — Saturday 28 November 2026 — as a 1024x1024
newspaper front page. Fully procedural and deterministic: no clock, no
randomness, no network, no external files. Run: python3 make-image.py
writes entry.png next to this script's parent (the entry root)."""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "entry.png")

W, H = 1024, 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)

SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)

INK = (18, 18, 18)
PAPER = (250, 246, 236)
RED = (178, 34, 34)
DARK = (30, 30, 34)
GREY = (96, 96, 96)
LINE = (120, 110, 95)
SKY = (214, 230, 240)
LAND = (232, 220, 192)
OCEAN = (213, 228, 238)

def wrap(draw, text, fnt, max_w):
    """Greedy word wrap to pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_wrapped(draw, xy, text, fnt, max_w, fill, spacing=3, max_lines=None):
    lines = wrap(draw, text, fnt, max_w)
    if max_lines:
        lines = lines[:max_lines]
    x, y = xy
    lh = fnt.size + spacing
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y

# ---------------------------------------------------------------- stories
# Every story first reported on Saturday 28 November 2026 (UTC) unless the
# DATE CHECK box says otherwise. Sources verified against BBC, Reuters,
# Guardian, Al Jazeera, France 24, SCMP, El Pais, Yonhap, CBC, AP.
LEADS = [
    dict(num=1, place="KUNAR, AFGHANISTAN", kicker="DISASTER",
         head="BLAST BESIDE SCHOOL IN KUNAR KILLS 10",
         body=("An explosion at a depot holding mining explosives beside a middle "
               "school in Asadabad killed 10 people, most of them children, and "
               "wounded about 110. Officials blame carelessness at the depot."),
         src="BBC · NPR · CBC", art="blast"),
    dict(num=2, place="TAIPEI, TAIWAN", kicker="ELECTIONS",
         head="KMT HOLDS TAIPEI AS TAIWAN VOTES",
         body=("Taiwan's opposition Kuomintang kept Taipei and New Taipei in local "
               "elections across 22 cities and counties. The ruling DPP nearly "
               "doubled its seats. China sent 33 warplanes and 8 warships."),
         src="Guardian · France 24 · SCMP", art="vote"),
    dict(num=3, place="KYIV, UKRAINE", kicker="WAR",
         head="RUSSIA CLAIMS RECORD 1,246 DRONES DOWNED",
         body=("Moscow says its defences shot down 1,246 Ukrainian drones "
               "overnight, a record claim. Ukraine says 9 civilians were killed "
               "and it hit three Russian refineries. Kyiv offers a Black Sea "
               "ceasefire for grain exports."),
         src="Reuters · RFE/RL", art="drones"),
]

SECONDARY = [
    dict(num=4, place="MADRID", icon="ballot",
         head="SPAIN VOTES ON SUNDAY",
         body="Snap election: polls put the conservative People's Party ahead of Sanchez's Socialists; PP and far-right Vox may win a majority together."),
    dict(num=5, place="MELBOURNE", icon="flag",
         head="LABOR LOSES VICTORIA AFTER 12 YEARS",
         body="Australia's conservatives win a landslide in Victoria. Premier Ben Carroll concedes; Liberal Jess Wilson becomes the first woman to win the premiership at an election."),
    dict(num=6, place="MYANMAR", icon="blast",
         head="MYANMAR WEDDING STRIKE KILLS ABOUT 20",
         body="An airstrike hits a wedding venue in a conflict area; witnesses say about 20 died, including children. The military is blamed."),
    dict(num=7, place="FALKLAND ISLANDS", icon="gavel",
         head="FALKLANDS DRILLING GOES AHEAD",
         body="The sea tribunal rejects Argentina's bid 18-3 to halt British-authorised Sea Lion oil drilling. President Milei vows arbitration."),
    dict(num=8, place="GAZA CITY", icon="cross",
         head="ISRAELI STRIKE KILLS TWO MSF GUARDS",
         body="A late-Friday strike outside an MSF clinic in Gaza City kills two guards. Israel says they were Hamas; the WHO condemns the attack."),
    dict(num=9, place="RIYADH", icon="missile",
         head="SAUDIS AND HOUTHIS TRADE BLOWS",
         body="Saudi defences down a Houthi cruise missile aimed at Riyadh; strikes on Sanaa wound at least 15. A cargo ship is boarded off Yemen."),
    dict(num=10, place="LONDON", icon="bolt",
         head="UK ENERGY BILLS TO RISE 26%",
         body="Millions face a 26% rise in January as gas prices surge after the war in Iran, adding to winter cost pressures."),
    dict(num=11, place="BRUSSELS", icon="bank",
         head="EU BUDGET TALKS COLLAPSE",
         body="Leaders fail to agree the 2028-34 budget; talks resume in December. Sharing the cost of about $64bn in Ukraine loans divides members."),
    dict(num=12, place="MALINDI, KENYA", icon="gavel",
         head="CULT LEADER GUILTY OVER 123 DEATHS",
         body="A Kenyan court convicts Paul Mackenzie of the manslaughter of 123 followers he told to fast to death in Shakahola forest."),
    dict(num=13, place="JERUSALEM", icon="handshake",
         head="NETANYAHU OFFERS ROTATION DEAL",
         body="Israel's caretaker PM offers opposition leader Gadi Eisenkot the first turn in a rotating premiership in unity-government talks."),
]

BRIEFS = [
    (14, "ZELENSKY: Trump calling Putin a \u201cfriend\u201d is \u201cstrange\u201d, he tells the BBC."),
    (15, "PERU: Army helicopter crashes on a rescue mission in the VRAEM; 8 killed."),
    (16, "EL NI\u00d1O FLOODS: 34 dead in Ecuador, 47,000 affected; 2,000 families hit in Piura."),
    (17, "UGANDA: Africa's first mRNA Ebola vaccine trial begins, with Moderna."),
    (18, "MEASLES: WHO says progress has stalled; US, Mexico and Bolivia lose elimination status."),
    (19, "HUNGER: UN warns hunger will deepen in 16 countries over the next six months."),
    (20, "TIRANA: Student-led protests turn violent; thousands demand PM Rama resign."),
    (21, "OPENAI COUNTERSUES APPLE over trade secrets in the AI devices fight."),
    (22, "UK PENSIONS: Work and Pensions Dept confirms a cyber-attack; services offline."),
    (23, "CRYPTO HEIST: North Korean hackers blamed for laundering a $6.3bn haul."),
    (24, "ESTONIA: All five road crossings with Russia to close on 1 December."),
    (25, "IRAQ: Baghdad moves to take over Kurdish oil exports and border crossings."),
    (26, "INDIA: Modi govt revives bill to freeze Lok Sabha seat shares until 2051."),
    (27, "VENEZUELA: Law barring opposition figures from office to be repealed."),
    (28, "FRANCE: S&P keeps the A+ rating but cuts the outlook to negative."),
    (29, "MALININ WINS NHK TROPHY in Tokyo with 305.31 points."),
    (30, "US WOMEN qualify for the 2027 World Cup with an 8-0 win over El Salvador."),
    (31, "DENISOVANS: Remains and an unknown archaic lineage found in southern China."),
    (32, "BLACK HOLE: Event Horizon Telescope images a black hole jet in detail."),
    (33, "CANARIES: At least 8 people found dead on a migrant boat."),
    (34, "IBIZA: Tanker carrying 7,000 tonnes of diesel capsizes; fuel tanks intact."),
    (35, "HAMAS: Chief's son Izzeldeen al-Hayya survives an Israeli dawn strike in Gaza."),
]

DATE_CHECK = [
    ("BepiColombo reached Mercury orbit", "21 Nov (ESA)"),
    ("Germany's \u20ac556bn 2027 budget", "Bundestag voted Fri 27 Nov"),
    ("US disabled the Pacific Archer", "CENTCOM said Fri 27 Nov"),
    ("Air Force Cloud One hack", "Reuters reported Fri 27 Nov"),
    ("Canada's Bill 21 court ruling", "Fri 27 Nov"),
    ("Wall St Black Friday rally, S&P +1.6%", "Fri 27 Nov session"),
    ("Malinin's short-program record, 114.81", "Fri 27 Nov"),
    ("Norse Atlantic bankruptcy filing", "Fri 27 Nov"),
    ("UK net migration fell to 77,000", "figures out Thu 26 Nov"),
]

# number -> (lon, lat, dx, dy) for the numbered world map; dx/dy nudge the
# label circle off the true point (with a leader line) where dots cluster.
MAP_DOTS = [
    (1, 71.0, 35.0, 0, 0), (2, 121.5, 25.0, 0, 0), (3, 30.5, 50.5, 14, 2),
    (4, -3.7, 40.4, -12, 6), (5, 145.0, -37.8, 0, 0), (6, 96.0, 21.0, 0, 0),
    (7, -58.0, -51.7, 0, 0), (8, 34.5, 31.5, -14, -8), (9, 46.7, 24.6, 12, 10),
    (10, -0.1, 51.5, -4, -12), (11, 4.35, 50.85, 14, -6), (12, 40.1, -3.2, 0, 0),
    (13, 35.2, 31.8, 14, 8),
]

REGIONS = [("EUROPE", 11), ("ASIA-PACIFIC", 8), ("MIDDLE EAST", 5),
           ("AMERICAS", 6), ("AFRICA", 2), ("GLOBAL", 3)]

# Simplified continent outlines (lon, lat) — stylised, recognisable.
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 80),
     (-75, 72), (-65, 60), (-55, 52), (-60, 46), (-70, 42), (-75, 35),
     (-80, 26), (-85, 20), (-90, 15), (-95, 18), (-100, 20), (-105, 22),
     (-110, 25), (-115, 30), (-120, 35), (-125, 42), (-130, 50),
     (-140, 60), (-155, 58), (-165, 60)],
    [(-80, 10), (-75, 5), (-80, -5), (-80, -15), (-75, -25), (-70, -35),
     (-65, -45), (-68, -52), (-65, -55), (-60, -45), (-55, -35),
     (-48, -28), (-40, -20), (-35, -10), (-40, -5), (-50, 0), (-55, 5),
     (-60, 8), (-70, 10), (-78, 8)],
    [(-10, 35), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28), (40, 20),
     (43, 12), (48, 11), (51, 10), (45, 0), (40, -10), (35, -18),
     (32, -28), (28, -33), (20, -35), (15, -30), (12, -18), (13, -5),
     (9, 4), (0, 5), (-8, 5), (-15, 10), (-17, 15), (-16, 20), (-15, 25),
     (-10, 30)],
    [(-10, 36), (0, 38), (5, 40), (10, 38), (15, 40), (20, 40), (23, 36),
     (26, 38), (30, 36), (36, 36), (40, 38), (44, 40), (48, 42), (52, 44),
     (55, 46), (60, 50), (65, 55), (70, 60), (75, 68), (80, 72), (90, 75),
     (100, 76), (110, 74), (120, 73), (130, 72), (140, 72), (150, 70),
     (160, 70), (170, 66), (178, 65), (170, 60), (162, 55), (158, 50),
     (150, 45), (142, 40), (140, 35), (135, 33), (130, 31), (127, 35),
     (122, 38), (120, 32), (115, 23), (110, 20), (105, 10), (100, 8),
     (98, 12), (95, 16), (92, 20), (88, 22), (85, 18), (80, 13), (77, 8),
     (75, 12), (72, 20), (68, 23), (62, 25), (58, 25), (55, 26), (52, 28),
     (48, 29), (44, 29), (40, 32), (36, 36), (30, 36), (26, 38), (22, 37),
     (18, 40), (12, 42), (8, 44), (3, 43), (0, 40), (-2, 37), (-6, 36),
     (-9, 38)],
    [(-55, 60), (-45, 60), (-40, 65), (-30, 68), (-22, 70), (-25, 75),
     (-35, 78), (-50, 76), (-58, 72), (-55, 66)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32),
     (130, -32), (135, -35), (140, -38), (145, -38), (150, -37),
     (153, -30), (150, -22), (146, -19), (142, -11), (137, -12),
     (132, -12), (126, -14), (122, -17), (118, -20)],
]

# ---------------------------------------------------------------- art
def art_blast(d, x, y, w, h):
    """Dusk sky, mountains, schoolhouse, explosion burst."""
    d.rectangle([x, y, x + w, y + h], fill=(52, 58, 84))
    d.rectangle([x, y + h - 46, x + w, y + h], fill=(38, 34, 30))
    # mountains
    d.polygon([(x, y + h - 46), (x + 70, y + 22), (x + 150, y + h - 46)],
              fill=(30, 34, 52))
    d.polygon([(x + 130, y + h - 46), (x + 230, y + 8), (x + w, y + h - 46)],
              fill=(26, 30, 48))
    # schoolhouse
    bx, by, bw, bh = x + 34, y + h - 78, 74, 32
    d.rectangle([bx, by, bx + bw, by + bh], fill=(196, 164, 120))
    d.polygon([(bx - 5, by), (bx + bw // 2, by - 16), (bx + bw + 5, by)],
              fill=(120, 48, 40))
    for wx in (bx + 8, bx + 32, bx + 56):
        d.rectangle([wx, by + 10, wx + 12, by + 22], fill=(250, 230, 150))
    # explosion starburst
    cx, cy = x + w - 78, y + 42
    for r, col in ((34, (255, 176, 32)), (26, (255, 120, 20)),
                   (17, (255, 220, 120))):
        pts = []
        for i in range(16):
            ang = i * 3.14159 / 8
            rr = r if i % 2 == 0 else r * 0.62
            pts.append((cx + rr * 1.0 * __import__("math").cos(ang),
                        cy + rr * __import__("math").sin(ang)))
        d.polygon(pts, fill=col)
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(255, 255, 240))
    # smoke
    for sx, sy, sr in ((cx - 42, cy + 26, 9), (cx - 26, cy + 34, 12),
                       (cx + 30, cy + 30, 10)):
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(120, 116, 110))

def art_vote(d, x, y, w, h):
    """Ballot box, paper slip, island and sun."""
    d.rectangle([x, y, x + w, y + h], fill=(226, 236, 244))
    # sun
    d.ellipse([x + w - 62, y + 10, x + w - 22, y + 50], fill=(255, 196, 66))
    # island silhouette
    d.polygon([(x + 18, y + h - 18), (x + 44, y + h - 58), (x + 62, y + h - 74),
               (x + 84, y + h - 52), (x + 96, y + h - 18)], fill=(96, 148, 96))
    d.polygon([(x + 44, y + h - 58), (x + 62, y + h - 74), (x + 84, y + h - 52)],
              fill=(120, 170, 120))
    # ballot box
    bx, by, bw, bh = x + w // 2 - 8, y + 52, 128, 58
    d.rectangle([bx, by, bx + bw, by + bh], fill=(36, 84, 160))
    d.rectangle([bx - 6, by - 8, bx + bw + 6, by + 2], fill=(24, 60, 120))
    d.rectangle([bx + 44, by - 6, bx + 84, by - 1], fill=(18, 18, 18))
    # paper slip going in
    d.polygon([(bx + 52, by - 34), (bx + 76, by - 34), (bx + 76, by - 4),
               (bx + 52, by - 4)], fill=(255, 255, 255))
    d.line([(bx + 58, by - 26), (bx + 70, by - 26)], fill=(200, 40, 40), width=3)
    d.line([(bx + 58, by - 18), (bx + 70, by - 18)], fill=(120, 120, 120), width=2)
    d.line([(bx + 58, by - 12), (bx + 66, by - 12)], fill=(120, 120, 120), width=2)
    # check mark on box
    d.line([(bx + 18, by + 34), (bx + 30, by + 46), (bx + 52, by + 16)],
           fill=(255, 255, 255), width=4)
    # queue dots (voters)
    for i in range(5):
        vx = x + 22 + i * 26
        d.ellipse([vx, y + h - 34, vx + 12, y + h - 22], fill=(70, 70, 90))
        d.rectangle([vx + 1, y + h - 22, vx + 11, y + h - 12], fill=(70, 70, 90))

def art_drones(d, x, y, w, h):
    """Night sky, drone silhouettes, distant fires."""
    d.rectangle([x, y, x + w, y + h], fill=(16, 20, 38))
    # stars
    for sx, sy in ((18, 14), (60, 30), (110, 10), (150, 26), (200, 12),
                   (250, 28), (290, 16), (90, 44), (180, 44), (40, 52)):
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=(255, 255, 255))
    # skyline
    base = y + h - 30
    for bx, bw, bh in ((0, 46, 34), (52, 30, 52), (88, 40, 26), (134, 34, 44),
                       (174, 44, 30), (224, 30, 56), (260, 44, 36)):
        d.rectangle([x + bx, base - bh, x + bx + bw, base], fill=(8, 10, 20))
        for wy in range(base - bh + 6, base - 6, 10):
            d.rectangle([x + bx + 6, wy, x + bx + 12, wy + 5],
                        fill=(255, 200, 90))
    d.rectangle([x, base, x + w, y + h], fill=(10, 12, 24))
    # drones: small quadcopters
    for dx, dy, s in ((70, 26, 1.0), (150, 44, 0.8), (230, 20, 1.1),
                      (255, 62, 0.7), (110, 66, 0.65)):
        cx, cy = x + dx, y + dy
        d.ellipse([cx - 7 * s, cy - 3 * s, cx + 7 * s, cy + 3 * s],
                  fill=(200, 200, 210))
        for ox, oy in ((-9, -5), (9, -5), (-9, 5), (9, 5)):
            d.line([(cx + ox * s - 5, cy + oy * s), (cx + ox * s + 5, cy + oy * s)],
                   fill=(180, 180, 190), width=2)
        d.ellipse([cx - 2, cy + 6 * s, cx + 2, cy + 9 * s], fill=(255, 80, 40))
    # distant fires on horizon
    for fx in (30, 120, 200, 285):
        d.ellipse([x + fx, base - 12, x + fx + 12, base - 2], fill=(255, 140, 30))
        d.ellipse([x + fx + 3, base - 9, x + fx + 9, base - 3], fill=(255, 220, 90))

ART = {"blast": art_blast, "vote": art_vote, "drones": art_drones}

# ---------------------------------------------------------------- icons
def icon(d, kind, x, y, s=30):
    """Small pictogram in a tinted square."""
    d.rectangle([x, y, x + s, y + s], fill=(238, 230, 214))
    d.rectangle([x, y, x + s, y + s], outline=(150, 140, 120))
    c = (140, 30, 30)
    if kind == "ballot":
        d.rectangle([x + 7, y + 14, x + 23, y + 26], fill=c)
        d.rectangle([x + 5, y + 11, x + 25, y + 14], fill=(90, 90, 90))
        d.polygon([(x + 12, y + 4), (x + 18, y + 4), (x + 18, y + 12),
                   (x + 12, y + 12)], fill=(255, 255, 255))
    elif kind == "flag":
        d.line([(x + 8, y + 5), (x + 8, y + 26)], fill=c, width=2)
        d.polygon([(x + 8, y + 5), (x + 24, y + 9), (x + 8, y + 14)], fill=c)
    elif kind == "blast":
        d.polygon([(x + 15, y + 4), (x + 18, y + 11), (x + 25, y + 11),
                   (x + 19, y + 16), (x + 22, y + 23), (x + 15, y + 18),
                   (x + 8, y + 23), (x + 11, y + 16), (x + 5, y + 11),
                   (x + 12, y + 11)], fill=(255, 150, 20))
    elif kind == "gavel":
        d.line([(x + 8, y + 22), (x + 22, y + 8)], fill=c, width=3)
        d.rectangle([x + 16, y + 5, x + 25, y + 12], fill=c)
        d.line([(x + 6, y + 25), (x + 24, y + 25)], fill=c, width=2)
    elif kind == "cross":
        d.rectangle([x + 13, y + 5, x + 17, y + 25], fill=c)
        d.rectangle([x + 7, y + 11, x + 23, y + 15], fill=c)
    elif kind == "missile":
        d.polygon([(x + 6, y + 20), (x + 22, y + 8), (x + 24, y + 12),
                   (x + 10, y + 24)], fill=c)
        d.polygon([(x + 22, y + 8), (x + 26, y + 6), (x + 24, y + 12)],
                  fill=(255, 150, 20))
    elif kind == "bolt":
        d.polygon([(x + 17, y + 4), (x + 9, y + 17), (x + 14, y + 17),
                   (x + 12, y + 26), (x + 21, y + 13), (x + 16, y + 13)],
                  fill=(255, 170, 20))
    elif kind == "bank":
        d.polygon([(x + 5, y + 12), (x + 15, y + 5), (x + 25, y + 12)],
                  fill=c)
        for cx in (8, 13, 18):
            d.rectangle([x + cx, y + 14, x + cx + 2, y + 23], fill=c)
        d.rectangle([x + 5, y + 24, x + 25, y + 26], fill=c)
    elif kind == "handshake":
        d.line([(x + 6, y + 15), (x + 13, y + 10), (x + 17, y + 14),
                (x + 24, y + 9)], fill=c, width=3)
        d.line([(x + 6, y + 19), (x + 12, y + 23), (x + 18, y + 19),
                (x + 24, y + 14)], fill=(90, 90, 90), width=2)

# ---------------------------------------------------------------- map
def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=OCEAN)
    # graticule
    for gx in range(1, 12):
        gx0 = x + gx * w // 12
        d.line([(gx0, y), (gx0, y + h)], fill=(190, 208, 222), width=1)
    for gy in range(1, 6):
        gy0 = y + gy * h // 6
        d.line([(x, gy0), (x + w, gy0)], fill=(190, 208, 222), width=1)
    # continents (equirectangular: lon -180..180 -> x, lat 84..-60 -> y)
    def proj(lon, lat):
        px = x + (lon + 180.0) / 360.0 * w
        py = y + (78.0 - lat) / 138.0 * h
        return (px, py)
    for poly in CONTINENTS:
        d.polygon([proj(lo, la) for lo, la in poly], fill=LAND,
                  outline=(170, 155, 120))
    # equator
    d.line([(x, proj(0, 0)[1]), (x + w, proj(0, 0)[1])],
           fill=(200, 180, 140), width=1)
    # numbered dots
    for num, lon, lat, dx, dy in MAP_DOTS:
        px, py = proj(lon, lat)
        cx, cy = px + dx, py + dy
        r = 9
        if dx or dy:
            d.line([(px, py), (cx, cy)], fill=RED, width=1)
            d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=RED)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED,
                  outline=(255, 255, 255), width=2)
        tf = SANS_B(10)
        tw = d.textlength(str(num), font=tf)
        d.text((cx - tw / 2, cy - 5), str(num), font=tf, fill=(255, 255, 255))
    d.text((x + 6, y + h - 15), "EQUIRECTANGULAR · NUMBERS MATCH THE STORIES",
           font=SANS(8), fill=(90, 100, 110))

# ---------------------------------------------------------------- page
def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    MX = 14  # side margin

    # ---- masthead
    title = "THE WORLD TODAY"
    tf = SERIF_B(56)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 6), title, font=tf, fill=INK)
    side = SANS_B(10)
    d.text((MX, 34), "ONE DAY · ONE PAGE", font=side, fill=GREY)
    rt = "SATURDAY EDITION"
    d.text((W - MX - d.textlength(rt, font=side), 34), rt, font=side, fill=GREY)
    d.line([(MX, 78), (W - MX, 78)], fill=INK, width=3)
    d.line([(MX, 82), (W - MX, 82)], fill=INK, width=1)

    # ---- date line
    df = SERIF_B(21)
    dtxt = "SATURDAY, 28 NOVEMBER 2026"
    dw = d.textlength(dtxt, font=df)
    d.text(((W - dw) / 2, 90), dtxt, font=df, fill=INK)
    sub = SANS(11)
    stxt = "35 STORIES, FIRST REPORTED TODAY — FROM EVERY REGION OF THE WORLD"
    d.text(((W - d.textlength(stxt, font=sub)) / 2, 116), stxt, font=sub,
           fill=GREY)

    # ---- stats strip
    d.rectangle([MX, 136, W - MX, 160], fill=DARK)
    sf = SANS_B(12)
    left = "35 STORIES  ·  3 LEADS  ·  10 IN DEPTH  ·  22 IN BRIEF"
    right = "10 KILLED IN KUNAR  ·  1,246 DRONES  ·  18–3 FALKLANDS VOTE"
    d.text((MX + 10, 141), left, font=sf, fill=(255, 255, 255))
    d.text((W - MX - 10 - d.textlength(right, font=sf), 141), right,
           font=sf, fill=(255, 220, 120))

    # ---- three leads
    col_w = (W - 2 * MX - 2 * 12) // 3
    y0 = 168
    art_h = 104
    for i, s in enumerate(LEADS):
        x = MX + i * (col_w + 12)
        d.rectangle([x, y0, x + col_w, y0 + art_h], outline=(150, 140, 120))
        ART[s["art"]](d, x, y0, col_w, art_h)
        # number badge over the art corner
        d.ellipse([x + 6, y0 + 6, x + 30, y0 + 30], fill=RED,
                  outline=(255, 255, 255), width=2)
        nf = SANS_B(13)
        d.text((x + 14, y0 + 11), str(s["num"]), font=nf, fill=(255, 255, 255))
        ty = y0 + art_h + 8
        kf = SANS_B(10)
        d.text((x, ty), s["place"] + "  ·  " + s["kicker"], font=kf, fill=RED)
        ty += 15
        ty = draw_wrapped(d, (x, ty), s["head"], SERIF_B(19), col_w, INK,
                          spacing=1, max_lines=3)
        ty += 4
        ty = draw_wrapped(d, (x, ty), s["body"], SANS(11.5), col_w, (40, 40, 40),
                          spacing=2, max_lines=5)
        ty += 3
        d.text((x, ty), "Sources: " + s["src"], font=SANS(9), fill=GREY)
        if i < 2:
            d.line([(x + col_w + 6, y0), (x + col_w + 6, y0 + 258)],
                   fill=(200, 190, 170), width=1)

    # ---- world map band
    my = 416
    d.text((MX, my), "WHERE IT HAPPENED — 13 PLACES, NUMBERED TO MATCH THE STORIES",
           font=SANS_B(12), fill=INK)
    my += 18
    map_w, map_h = 560, 160
    draw_map(d, MX, my, map_w, map_h)
    # region panel
    rx = MX + map_w + 12
    rw = W - MX - rx
    d.rectangle([rx, my, rx + rw, my + map_h], fill=(238, 232, 220))
    d.rectangle([rx, my, rx + rw, my + map_h], outline=(150, 140, 120))
    d.text((rx + 10, my + 6), "BY REGION — 35 STORIES", font=SANS_B(11), fill=INK)
    ry = my + 26
    bar_max = rw - 150
    for name, n in REGIONS:
        d.text((rx + 10, ry), name, font=SANS(10), fill=INK)
        bw = int(bar_max * n / 11)
        d.rectangle([rx + 118, ry + 1, rx + 118 + bw, ry + 11], fill=RED)
        d.text((rx + 118 + bw + 5, ry), str(n), font=SANS_B(10), fill=INK)
        ry += 15
    d.text((rx + 10, ry + 2), "Every dot is a story numbered 1–13.",
           font=SANS(9), fill=GREY)

    # ---- secondary: ten in depth
    sy = 602
    d.text((MX, sy), "IN DEPTH — TEN MORE STORIES", font=SANS_B(12), fill=INK)
    d.line([(MX, sy + 16), (W - MX, sy + 16)], fill=INK, width=1)
    sy += 22
    scol_w = (W - 2 * MX - 16) // 2
    row_h = 38
    for i, s in enumerate(SECONDARY):
        col = i % 2
        row = i // 2
        x = MX + col * (scol_w + 16)
        y = sy + row * row_h
        icon(d, s["icon"], x, y + 2, 30)
        tx = x + 38
        d.text((tx, y), str(s["num"]) + ". " + s["head"], font=SANS_B(12.5),
               fill=INK)
        draw_wrapped(d, (tx, y + 16), s["body"], SANS(10.5), scol_w - 38,
                     (40, 40, 40), spacing=1, max_lines=2)

    # ---- briefs
    by = 822
    d.text((MX, by), "ALSO ON 28 NOVEMBER — IN BRIEF", font=SANS_B(12), fill=INK)
    d.line([(MX, by + 16), (W - MX, by + 16)], fill=INK, width=1)
    by += 22
    bcol_w = (W - 2 * MX - 16) // 2
    for i, (num, text) in enumerate(BRIEFS):
        col = i % 2
        row = i // 2
        x = MX + col * (bcol_w + 16)
        y = by + row * 11
        d.text((x, y), str(num) + ".", font=SANS_B(10), fill=RED)
        d.text((x + 22, y), text, font=SANS(10), fill=(30, 30, 30))

    # ---- date check
    cy = 964
    d.rectangle([MX, cy, W - MX, cy + 40], fill=(244, 238, 226))
    d.rectangle([MX, cy, W - MX, cy + 40], outline=RED, width=1)
    d.text((MX + 8, cy + 3), "DATE CHECK — LOOKED LIKE 28 NOVEMBER, BUT IT WASN'T",
           font=SANS_B(10), fill=RED)
    ccol_w = (W - 2 * MX - 16) // 3
    for i, (what, when) in enumerate(DATE_CHECK):
        col = i % 3
        row = i // 3
        x = MX + 8 + col * ccol_w
        y = cy + 15 + row * 8.5
        d.text((x, y), "\u2717 " + what + " — " + when, font=SANS(8.5),
               fill=(70, 60, 55))

    # ---- footer
    ff = SANS(8)
    ftxt = ("Sources: BBC, Reuters, AP, Guardian, Al Jazeera, France 24, SCMP, "
            "El Pa\u00eds, Yonhap, CBC  ·  Every story first reported Sat 28 Nov 2026  ·  "
            "Drawn by code — no photographs")
    d.text(((W - d.textlength(ftxt, font=ff)) / 2, 1010), ftxt, font=ff,
           fill=GREY)
    return img

if __name__ == "__main__":
    img = render()
    assert img.size == (1024, 1024)
    img.save(OUT, format="PNG")
    print("wrote", OUT, os.path.getsize(OUT), "bytes")
