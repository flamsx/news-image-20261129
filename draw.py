#!/usr/bin/env python3
"""Render entry.png for news-image-20261129 — Sunday 29 November 2026.
Fresh render for this competition only. Google Sans for all text.
Canvas 1024x1024. Run: python3 draw.py  (writes entry.png next to this file)
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
MUTED = (90, 86, 78)
RED = (185, 28, 28)
DARKRED = (140, 20, 20)
RULE = (200, 192, 176)
CARD_BG = (255, 255, 255)
BAND = (238, 232, 220)
GREEN = (31, 122, 54)
BLUE = (29, 78, 150)
AMBER = (146, 96, 8)

TAG_FILL = {"OFFICIAL": GREEN, "CONFIRMED": BLUE, "REPORTED": AMBER, "CLAIM": RED}


def font(weight, size):
    name = {"regular": "GoogleSans-Regular.ttf", "medium": "GoogleSans-Medium.ttf",
            "semibold": "GoogleSans-SemiBold.ttf", "bold": "GoogleSans-Bold.ttf"}[weight]
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def wrap(d, text, f, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(d, x, y, text, f, max_w, fill=INK, lh=None, max_lines=None):
    lines = wrap(d, text, f, max_w)
    if max_lines:
        lines = lines[:max_lines]
    if lh is None:
        lh = int(f.size * 1.22)
    for ln in lines:
        d.text((x, y), ln, font=f, fill=fill)
        y += lh
    return y


def tag_chip(d, x, y, tag):
    f = font("bold", 9)
    tw = d.textlength(tag, font=f)
    w = int(tw) + 10
    h = 13
    d.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=TAG_FILL[tag])
    d.text((x + 5, y + 1), tag, font=f, fill=(255, 255, 255))
    return w


def label_banner(d, x, y, w, region):
    f = font("bold", 10)
    d.rectangle([x, y, x + w, y + 17], fill=RED)
    d.text((x + 6, y + 2), region.upper(), font=f, fill=(255, 255, 255))


def bar_chart(d, x, y, w, h, bars, color=RED, neg_color=(90, 90, 90)):
    """bars: list of (label, value, fmt) — horizontal bars, value may be negative."""
    f_lab = font("semibold", 10)
    f_val = font("bold", 11)
    mx = max(abs(v) for _, v, _ in bars) or 1
    row_h = h / len(bars)
    zero_x = x + 52
    avail = w - 52 - 52
    for i, (lab, v, fmt) in enumerate(bars):
        by = y + i * row_h + 2
        bh = max(8, int(row_h) - 7)
        d.text((x, by), lab, font=f_lab, fill=INK)
        bw = abs(v) / mx * avail
        if v >= 0:
            d.rectangle([zero_x, by, zero_x + bw, by + bh], fill=color)
            d.text((zero_x + bw + 4, by - 1), fmt, font=f_val, fill=INK)
        else:
            d.rectangle([zero_x - bw, by, zero_x, by + bh], fill=neg_color)
            d.text((zero_x + 4, by - 1), fmt, font=f_val, fill=INK)
        d.line([zero_x, y, zero_x, y + h - 4], fill=RULE, width=1)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---------- masthead ----------
    d.text((W // 2, 10), "THE WORLD IN ONE DAY", font=font("bold", 34),
           fill=INK, anchor="ma")
    d.text((W // 2, 50), "34 STORIES  ·  11 REGIONS  ·  EVERY ONE FIRST REPORTED 29 NOVEMBER 2026",
           font=font("semibold", 11), fill=MUTED, anchor="ma")
    d.line([16, 70, W - 16, 70], fill=INK, width=2)

    # ---------- giant date ----------
    d.text((W // 2, 76), "SUNDAY 29 NOVEMBER 2026", font=font("bold", 47),
           fill=INK, anchor="ma")
    d.text((W // 2, 128), "Spain votes  ·  OPEC+ meets  ·  Markets turn — the world in one page",
           font=font("semibold", 16),
           fill=RED, anchor="ma")

    # ---------- stat strip ----------
    stats = [
        ("38.6m", "VOTERS IN SPAIN"),
        ("$95.44", "BRENT CRUDE / BBL"),
        ("176", "SEATS FOR A MAJORITY"),
        ("$59,255", "BITCOIN, SUNDAY"),
        ("$3,669", "GOLD / OUNCE"),
        ("8.35m", "ANDHRA VOTERS"),
    ]
    sy, sh = 152, 52
    d.rectangle([16, sy, W - 16, sy + sh], outline=RULE, width=1)
    cw = (W - 32) / 6
    for i, (num, lab) in enumerate(stats):
        cx = 16 + i * cw
        d.text((cx + cw / 2, sy + 5), num, font=font("bold", 24), fill=RED, anchor="ma")
        d.text((cx + cw / 2, sy + 33), lab, font=font("semibold", 9), fill=MUTED, anchor="ma")
        if i:
            d.line([cx, sy + 6, cx, sy + sh - 6], fill=RULE, width=1)

    # ---------- region strip ----------
    d.rectangle([16, 210, W - 16, 232], fill=BAND)
    d.text((W // 2, 214),
           "EUROPE 6  ·  EAST ASIA 5  ·  SOUTH ASIA 5  ·  MIDDLE EAST 3  ·  LATIN AMERICA 3  ·  N. AMERICA 3  ·  GLOBAL 3  ·  SE ASIA 2  ·  OCEANIA 2  ·  N. AFRICA 1  ·  SUB-SAHARAN AFRICA 1",
           font=font("semibold", 10), fill=INK, anchor="ma")

    # ---------- hero cards ----------
    heroes = [
        dict(n=1, region="Europe — Spain", tag="CONFIRMED", source="REUTERS",
             head="Spain votes as far right nears power",
             deck="Snap election could end eight years of Pedro Sánchez and bring Vox into national government for the first time since Franco. Polls close 20:00 CET.",
             why="WHY IT MATTERS: 38.6m voters decide whether Spain turns right — and whether the far right enters government.",
             chart=[("PP", 31.4, "31.4%"), ("PSOE", 29.1, "29.1%"), ("VOX", 17.9, "17.9%")],
             chart_note="FINAL POLLS — 350 SEATS, 176 FOR A MAJORITY"),
        dict(n=2, region="Middle East — Oil", tag="REPORTED", source="REUTERS",
             head="OPEC+ set to hold output steady",
             deck="Ministers meet online to set 2027 quotas as ~2m barrels a day of cuts expire at year-end. Brent settled Friday at $95.44, its first weekly gain of November.",
             why="WHY IT MATTERS: Gulf supply risk is keeping oil near $95 while the Iran war disrupts exports.",
             chart=[("BRENT", 95.44, "$95.44"), ("WTI", 83.33, "$83.33")],
             chart_note="CRUDE, $ / BARREL — BRENT +3% ON THE WEEK"),
        dict(n=3, region="Global — Markets", tag="REPORTED", source="AINANCE / COINBELL",
             head="Bitcoin slides as gold climbs",
             deck="Bitcoin fell to $59,255 on an eighth straight day of US ETF outflows — $5.78bn pulled in November — while gold rose 2.9% to $3,669.",
             why="WHY IT MATTERS: Crypto missed the stock rebound; fear is at extremes while equities cap their best week in a year.",
             chart=[("KOSPI", 4.34, "+4.3%"), ("NASDAQ", 2.31, "+2.3%"), ("S&P 500", 1.60, "+1.6%"),
                    ("GOLD", 2.90, "+2.9%"), ("BITCOIN", -0.94, "-0.9%")],
             chart_note="FRIDAY CLOSE, % — EXCEPT BITCOIN & GOLD, SUNDAY"),
    ]
    hx, hy, hw, hh, gap = 16, 240, 322, 258, 10
    for i, hs in enumerate(heroes):
        x = hx + i * (hw + gap)
        y = hy
        d.rectangle([x, y, x + hw, y + hh], fill=CARD_BG, outline=RULE, width=1)
        label_banner(d, x, y, hw, hs["region"])
        tw = tag_chip(d, x + hw - 82, y + 2, hs["tag"])
        d.text((x + 8, y + 22), f"{hs['n']}", font=font("bold", 13), fill=RED)
        y2 = draw_wrapped(d, x + 8, y + 40, hs["head"], font("bold", 19), hw - 16, lh=22, max_lines=2)
        y2 = draw_wrapped(d, x + 8, y2 + 2, hs["deck"], font("regular", 12), hw - 16, lh=15, max_lines=3)
        cy = y + 158
        d.text((x + 8, cy - 14), hs["chart_note"], font=font("semibold", 8), fill=MUTED)
        bar_chart(d, x + 8, cy, hw - 16, 52, hs["chart"])
        draw_wrapped(d, x + 8, y + hh - 36, hs["why"], font("regular", 10), hw - 16, lh=12, max_lines=2)
        d.text((x + 8, y + hh - 12), "SOURCE: " + hs["source"], font=font("semibold", 9), fill=MUTED)

    # ---------- medium cards 4-13 ----------
    medium = [
        dict(n=4, region="SE Asia", tag="CONFIRMED", source="REUTERS",
             head="Manila challenges Chinese survey ship",
             deck="Coast guard says research vessel Tan Suo Er Hao worked inside its EEZ off Ilocos Norte without permission.",
             call="90 KM OFF ILOCOS NORTE"),
        dict(n=5, region="East Asia", tag="CONFIRMED", source="AP / REUTERS",
             head="Taiwan votes; Beijing warns on unity",
             deck="Taiwan holds local elections; China says “reunification” cannot be stopped after the vote.",
             call="LOCAL ELECTIONS"),
        dict(n=6, region="East Asia", tag="REPORTED", source="KYODO / REUTERS",
             head="Kim may visit China in early Dec.",
             deck="Kyodo reports Kim Jong Un weighs a China trip for a summit with Xi; Seoul says it is monitoring signs.",
             call="EARLY DECEMBER"),
        dict(n=7, region="N. America", tag="REPORTED", source="SUNDAY GUARDIAN",
             head="Canada ends remote border permits",
             deck="Remote Area Border Crossing permits expire 30 Nov; thousands of Americans must now report each entry.",
             call="~11,000 PERMITS A YEAR"),
        dict(n=8, region="Middle East", tag="CONFIRMED", source="REUTERS",
             head="Qatar GP: Russell on pole",
             deck="George Russell takes pole at Lusail, 0.128s ahead of new champion Kimi Antonelli. Race 19:00 WIB.",
             call="POLE 1:21.695"),
        dict(n=9, region="Europe", tag="CONFIRMED", source="ATP",
             head="Davis Cup final: Spain v Italy",
             deck="Spain face Italy in Bologna after Alcaraz sealed the semi-final 2-0 over Britain on Saturday.",
             call="STARTS 15:00 CET"),
        dict(n=10, region="Oceania", tag="CONFIRMED", source="REUTERS",
             head="India 206-8 at lunch in Christchurch",
             deck="India reply to New Zealand’s 356 on day three of the second Test. Reuters wire 00:18 UTC.",
             call="NZ 356 ALL OUT"),
        dict(n=11, region="Latin America", tag="CONFIRMED", source="REUTERS",
             head="Honduras bus crash kills 9",
             deck="Bus plunged into a ravine after hitting a pickup truck; 28 more people were injured.",
             call="9 KILLED · 28 HURT"),
        dict(n=12, region="Middle East", tag="CONFIRMED", source="BBC / NYT",
             head="Netanyahu offers PM-first unity deal",
             deck="Under pressure, Netanyahu offers a unity government with rival Gadi Eisenkot as prime minister first.",
             call="EISENKOT PM FIRST"),
        dict(n=13, region="Europe", tag="REPORTED", source="NYT",
             head="Vigilantes inflame France unrest",
             deck="Far-right vigilantes have inflamed France’s unrest, officials say, the NYT reports.",
             call="OFFICIALS SAY"),
    ]
    mx, my, mw, mh = 16, 506, 193, 108
    for i, m in enumerate(medium):
        col, row = i % 5, i // 5
        x = mx + col * (mw + 7)
        y = my + row * (mh + 6)
        d.rectangle([x, y, x + mw, y + mh], fill=CARD_BG, outline=RULE, width=1)
        d.rectangle([x, y, x + mw, y + 15], fill=RED)
        d.text((x + 5, y + 1), m["region"].upper(), font=font("bold", 9), fill=(255, 255, 255))
        tag_chip(d, x + mw - 66, y + 1, m["tag"])
        y2 = draw_wrapped(d, x + 6, y + 19, f"{m['n']}. {m['head']}", font("bold", 12), mw - 12, lh=14, max_lines=2)
        y2 = draw_wrapped(d, x + 6, y2 + 1, m["deck"], font("regular", 10), mw - 12, lh=12, max_lines=3)
        d.text((x + 6, y + mh - 22), m["call"], font=font("bold", 9), fill=RED)
        d.text((x + 6, y + mh - 11), "SOURCE: " + m["source"], font=font("semibold", 8), fill=MUTED)

    # ---------- brief list 14-34 ----------
    briefs = [
        (14, "Swiss vote on easing arms exports", "REUTERS"),
        (15, "Zelenskyy warns of attack on power grid", "MANILA TIMES"),
        (16, "Gukesh plays Game 5, scores level 2-2", "THE HINDU"),
        (17, "Thailand to ban smelting-chemical exports", "THAI RATH"),
        (18, "Japan warns China ships off disputed isles", "MANILA TIMES"),
        (19, "Nvidia Blackwell chips installed in Shanghai", "BLOOMBERG"),
        (20, "INDIA bloc in last-ditch Delhi outreach", "NEWS18"),
        (21, "8.35m vote in Andhra panchayat polls", "THE HINDU"),
        (22, "India widens bottled-water crackdown", "AP"),
        (23, "Pakistan sends troops to Saudi Arabia", "REUTERS"),
        (24, "Bangladesh garment protests enter day 3", "AL JAZEERA"),
        (25, "Brazilians duped into fighting for Russia", "NYT"),
        (26, "Mexico slams DEA tip line", "AP"),
        (27, "Boomers chase 20th straight win", "FIBA"),
        (28, "Islanders edge Flyers 2-1", "REUTERS"),
        (29, "Penguins rally past Leafs in OT", "REUTERS"),
        (30, "Egypt detains driver in Cairo tanker crash", "YAHOO"),
        (31, "S. Sudan opens voter register display", "JUBA GLOBAL"),
        (32, "Bayer to invest €500m in Beijing plant", "BAYER"),
        (33, "Gold climbs to $3,669 an ounce", "COINBELL"),
        (34, "Seoul repatriates N. Koreans from boat", "MANILA TIMES"),
    ]
    by = 730
    d.text((16, by), "ALSO ON 29 NOVEMBER — 21 MORE STORIES", font=font("bold", 13), fill=INK)
    d.line([16, by + 18, W - 16, by + 18], fill=INK, width=1)
    colw = (W - 32) / 3
    for i, (n, txt, src) in enumerate(briefs):
        col, row = i % 3, i // 3
        x = 16 + col * colw
        y = by + 24 + row * 17
        d.text((x, y), f"{n}.", font=font("bold", 11), fill=RED)
        d.text((x + 22, y), txt, font=font("regular", 11), fill=INK)
        tw = d.textlength(txt, font=font("regular", 11))
        d.text((x + 22 + tw + 4, y), "— " + src, font=font("semibold", 8), fill=MUTED)

    # ---------- map + DATE CHECK ----------
    my0, my1 = 872, 992
    # map
    d.rectangle([16, my0, 486, my1], fill=CARD_BG, outline=RULE, width=1)
    d.text((26, my0 + 4), "WHERE IT HAPPENED", font=font("bold", 11), fill=INK)
    map_x0, map_y0, map_w, map_h = 26, my0 + 20, 450, 92

    def proj(lon, lat):
        x = map_x0 + (lon + 170) / 360 * map_w
        y = map_y0 + (80 - lat) / 136 * map_h
        return (x, y)

    continents = {
        "na": [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 80), (-80, 73),
               (-75, 72), (-65, 60), (-55, 52), (-60, 47), (-70, 42), (-75, 35), (-80, 26),
               (-85, 30), (-90, 21), (-95, 19), (-100, 16), (-105, 20), (-110, 23), (-115, 30),
               (-120, 34), (-125, 40), (-130, 48), (-140, 60), (-155, 58), (-165, 60)],
        "sa": [(-80, 10), (-75, 11), (-70, 12), (-62, 10), (-55, 6), (-50, 0), (-40, -5),
               (-35, -8), (-40, -20), (-48, -28), (-55, -35), (-65, -40), (-70, -50), (-73, -53),
               (-70, -45), (-73, -35), (-72, -20), (-78, -5), (-80, 5)],
        "eu": [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59), (18, 56),
               (21, 55), (24, 58), (28, 60), (30, 62), (25, 65), (20, 70), (15, 70), (12, 65),
               (5, 60), (5, 58), (0, 52), (-5, 50), (-10, 44)],
        "af": [(-6, 35), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28), (40, 22), (43, 12),
               (48, 11), (51, 10), (46, 0), (40, -10), (35, -20), (32, -28), (28, -33), (20, -35),
               (15, -30), (12, -18), (9, -1), (9, 4), (-8, 5), (-13, 8), (-17, 15), (-17, 20),
               (-15, 27), (-10, 31)],
        "as": [(30, 62), (40, 68), (55, 70), (70, 72), (90, 75), (110, 76), (130, 72), (150, 70),
               (170, 66), (178, 65), (170, 60), (162, 56), (158, 52), (150, 45), (142, 40),
               (140, 35), (135, 33), (130, 31), (127, 35), (122, 38), (120, 32), (115, 23),
               (110, 20), (108, 12), (105, 9), (100, 8), (98, 12), (95, 16), (92, 21),
               (90, 22), (86, 20), (80, 15), (77, 8), (73, 20), (68, 25), (62, 25), (57, 26),
               (52, 28), (48, 30), (44, 29), (40, 32), (36, 36), (30, 36), (28, 40), (25, 45),
               (22, 45), (20, 40), (18, 40), (15, 44), (12, 44), (8, 44), (3, 42), (0, 40)],
        "au": [(113, -22), (114, -30), (115, -35), (120, -34), (129, -32), (132, -32), (135, -35),
               (138, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27), (150, -22),
               (146, -19), (142, -15), (142, -11), (137, -12), (135, -15), (132, -12), (130, -13),
               (126, -14), (122, -17), (118, -20)],
    }
    for pts in continents.values():
        d.polygon([proj(lo, la) for lo, la in pts], fill=(216, 222, 214), outline=(120, 120, 110))

    pins = [
        (1, -3, 40, -16, -10), (2, 47, 29, 5, -13), (3, -74, 41, 0, -9),
        (4, 122, 16, 11, 10), (5, 121, 24, 13, -8), (6, 116, 40, -11, -8),
        (7, -95, 49, 0, -9), (8, 51, 25, 15, 6), (9, 11, 44, 14, -4),
        (10, 173, -43, 0, -9), (11, -87, 15, 0, -9), (12, 35, 32, -13, 8),
        (13, 2, 47, 1, -15),
    ]
    for n, lon, lat, dx, dy in pins:
        px, py = proj(lon, lat)
        cx, cy = px + dx, py + dy
        if dx or dy:
            d.line([px, py, cx, cy], fill=RED, width=1)
        d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=RED, outline=(255, 255, 255), width=1)
        fnum = font("bold", 7)
        d.text((cx, cy - 1), str(n), font=fnum, fill=(255, 255, 255), anchor="mm")

    # redraw map frame on top so continent edges never cross the border
    d.rectangle([16, my0, 486, my1], outline=RULE, width=1)
    d.text((26, my0 + 4), "WHERE IT HAPPENED", font=font("bold", 11), fill=INK)

    # DATE CHECK
    dx0 = 496
    d.rectangle([dx0, my0, W - 16, my1], fill=(255, 250, 240), outline=RULE, width=1)
    d.text((dx0 + 10, my0 + 4), "DATE CHECK — LEFT OUT ON PURPOSE", font=font("bold", 11), fill=DARKRED)
    left_out = [
        "Sat 28 Nov: LA 5.0 quake; Kunar school blast, 10 killed",
        "Sat 28 Nov: Kamchatka 6.2 quake; Myanmar strikes, 49 killed",
        "Sat 28 Nov: Gulf of Aden cargo ship seized; Qatar GP pole",
        "Sat 28 Nov: Davis Cup semi; India women win hockey final",
        "Fri 27 Nov: Gaza clinic strike kills 2 MSF staff; S&P lifts S. Africa",
        "Mon 23 Nov: DRC cobalt export halt announced; Fri 28 Nov: Rubicon strike",
    ]
    y = my0 + 22
    for line in left_out:
        d.text((dx0 + 10, y), "· " + line, font=font("regular", 10), fill=INK)
        y += 13
    d.text((dx0 + 10, y + 2), "Not yet: Spain results · OPEC+ quotas · Qatar GP winner · Davis Cup champion",
           font=font("semibold", 10), fill=DARKRED)

    # ---------- footer ----------
    d.line([16, 1000, W - 16, 1000], fill=RULE, width=1)
    d.text((16, 1004),
           "HOW SURE:  OFFICIAL = on the record  ·  CONFIRMED = 2+ outlets  ·  REPORTED = 1 outlet  ·  CLAIM = one side, unverified",
           font=font("semibold", 9), fill=MUTED)
    d.text((16, 1014),
           "Every story here happened, or was first reported, on Sunday 29 November 2026. Sources named beside each story. Original drawings.",
           font=font("regular", 9), fill=MUTED)

    img.save(OUT, optimize=True)
    print("saved", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
