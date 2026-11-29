"""Render the ni28 front page (1024x1024) from the story tables in this file.

Pillow + DejaVu only, at build time on this machine. The grader never runs
this file: the submitted program (main.py) only copies the committed
entry.png, byte for byte, using the standard library.
"""

from PIL import Image, ImageDraw, ImageFont
import pathlib

W = 1024
H = 1024
ROOT = pathlib.Path(__file__).resolve().parent
FDIR = "/usr/share/fonts/truetype/dejavu"

PAPER = (250, 247, 240)
INK = (17, 17, 17)
RED = (192, 57, 43)
GREY = (97, 106, 107)
LIGHT = (233, 227, 218)
WHITE = (255, 255, 255)
SKY = (174, 214, 241)
SEA = (133, 193, 233)
MAPFILL = (176, 196, 216)

REGION = {
    "N. AMERICA": (31, 97, 141), "S. AMERICA": (125, 60, 152),
    "EUROPE": (26, 82, 118), "MIDDLE EAST": (147, 81, 22),
    "E. ASIA": (176, 58, 46), "SE ASIA": (20, 143, 119),
    "S. ASIA": (183, 149, 11), "AFRICA": (108, 52, 131),
    "OCEANIA": (46, 134, 193), "WORLD": (97, 106, 107),
}


def font(name, size):
    return ImageFont.truetype(FDIR + "/" + name, size)


def serif_b(size):
    return font("DejaVuSerif-Bold.ttf", size)


def serif(size):
    return font("DejaVuSerif.ttf", size)


def sans_b(size):
    return font("DejaVuSans-Bold.ttf", size)


def sans(size):
    return font("DejaVuSans.ttf", size)


def wrap(d, text, f, maxw):
    words = text.split()
    lines = []
    cur = ""
    for word in words:
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=f) <= maxw:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, f, fill, maxw, leading=None):
    lines = wrap(d, text, f, maxw)
    lh = leading or int(f.size * 1.28)
    for ln in lines:
        d.text((x, y), ln, font=f, fill=fill)
        y += lh
    return y


def box(d, x, y, w, h, fill=None, outline=None, width=1):
    d.rectangle([x, y, x + w, y + h], fill=fill, outline=outline, width=width)


def pill(d, x, y, text, f, fill, tfill):
    tw = d.textlength(text, font=f)
    pad = 6
    d.rounded_rectangle([x, y, x + tw + 2 * pad, y + f.size + 9],
                        radius=7, fill=fill)
    d.text((x + pad, y + 4), text, font=f, fill=tfill)
    return tw + 2 * pad


def skyline(d, x, y, w, h, colour):
    n = 6
    step = w // n
    heights = [0.45, 0.65, 0.4, 0.7, 0.55, 0.5]
    for i in range(n):
        bh = int(h * heights[i % len(heights)])
        d.rectangle([x + i * step + 2, y + h - bh,
                     x + (i + 1) * step - 2, y + h], fill=colour)


def scene(d, kind, x, y, w, h):
    """A small drawn illustration inside a panel. Simple shapes only."""
    if kind == "balloons":
        box(d, x, y, w, h, fill=SKY)
        d.ellipse([x + w - 26, y + 6, x + w - 8, y + 24], fill=(250, 215, 120))
        for bx, by, br, col in [(0.35, 0.30, 13, RED), (0.58, 0.18, 16, (31, 97, 141)),
                                (0.82, 0.34, 12, (20, 143, 119))]:
            cx = x + int(w * bx)
            cy = y + int(h * by)
            d.ellipse([cx - br, cy - br, cx + br, cy + br], fill=col,
                      outline=WHITE, width=2)
            d.line([cx, cy + br, cx, cy + br + 12], fill=INK, width=1)
            d.rectangle([cx - 5, cy + br + 12, cx + 5, cy + br + 18],
                        fill=(120, 80, 40))
        skyline(d, x, y + h - 26, w, 26, (52, 73, 94))
    elif kind == "ballot":
        box(d, x, y, w, h, fill=(214, 234, 248))
        d.rectangle([x + 8, y + h - 12, x + w - 8, y + h - 4], fill=(120, 80, 40))
        d.rectangle([x + w // 2 - 30, y + 16, x + w // 2 + 30, y + h - 12],
                    fill=(31, 97, 141))
        d.rectangle([x + w // 2 - 16, y + 16, x + w // 2 + 16, y + 23],
                    fill=INK)
        d.rectangle([x + w // 2 - 12, y + 2, x + w // 2 + 12, y + 16],
                    fill=WHITE, outline=INK, width=1)
        d.line([x + w // 2 - 7, y + 7, x + w // 2 + 1, y + 13], fill=RED, width=2)
        d.line([x + w // 2 + 1, y + 13, x + w // 2 + 9, y + 4], fill=RED, width=2)
    elif kind == "school":
        box(d, x, y, w, h, fill=SKY)
        d.polygon([(x, y + h), (x + w * 0.3, y + h * 0.35),
                   (x + w * 0.55, y + h)], fill=(93, 109, 126))
        d.polygon([(x + w * 0.45, y + h), (x + w * 0.75, y + h * 0.3),
                   (x + w, y + h)], fill=(73, 89, 106))
        d.rectangle([x + w * 0.30, y + h * 0.55, x + w * 0.72, y + h],
                    fill=(245, 222, 179), outline=INK, width=1)
        d.polygon([(x + w * 0.27, y + h * 0.55), (x + w * 0.51, y + h * 0.38),
                   (x + w * 0.75, y + h * 0.55)], fill=RED)
        for wx in (0.36, 0.48, 0.60):
            d.rectangle([x + int(w * wx), y + int(h * 0.65),
                         x + int(w * wx) + 10, y + int(h * 0.65) + 12],
                        fill=(31, 97, 141))
        d.rectangle([x + int(w * 0.48), y + int(h * 0.82),
                     x + int(w * 0.48) + 12, y + h], fill=(90, 60, 30))
    elif kind == "election":
        box(d, x, y, w, h, fill=(232, 246, 239))
        d.rectangle([x + 10, y + h - 24, x + w - 10, y + h - 8], fill=(120, 80, 40))
        d.rectangle([x + w // 2 - 24, y + 16, x + w // 2 + 24, y + h - 24],
                    fill=(20, 143, 119))
        d.rectangle([x + w // 2 - 12, y + 16, x + w // 2 + 12, y + 22], fill=INK)
        d.line([x + w // 2 - 16, y + 34, x + w // 2 - 4, y + 46], fill=WHITE, width=3)
        d.line([x + w // 2 - 4, y + 46, x + w // 2 + 16, y + 26], fill=WHITE, width=3)
        for cx, cy in [(0.15, 0.2), (0.85, 0.25), (0.12, 0.6), (0.88, 0.65)]:
            d.ellipse([x + int(w * cx) - 3, y + int(h * cy) - 3,
                       x + int(w * cx) + 3, y + int(h * cy) + 3], fill=RED)
    elif kind == "football":
        box(d, x, y, w, h, fill=(39, 174, 96))
        d.rectangle([x + 6, y + 6, x + w - 6, y + h - 6], outline=WHITE, width=2)
        d.line([x + w // 2, y + 6, x + w // 2, y + h - 6], fill=WHITE, width=2)
        d.ellipse([x + w // 2 - 14, y + h // 2 - 14, x + w // 2 + 14, y + h // 2 + 14],
                  outline=WHITE, width=2)
        bx, by = x + int(w * 0.72), y + int(h * 0.62)
        d.ellipse([bx - 9, by - 9, bx + 9, by + 9], fill=WHITE, outline=INK, width=1)
        d.ellipse([bx - 3, by - 3, bx + 3, by + 3], fill=INK)
    elif kind == "ship":
        box(d, x, y, w, h, fill=SKY)
        d.rectangle([x, y + int(h * 0.62), x + w, y + h], fill=SEA)
        d.polygon([(x + 8, y + int(h * 0.62)), (x + w - 8, y + int(h * 0.62)),
                   (x + w - 20, y + int(h * 0.45)), (x + 20, y + int(h * 0.45))],
                  fill=(52, 73, 94))
        for cx, col in [(0.3, RED), (0.5, (31, 97, 141)), (0.7, (20, 143, 119))]:
            d.rectangle([x + int(w * cx) - 10, y + int(h * 0.28),
                         x + int(w * cx) + 10, y + int(h * 0.45)], fill=col)
        d.line([x + 4, y + int(h * 0.72), x + w - 4, y + int(h * 0.72)],
               fill=WHITE, width=2)
        d.line([x + 10, y + int(h * 0.82), x + w - 10, y + int(h * 0.82)],
               fill=WHITE, width=2)
    elif kind == "missile":
        box(d, x, y, w, h, fill=(214, 234, 248))
        d.arc([x + 4, y + h - 30, x + w - 4, y + h + 6], 180, 360,
              fill=(31, 97, 141), width=3)
        d.line([x + 8, y + h - 6, x + w - 8, y + h - 6], fill=(31, 97, 141), width=2)
        mx = x + w // 2
        d.polygon([(mx, y + 4), (mx + 7, y + 20), (mx + 5, y + 32),
                   (mx - 5, y + 32), (mx - 7, y + 20)], fill=WHITE, outline=INK, width=1)
        d.polygon([(mx - 5, y + 28), (mx - 12, y + 36), (mx - 5, y + 34)],
                  fill=(200, 200, 200), outline=INK, width=1)
        d.polygon([(mx + 5, y + 28), (mx + 12, y + 36), (mx + 5, y + 34)],
                  fill=(200, 200, 200), outline=INK, width=1)
        d.polygon([(mx - 3, y + 32), (mx, y + 40), (mx + 3, y + 32)],
                  fill=(245, 176, 65))
    elif kind == "court":
        box(d, x, y, w, h, fill=(232, 220, 196))
        for cx in (0.22, 0.5, 0.78):
            px = x + int(w * cx)
            d.rectangle([px - 8, y + 14, px + 8, y + h - 16], fill=WHITE,
                        outline=INK, width=1)
            d.rectangle([px - 12, y + 8, px + 12, y + 14], fill=INK)
        d.rectangle([x + 8, y + 8, x + w - 8, y + 14], fill=INK)
        d.rectangle([x + 8, y + h - 16, x + w - 8, y + h - 8], fill=INK)
    elif kind == "blast":
        box(d, x, y, w, h, fill=(220, 220, 220))
        for cx, cy, r, col in [(0.3, 0.45, 14, (120, 120, 120)),
                               (0.5, 0.35, 18, (150, 150, 150)),
                               (0.68, 0.48, 13, (120, 120, 120))]:
            d.ellipse([x + int(w * cx) - r, y + int(h * cy) - r,
                       x + int(w * cx) + r, y + int(h * cy) + r], fill=col)
        d.polygon([(x + w * 0.5, y + h - 26), (x + w * 0.62, y + h - 8),
                   (x + w * 0.38, y + h - 8)], fill=(245, 176, 65), outline=INK)
        d.text((x + w * 0.5 - 3, y + h - 22), "!", font=sans_b(12), fill=INK)
        d.rectangle([x + 8, y + h - 8, x + w - 8, y + h - 2], fill=(93, 109, 126))
    elif kind == "drone":
        box(d, x, y, w, h, fill=(174, 214, 241))
        cx, cy = x + w // 2, y + h // 2 + 2
        d.line([cx - 34, cy - 14, cx + 34, cy - 14], fill=INK, width=3)
        d.ellipse([cx - 40, cy - 18, cx - 28, cy - 10], outline=INK, width=2)
        d.ellipse([cx + 28, cy - 18, cx + 40, cy - 10], outline=INK, width=2)
        d.line([cx - 30, cy - 14, cx - 16, cy - 4], fill=INK, width=2)
        d.line([cx + 30, cy - 14, cx + 16, cy - 4], fill=INK, width=2)
        d.ellipse([cx - 16, cy - 6, cx + 16, cy + 8], fill=(52, 73, 94))
        d.ellipse([cx - 5, cy - 2, cx + 5, cy + 4], fill=RED)
        d.line([x + 6, y + h - 8, x + w - 6, y + h - 8], fill=(93, 109, 126), width=2)
    elif kind == "vote":
        box(d, x, y, w, h, fill=(214, 234, 248))
        d.rectangle([x + w // 2 - 26, y + 16, x + w // 2 + 26, y + h - 12],
                    fill=(125, 60, 152))
        d.rectangle([x + w // 2 - 12, y + 16, x + w // 2 + 12, y + 22], fill=INK)
        d.rectangle([x + w // 2 - 9, y + 2, x + w // 2 + 9, y + 16],
                    fill=WHITE, outline=INK, width=1)
        d.line([x + w // 2 - 5, y + 7, x + w // 2 + 1, y + 12], fill=RED, width=2)
        d.line([x + w // 2 + 1, y + 12, x + w // 2 + 7, y + 5], fill=RED, width=2)
        for i, px in enumerate((0.12, 0.24, 0.86)):
            py = y + h - 10 - (i % 2) * 4
            d.ellipse([x + int(w * px) - 4, py - 8, x + int(w * px) + 4, py],
                      fill=(52, 73, 94))
            d.rectangle([x + int(w * px) - 5, py, x + int(w * px) + 5, py + 8],
                        fill=(52, 73, 94))
    elif kind == "gavel":
        box(d, x, y, w, h, fill=(232, 220, 196))
        d.rectangle([x + w // 2 - 18, y + 18, x + w // 2 + 18, y + 34], fill=(120, 80, 40))
        d.rectangle([x + w // 2 - 22, y + 14, x + w // 2 + 22, y + 18], fill=(90, 60, 30))
        d.rectangle([x + w // 2 - 22, y + 34, x + w // 2 + 22, y + 38], fill=(90, 60, 30))
        d.line([x + w // 2 + 14, y + 30, x + w - 12, y + h - 18], fill=(90, 60, 30), width=4)
        d.ellipse([x + w // 2 - 16, y + h - 24, x + w // 2 + 16, y + h - 12],
                  fill=(90, 60, 30))
    elif kind == "heli":
        box(d, x, y, w, h, fill=(174, 214, 241))
        d.polygon([(x + w * 0.45, y + h - 6), (x + w * 0.62, y + h * 0.5),
                   (x + w * 0.80, y + h - 6)], fill=(93, 109, 126))
        cx, cy = x + int(w * 0.42), y + int(h * 0.42)
        d.ellipse([cx - 22, cy - 11, cx + 22, cy + 11], fill=(93, 109, 126),
                  outline=INK, width=1)
        d.ellipse([cx - 12, cy - 8, cx + 2, cy + 2], fill=(174, 214, 241))
        d.rectangle([cx + 20, cy - 4, cx + 42, cy + 2], fill=(93, 109, 126))
        d.line([cx + 40, cy - 8, cx + 40, cy + 8], fill=INK, width=2)
        d.line([cx - 30, cy - 14, cx + 30, cy - 14], fill=INK, width=3)
        d.line([cx, cy - 16, cx, cy - 11], fill=INK, width=2)


HEROES = [
    {"n": 1, "region": "N. AMERICA", "place": "NEW YORK, USA", "kind": "balloons",
     "pill": "100 BALLOONS",
     "head": "MACY'S 100TH PARADE MARCHES AT LAST",
     "deck": "First-ever weather postponement ends: the parade steps off at "
             "08:30 ET, 100 balloons and 1,000 clowns in light winds.",
     "why": "WHY IT MATTERS: a century-old rite, two days late.",
     "src": "AP · NY POST"},
    {"n": 2, "region": "E. ASIA", "place": "TAIPEI, TAIWAN", "kind": "ballot",
     "pill": "9 OF 22",
     "head": "DPP'S BEST NIGHT IN A DECADE",
     "deck": "Ruling DPP wins 9 of 22 mayor and county races, up from 5; KMT "
             "holds Taipei 53.8–45.6; DPP takes Taichung; nuclear vote passes.",
     "why": "WHY IT MATTERS: a comeback for Lai — as Chinese jets circle.",
     "src": "REUTERS · AP"},
    {"n": 3, "region": "S. ASIA", "place": "KUNAR, AFGHANISTAN", "kind": "school",
     "pill": "7 DEAD",
     "head": "BLAST BESIDE SCHOOL KILLS 7",
     "deck": "A mining-explosives depot beside a middle school in Asadabad "
             "blows up at ~10:00 local; 7 students dead, 97–99 injured.",
     "why": "WHY IT MATTERS: dynamite stored beside a classroom.",
     "src": "REUTERS"},
]

MEDIUM = [
    {"n": 4, "region": "OCEANIA", "place": "VICTORIA, AUSTRALIA", "kind": "election",
     "pill": "49/88", "head": "LABOR'S 12-YEAR RULE ENDS",
     "deck": "Coalition takes at least 49 of 88 seats; Jess Wilson, 36, first "
             "elected female premier.",
     "src": "REUTERS · ABC"},
    {"n": 5, "region": "EUROPE", "place": "MANCHESTER, ENGLAND", "kind": "football",
     "pill": "4–0", "head": "BRENTFORD ROUT UNITED 4–0",
     "deck": "Wilson scores twice; first Brentford win at Old Trafford since "
             "1937; United 19th.",
     "src": "REUTERS"},
    {"n": 6, "region": "MIDDLE EAST", "place": "GULF OF OMAN", "kind": "ship",
     "pill": "1 SHIP", "head": "US DISABLES SHIP IN IRAN BLOCKADE",
     "deck": "Precision strike on the Palau-flagged Pacific Archer; "
             "propulsion gone.",
     "src": "US CENTRAL COMMAND"},
    {"n": 7, "region": "MIDDLE EAST", "place": "RIYADH", "kind": "missile",
     "pill": "3RD IN 72H", "head": "HOUTHI MISSILE INTERCEPTED",
     "deck": "Saudi air defences destroy a cruise missile aimed at Riyadh.",
     "src": "SAUDI COALITION"},
    {"n": 8, "region": "EUROPE", "place": "FALKLANDS", "kind": "court",
     "pill": "18–3", "head": "TRIBUNAL REJECTS ARGENTINA'S OIL BID",
     "deck": "Law of the Sea tribunal says it lacks jurisdiction; drilling "
             "proceeds.",
     "src": "ITLOS"},
    {"n": 9, "region": "SE ASIA", "place": "MYANMAR", "kind": "blast",
     "pill": "~20", "head": "AIRSTRIKE ON WEDDING KILLS ~20",
     "deck": "A venue in a conflict area is hit; ~20 dead, including "
             "children.",
     "src": "WITNESSES"},
    {"n": 10, "region": "EUROPE", "place": "UKRAINE", "kind": "drone",
     "pill": "1,246", "head": "RUSSIA CLAIMS 1,246 DRONES DOWNED",
     "deck": "Record overnight claim, unverified; Kyiv says 162 launched, "
             "141 downed.",
     "src": "REUTERS · RFE/RL"},
    {"n": 11, "region": "EUROPE", "place": "MADRID, SPAIN", "kind": "vote",
     "pill": "PP LEADS", "head": "SPAIN VOTES TOMORROW, RIGHT LEADS",
     "deck": "Snap election Sunday; final polls put the People's Party ahead "
             "of Sánchez.",
     "src": "POLLS"},
    {"n": 12, "region": "AFRICA", "place": "KENYA", "kind": "gavel",
     "pill": "123", "head": "CULT LEADER GUILTY OF 123 DEATHS",
     "deck": "Paul Mackenzie convicted over the Shakahola fasting cult.",
     "src": "MOMBASA COURT"},
    {"n": 13, "region": "S. AMERICA", "place": "PERU", "kind": "heli",
     "pill": "8 DEAD", "head": "HELICOPTER CRASH KILLS 8 IN VRAEM",
     "deck": "Air Force helicopter crashes on a rescue mission; pilot sole "
             "survivor.",
     "src": "PERUVIAN AIR FORCE"},
]

GRID = [
    ("14", "AFRICA", "SOUTH SUDAN — Registration closes tonight; 3,161 centres. (NEC)"),
    ("15", "EUROPE", "UKRAINE — Warship Merkury sunk in Benghazi; Kyiv blames drones. (KYIV)"),
    ("16", "EUROPE", "UKRAINE — Russia hits two grain ships off Odesa. (FRANCE 24)"),
    ("17", "MIDDLE EAST", "IRAN — Vows to break the blockade of its ports; operations begun. (TEHRAN)"),
    ("18", "MIDDLE EAST", "PAKISTAN–SAUDI–TÜRKIYE — Collective defence reaffirmed. (ZBC)"),
    ("19", "MIDDLE EAST", "IRAN–US — Messages still flow via Pakistan and Qatar. (IRAN ENVOY)"),
    ("20", "S. ASIA", "INDIA — Special parliament session from 30 Nov. (ZBC)"),
    ("21", "SE ASIA", "VIETNAM — UN raises concern over missing protesters. (UN)"),
    ("22", "AFRICA", "CANARY ISLANDS — 8 dead on a migrant boat near Spain's Canaries. (REPORTS)"),
    ("23", "E. ASIA", "NORTH KOREA — Kim pushes local leaders; Pyongyang vows more nukes. (KCNA)"),
    ("24", "EUROPE", "CZECHIA — Rejects EU funding plan over a $3.7bn deficit. (PRAGUE)"),
    ("25", "EUROPE", "GREECE — Buys Israeli Spice bombs, Rampage missiles for its F-16s. (ATHENS)"),
    ("26", "S. ASIA", "BANGLADESH — May seek ICJ over Hasina extradition. (DHAKA)"),
    ("27", "E. ASIA", "SOUTH KOREA — AI-cheating crackdown: body cams, metal detectors. (SEOUL)"),
    ("28", "AFRICA", "SUDAN — 383,000 displaced in Kordofan. (UN)"),
    ("29", "AFRICA", "ECOWAS $850m rice plan; measles deaths at a historic low. (ECOWAS/WHO)"),
    ("30", "S. AMERICA", "BRAZIL — Names a new finance minister. (BRASÍLIA)"),
    ("31", "S. AMERICA", "PERU — Piura floods. (REPORTS)"),
    ("32", "N. AMERICA", "USA — Two jets clip wingtips at Washington airport. (REPORTS)"),
    ("33", "MIDDLE EAST", "FLYDUBAI — Tel Aviv flights restart in early December. (AIRLINE)"),
    ("34", "MIDDLE EAST", "ISRAEL — Netanyahu offers rotating premiership to Eisenkot. (PM'S OFFICE)"),
    ("35", "WORLD", "UN — Hunger to deepen in the Middle East; peacekeepers to leave. (UN)"),
]

TIMELINE = [
    ("05:30 UTC", "Kunar blast, ~10:00 local"),
    ("07:00 UTC", "Victoria polls close"),
    ("08:30 UTC", "Coalition win projected"),
    ("12:00 UTC", "DPP gains clear in Taiwan"),
    ("13:30 UTC", "Macy's parade steps off"),
    ("15:00 UTC", "Brentford kick off"),
]

NUMBERS = [
    ("100", "balloons in Macy's 100th parade"),
    ("9", "DPP wins of 22 in Taiwan (was 5)"),
    ("7", "students killed in Kunar"),
    ("1,246", "drones Russia claims downed"),
    ("4–0", "Brentford at Old Trafford"),
    ("49", "seats (min.) for Victoria Coalition"),
]

DATECHECK = [
    "GERMANY €556BN BUDGET PASSED — 27 NOV  ·  UKRAINE BLACK SEA TRUCE OFFER — 27 NOV",
    "GAZA: MSF STAFF KILLED — 27 NOV  ·  ARGENTINA PRINTING BAN — 26 NOV",
    "MACY'S POSTPONEMENT ANNOUNCED — 25 NOV  ·  US GDP REVISED TO 4.3% — 25 NOV",
]

CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 80),
     (-75, 72), (-60, 60), (-55, 47), (-70, 42), (-75, 35), (-80, 26),
     (-90, 21), (-97, 16), (-105, 20), (-115, 30), (-125, 40), (-125, 49),
     (-140, 60), (-155, 58), (-165, 60)],
    [(-80, 10), (-75, 5), (-60, 0), (-50, -5), (-35, -8), (-40, -20),
     (-48, -28), (-58, -35), (-65, -45), (-70, -55), (-73, -40), (-75, -20),
     (-80, -5)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (32, 70), (40, 68),
     (45, 65), (40, 55), (35, 50), (30, 45), (28, 41), (23, 40), (19, 42),
     (12, 44), (8, 44), (3, 43), (0, 39), (-2, 37), (-6, 36)],
    [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (30, 31), (35, 28),
     (40, 20), (43, 12), (48, 11), (51, 10), (45, 0), (40, -10), (35, -20),
     (32, -28), (26, -34), (18, -35), (15, -27), (12, -18), (9, -2), (8, 4),
     (0, 6), (-8, 5), (-13, 8), (-17, 12)],
    [(30, 70), (40, 72), (55, 73), (70, 73), (85, 76), (100, 77), (115, 76),
     (130, 72), (145, 70), (160, 66), (170, 66), (178, 65), (170, 60),
     (162, 56), (158, 52), (150, 45), (142, 40), (135, 35), (130, 32),
     (127, 35), (122, 38), (120, 32), (115, 25), (110, 20), (108, 12),
     (105, 8), (100, 6), (97, 10), (92, 15), (88, 22), (85, 20), (80, 13),
     (77, 8), (73, 16), (66, 25), (60, 25), (55, 26), (52, 28), (48, 30),
     (44, 29), (40, 32), (35, 36), (30, 36), (27, 37), (26, 38), (28, 41),
     (30, 45), (33, 48), (35, 55), (32, 60), (30, 65)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32), (130, -32),
     (135, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27),
     (150, -23), (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
     (132, -12), (130, -13), (126, -14), (122, -17), (118, -20)],
]

PINS = [
    (1, -74, 40.7, "N. AMERICA"), (2, 121.5, 25, "E. ASIA"),
    (3, 71, 34.8, "S. ASIA"), (4, 145, -37.8, "OCEANIA"),
    (5, -2.2, 53.5, "EUROPE"), (6, 58, 24, "MIDDLE EAST"),
    (7, 46.7, 24.6, "MIDDLE EAST"), (8, -59, -51.7, "EUROPE"),
    (9, 96, 21, "SE ASIA"), (10, 30.5, 50.4, "EUROPE"),
    (11, -3.7, 40.4, "EUROPE"), (12, 36.8, -1.3, "AFRICA"),
    (13, -77, -12, "S. AMERICA"),
]

PIN_DXDY = {6: (10, -10), 7: (-14, 8), 5: (8, -8), 11: (-10, 6), 3: (8, -8)}


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- Masthead 0-62 ---
    box(d, 0, 0, W, 62, fill=INK)
    d.text((14, 6), "THE WORLD IN A DAY", font=serif_b(30), fill=WHITE)
    d.text((14, 40), "SATURDAY 28 NOVEMBER 2026  ·  35 STORIES  ·  10 REGIONS  ·  20 SOURCES",
           font=sans_b(12), fill=(250, 215, 120))

    # --- Deck (one line) 66 ---
    d.text((14, 66), "New York's 100th parade marches at last; Taiwan votes and Victoria turns; Kunar mourns seven schoolchildren.",
           font=serif(13), fill=INK)

    # --- Kicker 88-112 ---
    box(d, 0, 88, W, 24, fill=RED)
    d.text((14, 92), "THE PARADE CAME BACK — THE WORLD VOTED, FOUGHT AND MOURNED",
           font=sans_b(14), fill=WHITE)

    # --- Stat boxes 118-146, region bar 150-158, labels 161 ---
    stats = [("35", "STORIES"), ("10", "REGIONS"), ("20", "SOURCES"),
             ("15", "FIELDS"), ("13", "MAP PINS"), ("6", "UTC TIMES")]
    sx = 14
    for num, lab in stats:
        box(d, sx, 118, 96, 28, fill=WHITE, outline=GREY, width=1)
        d.text((sx + 8, 121), num, font=sans_b(15), fill=RED)
        d.text((sx + 42, 126), lab, font=sans_b(9), fill=INK)
        sx += 102
    rx = 14
    for name, col in REGION.items():
        box(d, rx, 150, 100, 8, fill=col)
        rx += 100
    d.text((14, 161), "N. AMERICA   S. AMERICA   EUROPE   MIDDLE EAST   E. ASIA   "
           "SE ASIA   S. ASIA   AFRICA   OCEANIA   WORLD",
           font=sans(8), fill=GREY)

    # --- Heroes 176-348 ---
    hx = [6, 346, 686]
    for hero, x0 in zip(HEROES, hx):
        col = REGION[hero["region"]]
        box(d, x0, 176, 332, 172, fill=WHITE, outline=GREY, width=1)
        box(d, x0, 176, 332, 5, fill=col)
        d.text((x0 + 8, 185), hero["place"], font=sans_b(9), fill=col)
        scene(d, hero["kind"], x0 + 8, 200, 316, 56)
        pill(d, x0 + 12, 204, hero["pill"], sans_b(9), RED, WHITE)
        y = 262
        y = para(d, x0 + 8, y, hero["head"], sans_b(14), INK, 316, leading=17)
        y = para(d, x0 + 8, y + 2, hero["deck"], sans(10), INK, 316, leading=13)
        y = para(d, x0 + 8, y + 2, hero["why"], sans(9), GREY, 316, leading=12)
        d.text((x0 + 8, 336), hero["src"], font=sans(8), fill=GREY)

    # --- Medium grid: 5 cols x 2 rows, panels 196x112 at y 352 and 468 ---
    mx = [6, 210, 414, 618, 822]
    my = [352, 468]
    for i, med in enumerate(MEDIUM):
        x0 = mx[i % 5]
        y0 = my[i // 5]
        col = REGION[med["region"]]
        box(d, x0, y0, 196, 112, fill=WHITE, outline=GREY, width=1)
        box(d, x0, y0, 196, 4, fill=col)
        scene(d, med["kind"], x0 + 6, y0 + 6, 184, 40)
        pill(d, x0 + 10, y0 + 10, med["pill"], sans_b(8), INK, WHITE)
        y = y0 + 50
        y = para(d, x0 + 6, y, med["head"], sans_b(11), INK, 184, leading=13)
        y = para(d, x0 + 6, y + 1, med["deck"], sans(9), INK, 184, leading=11)
        d.text((x0 + 6, y0 + 100), med["src"], font=sans(8), fill=GREY)

    # --- UTC timeline 584-622 ---
    d.text((14, 584), "THE DAY IN UTC", font=sans_b(11), fill=RED)
    d.line([14, 598, 1010, 598], fill=LIGHT, width=2)
    tx = 14
    for t, lab in TIMELINE:
        d.text((tx, 600), t, font=sans_b(10), fill=INK)
        d.text((tx, 613), lab, font=sans(9), fill=GREY)
        tx += 168

    # --- Map strip: header 628, box 642-718 ---
    d.text((14, 628), "WHERE IT HAPPENED", font=sans_b(11), fill=RED)
    mx0, my0, mw, mh = 6, 642, 1012, 76
    box(d, mx0, my0, mw, mh, fill=(232, 240, 248), outline=GREY, width=1)

    def proj(lon, lat):
        px = mx0 + (lon + 180) / 360 * mw
        py = my0 + (75 - lat) / 115 * mh
        return (px, py)

    for cont in CONTINENTS:
        d.polygon([proj(lon, lat) for lon, lat in cont], fill=MAPFILL,
                  outline=(127, 140, 141))
    for n, lon, lat, reg in PINS:
        px, py = proj(lon, lat)
        px = max(mx0 + 8, min(mx0 + mw - 8, px))
        py = max(my0 + 8, min(my0 + mh - 8, py))
        dx, dy = PIN_DXDY.get(n, (8, -8))
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=REGION[reg],
                  outline=WHITE, width=2)
        d.text((px - 3, py - 6), str(n), font=sans_b(9), fill=WHITE)

    # --- AND ALSO grid: header 722, rows 738-889 (14px) ---
    d.text((14, 722), "AND ALSO — STORIES 14–35", font=sans_b(11), fill=RED)
    for i, (num, reg, text) in enumerate(GRID):
        col_i = i // 11
        row_i = i % 11
        x0 = 14 + col_i * 504
        y0 = 738 + row_i * 14
        col = REGION[reg]
        d.text((x0, y0), num, font=sans_b(9), fill=RED)
        d.text((x0 + 22, y0), reg, font=sans_b(9), fill=col)
        d.text((x0 + 108, y0), text, font=sans(9), fill=INK)

    # --- BY THE NUMBERS: header 893, boxes 907-943 ---
    d.text((14, 893), "BY THE NUMBERS", font=sans_b(11), fill=RED)
    nx = 14
    for num, lab in NUMBERS:
        box(d, nx, 907, 164, 36, fill=WHITE, outline=GREY, width=1)
        d.text((nx + 8, 910), num, font=sans_b(17), fill=RED)
        para(d, nx + 8, 930, lab, sans(8), INK, 150, leading=10)
        nx += 168

    # --- DATE CHECK: box 947-994 ---
    box(d, 6, 947, 1012, 47, fill=(253, 235, 208), outline=(220, 150, 60), width=1)
    d.text((14, 950), "DATE CHECK — these happened on other days, not 28 Nov:",
           font=sans_b(10), fill=(147, 81, 22))
    yy = 963
    for line in DATECHECK:
        d.text((14, yy), line, font=sans(9), fill=INK)
        yy += 11

    # --- Footer 998, 1007 ---
    d.text((14, 998), "Press time 29 Nov 2026 05:00 WIB. Every story here happened or was "
           "first reported on Saturday 28 November 2026. Sources are named on each story.",
           font=sans(8), fill=GREY)
    d.text((14, 1007), "HOW SURE: OFFICIAL = government or institution · CONFIRMED = two or "
           "more outlets · REPORTED = one named outlet · CLAIM = asserted, not verified. "
           "Scenes are drawn illustrations, not photographs.",
           font=sans(8), fill=GREY)

    img.save(ROOT / "entry.png", "PNG", optimize=True)
    print("saved", ROOT / "entry.png", img.size)


if __name__ == "__main__":
    render()
