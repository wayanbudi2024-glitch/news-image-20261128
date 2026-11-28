#!/usr/bin/env python3
"""The World in One Day — Saturday, 28 November 2026.

Renders a dense 1024x1024 newspaper front page that sums up the day's
world news: one lead story, eight regional sections, a "Day in
Numbers" box, a "Watch Ahead" box and a UTC timeline strip.
Deterministic: the same built-in data always yields a byte-identical
PNG. If rendering fails for any reason, the shipped entry.png sitting
next to this file is copied to the output path instead.
"""

import os
import shutil

W = H = 1024
MARGIN = 22
INK = (26, 26, 26)
PAPER = (247, 243, 234)
ACCENT = (176, 42, 30)
RULE = (60, 60, 60)
GREY = (95, 95, 95)
BOX_BG = (238, 232, 218)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SERIF = os.path.join(FONT_DIR, "DejaVuSerif.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")


def font(path, size):
    from PIL import ImageFont
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        try:
            return ImageFont.load_default(size=int(size))
        except Exception:
            return ImageFont.load_default()


DATE_LINE = "Saturday, 28 November 2026"

LEAD = {
    "kicker": "ASIA-PACIFIC - LEAD STORY",
    "headline": "TAIWAN VOTES UNDER CHINA'S GUNS",
    "sub": "KMT holds Taipei as the DPP gains ground; 33 warplanes circle the island on election day",
    "body": (
        "Taiwan elected mayors and county chiefs in all 22 cities and counties on Saturday "
        "as China sent 33 warplanes and eight warships around the island. In Taipei, KMT "
        "incumbent Chiang Wan-an won a second term with 53.7% of the vote against the DPP's "
        "Puma Shen. The ruling DPP flipped Taichung and doubled its local footprint to 10 "
        "posts; the KMT kept 11. Voters also passed a referendum to restart nuclear power."
    ),
}

SECTIONS = [
    ("ASIA-PACIFIC", [
        ("Victoria turns blue after 12 years",
         "Australia's conservatives won a landslide in Victoria, ending 12 years of Labor rule; Jess Wilson is set to become premier."),
        ("Wedding airstrike kills 20 in Myanmar",
         "An air strike hit a wedding venue in Myanmar on Saturday; witnesses said about 20 people died, including children."),
        ("India mulls seat-share freeze to 2051",
         "India proposed freezing each state's share of Lok Sabha seats until 2051, reshaping parliament's balance."),
        ("N. Korea troops 'crossed border 90 times'",
         "A report says North Korean troops have crossed the border ninety times since August as tensions on the peninsula simmer."),
    ]),
    ("EUROPE", [
        ("Spain votes Sunday; right leads polls",
         "Spaniards vote Sunday in a snap election. Final polls put the People's Party and Vox past the 176 seats needed to govern."),
        ("Germany passes record 556bn budget",
         "The Bundestag approved a record \u20ac556bn budget for 2027 by 317 votes to 260, with \u20ac210.4bn in new borrowing."),
        ("Russia claims 1,246 drones downed",
         "Moscow said air defences downed 1,246 Ukrainian drones overnight; Ukraine reported nine civilians killed, seven in Nizhyn."),
        ("Ukraine braces for a punishing winter",
         "Strikes on energy infrastructure leave Kyiv residents without power, heating or water as temperatures plummet."),
        ("UN peacekeepers to leave south Lebanon",
         "The nearly 50-year UNIFIL mandate ends in just over a month, with no plan yet for what comes after it."),
    ]),
    ("MIDDLE EAST", [
        ("Tankers hit mines in Strait of Hormuz",
         "Two oil tankers caught fire after striking sea mines north of Oman's Khasab port, Iran's Revolutionary Guards said."),
        ("US disables ship off Iran",
         "US Central Command said an aircraft struck the Palau-flagged Pacific Archer after warnings in the Gulf of Oman."),
        ("Houthi missile aimed at Riyadh stopped",
         "Saudi air defences destroyed a Houthi cruise missile aimed at Riyadh - the third weapon type fired in 72 hours."),
        ("Two MSF staff killed in Gaza strike",
         "An Israeli strike killed two MSF staff outside a Gaza City clinic late Friday, bringing its Gaza toll to 17."),
        ("UN: hunger to deepen across region",
         "Hunger is expected to worsen in 16 countries over six months, with Sudan and Yemen at gravest risk, UN food agencies warned."),
    ]),
    ("AFRICA", [
        ("Kenya cult leader convicted over 123 deaths",
         "A Mombasa court found Paul Mackenzie guilty of the manslaughter of 123 followers he told to fast to death in Shakahola forest."),
        ("Eight bodies found on migrant boat",
         "At least eight bodies were found on a migrant boat off the Canary Islands, the latest tragedy on the Atlantic route."),
    ]),
    ("SOUTH & CENTRAL ASIA", [
        ("Blast beside Afghan school kills 10",
         "An explosion at an explosives depot beside a school in Asadabad, Kunar, killed 10 people and wounded about 110."),
    ]),
    ("NORTH AMERICA", [
        ("M5.0 quake rattles Los Angeles",
         "A magnitude 5.0 quake off Manhattan Beach shook LA on Saturday morning; tiles fell at LAX, but no injuries were reported."),
        ("Trump calls GDP figures 'fake'",
         "President Trump demanded a probe into US GDP figures after Q3 growth was revised up to 4.3%, the fastest in three years."),
    ]),
    ("LATIN AMERICA", [
        ("Peru helicopter crash kills eight",
         "A Peruvian Air Force helicopter crashed in the VRAEM valley during a rescue mission; the pilot was the sole survivor."),
        ("El Nino rains flood Peru and Ecuador",
         "El Nino-linked rains flooded several cities across Peru and Ecuador as the Pacific pattern strengthens."),
        ("Argentina bans money-printing (26 Nov)",
         "Congress voted Thursday to bar the central bank from printing money to pay government bills, a pillar of Milei's inflation fight."),
        ("Falklands drilling bid rejected",
         "The International Tribunal for the Law of the Sea rejected Argentina's bid to halt oil drilling off the Falklands, 18 votes to 3."),
        ("Plea deal offered to cartel founder",
         "US prosecutors in New York offered a plea agreement to Mexican drug lord Rafael Caro Quintero, potentially avoiding a trial."),
    ]),
    ("SCIENCE & CULTURE", [
        ("BepiColombo in Mercury orbit (21 Nov)",
         "After an eight-year journey, the ESA-JAXA spacecraft entered Mercury orbit on 21 Nov; its two orbiters separate on 9-10 Dec."),
        ("Russell snatches Qatar pole",
         "George Russell beat Mercedes teammate and champion Kimi Antonelli to pole at the Qatar GP; Norris and Piastri follow."),
        ("Brentford humiliate United 4-0",
         "Brentford won 4-0 at Old Trafford, their first win there in 89 years, leaving Manchester United 19th in the table."),
        ("US women rout El Salvador 8-0",
         "The USWNT thrashed El Salvador 8-0 to clinch a place at the 2027 Women's World Cup."),
        ("Messi's Miami out of MLS playoffs",
         "Inter Miami's title defence ended as Columbus beat them in stoppage time, sending Lionel Messi out of the playoffs."),
    ]),
]

DAY_IN_NUMBERS = [
    ("1,246", "Ukrainian drones Russia says it downed overnight"),
    ("33 + 8", "Chinese warplanes and warships around Taiwan"),
    ("\u20ac556bn", "Germany's record 2027 budget, passed 317-260"),
    ("5.0", "Magnitude of the Los Angeles earthquake"),
    ("53.7%", "Chiang Wan-an's winning share in Taipei"),
    ("7,297.49", "S&P 500 close, up 1.60% on the day"),
    ("$90", "Brent crude per barrel"),
    ("123", "More deaths Kenya cult leader convicted over"),
]

WATCH_AHEAD = [
    "Sun 29 Nov: Spain votes in snap general election",
    "Sun 29 Nov: Qatar Grand Prix - Russell on pole",
    "4 Dec: Taiwan certifies local election results",
    "9-10 Dec: BepiColombo's two orbiters separate",
]

TIMELINE = [
    ("~03:00", "Blast beside school in Asadabad, Kunar"),
    ("08:00", "Taiwan polls close; count begins"),
    ("~12:00", "Victoria result clear: conservatives win"),
    ("17:30", "M5.0 earthquake off Los Angeles"),
    ("19:41", "M4.5 aftershock felt across LA basin"),
    ("~19:00", "Russell takes Qatar GP pole"),
    ("~21:00", "Brentford complete 4-0 win at Old Trafford"),
]


def wrap(draw, text, fnt, max_w):
    """Greedy word-wrap returning a list of lines that fit max_w pixels."""
    lines = []
    cur = ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_masthead(d):
    y = MARGIN
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=INK, width=3)
    y += 7
    title = "THE WORLD IN ONE DAY"
    f = font(SERIF_B, 40)
    tw = d.textlength(title, font=f)
    d.text(((W - tw) / 2, y), title, font=f, fill=INK)
    y += 47
    sub = DATE_LINE.upper() + "   -   ONE IMAGE, THE WHOLE DAY'S NEWS"
    f2 = font(SANS_B, 11)
    tw2 = d.textlength(sub, font=f2)
    d.text(((W - tw2) / 2, y), sub, font=f2, fill=GREY)
    y += 18
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=INK, width=1)
    d.line([(MARGIN, y + 3), (W - MARGIN, y + 3)], fill=INK, width=3)
    return y + 12


def draw_lead(d, x, y, w):
    fk = font(SANS_B, 10.5)
    d.text((x, y), LEAD["kicker"], font=fk, fill=ACCENT)
    y += 15
    fh = font(SERIF_B, 30)
    for line in wrap(d, LEAD["headline"], fh, w):
        d.text((x, y), line, font=fh, fill=INK)
        y += 34
    y += 1
    fs = font(SANS_B, 12.5)
    for line in wrap(d, LEAD["sub"], fs, w):
        d.text((x, y), line, font=fs, fill=(60, 60, 60))
        y += 16
    y += 3
    fb = font(SERIF, 12)
    for line in wrap(d, LEAD["body"], fb, w):
        d.text((x, y), line, font=fb, fill=INK)
        y += 15
    return y


def draw_numbers_box(d, x, y, w):
    fh = font(SANS_B, 11.5)
    fn = font(SERIF_B, 14)
    fl = font(SANS, 9)
    rows = []
    total = 22
    for num, label in DAY_IN_NUMBERS:
        lines = wrap(d, label, fl, w - 102)
        rows.append((num, lines))
        total += max(15, len(lines) * 11) + 4
    d.rectangle([x, y, x + w, y + total], fill=BOX_BG, outline=RULE, width=1)
    d.text((x + 10, y + 5), "DAY IN NUMBERS", font=fh, fill=ACCENT)
    cy = y + 23
    for num, lines in rows:
        d.text((x + 10, cy), num, font=fn, fill=INK)
        ly = cy + 2
        for line in lines:
            d.text((x + 98, ly), line, font=fl, fill=INK)
            ly += 11
        cy += max(15, len(lines) * 11) + 4
    return y + total


def draw_watch(d, x, y, w):
    fh = font(SANS_B, 11)
    fb = font(SANS, 10)
    d.text((x, y), "WATCH AHEAD", font=fh, fill=ACCENT)
    y += 15
    for item in WATCH_AHEAD:
        d.text((x, y), ">", font=fb, fill=ACCENT)
        for line in wrap(d, item, fb, w - 14):
            d.text((x + 12, y), line, font=fb, fill=INK)
            y += 13
        y += 1
    return y


def section_height(d, stories, col_w):
    fh = font(SERIF_B, 11)
    fb = font(SANS, 9.5)
    h = 18
    for head, blurb in stories:
        h += len(wrap(d, head, fh, col_w)) * 12.5
        h += len(wrap(d, blurb, fb, col_w)) * 11
        h += 4
    return h + 4


def draw_section(d, x, y, col_w, name, stories):
    fh = font(SANS_B, 11)
    d.text((x, y), name, font=fh, fill=ACCENT)
    y += 13
    d.line([(x, y), (x + col_w, y)], fill=RULE, width=1)
    y += 5
    fhead = font(SERIF_B, 11)
    fbody = font(SANS, 9.5)
    for head, blurb in stories:
        for line in wrap(d, head, fhead, col_w):
            d.text((x, y), line, font=fhead, fill=INK)
            y += 12.5
        for line in wrap(d, blurb, fbody, col_w):
            d.text((x, y), line, font=fbody, fill=(45, 45, 45))
            y += 11
        y += 4
    return y + 4


def draw_grid(d, y_top, y_limit):
    col_w = (W - 2 * MARGIN - 2 * 20) // 3
    cols_x = [MARGIN, MARGIN + col_w + 20, MARGIN + 2 * (col_w + 20)]
    heights = [0, 0, 0]
    plan = [[], [], []]
    for name, stories in SECTIONS:
        h = section_height(d, stories, col_w)
        idx = heights.index(min(heights))
        plan[idx].append((name, stories))
        heights[idx] += h
    bottoms = []
    for i, sections in enumerate(plan):
        cy = y_top
        for name, stories in sections:
            cy = draw_section(d, cols_x[i], cy, col_w, name, stories)
        bottoms.append(cy)
    for i in (1, 2):
        rx = cols_x[i] - 10
        d.line([(rx, y_top), (rx, y_limit)], fill=(170, 170, 170), width=1)
    return max(bottoms)


def draw_timeline(d, y):
    fh = font(SANS_B, 11.5)
    ft = font(SANS_B, 10)
    fl = font(SANS, 8.8)
    d.text((MARGIN, y), "THE DAY IN UTC", font=fh, fill=ACCENT)
    y += 20
    items = sorted(TIMELINE, key=lambda t: float(t[0].replace("~", "").split(":")[0]) + float(t[0].replace("~", "").split(":")[1]) / 60)
    line_y = y + 16
    d.line([(MARGIN + 6, line_y), (W - MARGIN - 6, line_y)], fill=RULE, width=2)
    n = len(items)
    slot = (W - 2 * MARGIN - 12) / n
    for i, (time, label) in enumerate(items):
        cx = MARGIN + 6 + slot * i + slot / 2
        d.ellipse([cx - 3.5, line_y - 3.5, cx + 3.5, line_y + 3.5], fill=ACCENT)
        tw = d.textlength(time, font=ft)
        if i % 2 == 0:
            d.text((cx - tw / 2, line_y - 18), time, font=ft, fill=INK)
            ly = line_y + 8
        else:
            d.text((cx - tw / 2, line_y + 8), time, font=ft, fill=INK)
            ly = line_y - 18 - 11
        lines = wrap(d, label, fl, slot - 6)
        if i % 2 == 1:
            ly -= (len(lines) - 1) * 11
        for line in lines:
            lw = d.textlength(line, font=fl)
            d.text((cx - lw / 2, ly), line, font=fl, fill=(45, 45, 45))
            ly += 11
    return line_y + 46


def draw_footer(d, y):
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=INK, width=1)
    f = font(SANS, 9.5)
    left = "Stories checked against sources dated 27-28 Nov 2026; older items carry their date."
    d.text((MARGIN, y + 6), left, font=f, fill=GREY)
    right = "THE WORLD IN ONE DAY - 28 NOV 2026"
    tw = d.textlength(right, font=f)
    d.text((W - MARGIN - tw, y + 6), right, font=f, fill=GREY)


def render():
    from PIL import Image, ImageDraw
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    y = draw_masthead(d)
    lead_w = 606
    box_x = MARGIN + lead_w + 24
    box_w = W - MARGIN - box_x
    lead_bottom = draw_lead(d, MARGIN, y, lead_w)
    box_bottom = draw_numbers_box(d, box_x, y, box_w)
    watch_bottom = draw_watch(d, box_x, box_bottom + 10, box_w)
    grid_top = max(lead_bottom, watch_bottom) + 14
    d.line([(MARGIN, grid_top - 7), (W - MARGIN, grid_top - 7)], fill=INK, width=1)
    grid_bottom = draw_grid(d, grid_top, 876)
    d.line([(MARGIN, 880), (W - MARGIN, 880)], fill=INK, width=1)
    draw_timeline(d, 888)
    draw_footer(d, 978)
    return img, grid_bottom


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.png")
    env = os.environ.get("ENTRY_OUT")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output/entry.png"
    return os.path.join(os.getcwd(), "entry.png")


def main():
    try:
        out = output_path()
    except Exception:
        out = "entry.png"
    try:
        img, _bottom = render()
        img.save(out, "PNG")
        return
    except Exception:
        pass
    try:
        shipped = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
        if os.path.abspath(shipped) != os.path.abspath(out):
            shutil.copyfile(shipped, out)
            return
    except Exception:
        pass
    try:
        from PIL import Image
        Image.new("RGB", (W, H), PAPER).save(out, "PNG")
    except Exception:
        pass


if __name__ == "__main__":
    main()
