"""Link preview cards, 1200x630.

Built from the same constants the pages use, so a preview can never contradict
the page it links to. Change an award here and on the page or not at all.
"""
import os

from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs", "og")
FONTS = "/usr/share/fonts/truetype/dejavu"
COND_B = os.path.join(FONTS, "DejaVuSansCondensed-Bold.ttf")
SANS = os.path.join(FONTS, "DejaVuSans.ttf")
SANS_B = os.path.join(FONTS, "DejaVuSans-Bold.ttf")

BG = "#0b0e13"
PANEL = "#171d27"
GOLD = "#ffcf7a"
BLUE = "#8fbcff"
TX = "#e6eaf0"
MUT = "#9aa4b2"

CARDS = {
    "dlffl-week-16.png": {
        "league": "Dewart Lake FFL",
        "week": "Week 16 · Playoffs · 2026",
        "accent": GOLD,
        "headline": "Kent Frenger Lost Week 16 By 35.80 And Made The Final Anyway. He Plays Spencer Lentz For The Title Over The Next Two Weeks.",
        "owner": "The Final · Lentz v Frenger, Weeks 17 and 18",
        "worst": "Worst Owner · Ryan Reed, 71.78",
    },
    "foh-week-16.png": {
        "league": "Friends of Herb",
        "week": "Week 16 · The Final · 2026",
        "accent": BLUE,
        "headline": "Eric Olson Was Gone For Eleven Seasons. He Came Back And Won The Title. Spencer Lentz Finished Second For The Fifth Time.",
        "owner": "Champion · Eric Olson, 119.50 to 100.30",
        "worst": "Worst Owner · Michael Smith, 60.94",
    },
    "dlffl-week-15.png": {
        "league": "Dewart Lake FFL",
        "week": "Week 15 · Playoffs · 2026",
        "accent": GOLD,
        "headline": "DA Outscored Three Of The Four Playoff Teams This Week. He Is Playing For Fifth Place.",
        "owner": "Owner of the Week · Kent Frenger, 171.54",
        "worst": "Worst Owner · Doug Fields, 79.18",
    },
    "foh-week-15.png": {
        "league": "Friends of Herb",
        "week": "Week 15 · Playoffs · 2026",
        "accent": BLUE,
        "headline": "Lentz Has Finished Second Four Times And Never Won. Olson Last Won In 2005. One Drought Ends Monday Night.",
        "owner": "Owner of the Week · Eric Olson, 133.14",
        "worst": "The Final · Lentz v Olson, Week 16",
    },
    "dlffl-week-14.png": {
        "league": "Dewart Lake FFL",
        "week": "Week 14 · 2026",
        "accent": GOLD,
        "headline": "Scott Howard Beat Doug Fields For The First Time In 14 Tries. He Missed The Playoffs Anyway.",
        "owner": "Owner of the Week · Scott Howard, 114.70",
        "worst": "Worst Owner · Doug Fields, 89.34",
    },
    "foh-week-14.png": {
        "league": "Friends of Herb",
        "week": "Week 14 · 2026",
        "accent": BLUE,
        "headline": "Matt Davis Scored More Points Than Anyone In The League This Season. He Missed The Playoffs.",
        "owner": "Owner of the Week · Rahul Pahuja, 147.56",
        "worst": "Worst Owner · Matt Davis, 96.88",
    },
}



def wrap(draw, text, font, width):
    words, lines, line = text.split(), [], ""
    for w in words:
        t = (line + " " + w).strip()
        if draw.textlength(t, font=font) <= width:
            line = t
        else:
            lines.append(line)
            line = w
    if line:
        lines.append(line)
    return lines


def card(name, spec):
    im = Image.new("RGB", (1200, 630), BG)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 1200, 8], fill=spec["accent"])
    d.rectangle([64, 470, 1136, 566], fill=PANEL)

    f_kicker = ImageFont.truetype(SANS_B, 26)
    f_league = ImageFont.truetype(COND_B, 46)
    f_head = ImageFont.truetype(COND_B, 74)
    f_small = ImageFont.truetype(SANS, 25)

    d.text((64, 62), "THE WEEKLY BOOTH", font=f_kicker, fill=MUT)
    d.text((64, 104), spec["league"], font=f_league, fill="#ffffff")
    wk_w = d.textlength(spec["week"], font=f_kicker)
    d.text((1136 - wk_w, 70), spec["week"], font=f_kicker, fill=spec["accent"])

    # shrink a long headline until it clears the award panel (top at 470); 74 px fits three lines
    for size in range(74, 39, -2):
        f_head = ImageFont.truetype(COND_B, size)
        lh = round(size * 84 / 74)
        lines = wrap(d, spec["headline"], f_head, 1072)
        # balance: never leave one short word alone on the last line
        width = 1072
        while len(lines) > 1 and len(lines[-1].split()) < 2 and width > 700:
            width -= 40
            lines = wrap(d, spec["headline"], f_head, width)
        if 196 + len(lines) * lh - (lh - size) <= 452:
            break
    y = 196
    for ln in lines:
        d.text((64, y), ln, font=f_head, fill=TX)
        y += lh

    d.text((88, 486), spec["owner"], font=f_small, fill=spec["accent"])
    d.text((88, 524), spec["worst"], font=f_small, fill=MUT)
    d.text((64, 588), "Gil Prather and Boomer Latour · slentz9090.github.io/weekly-booth",
           font=ImageFont.truetype(SANS, 22), fill=MUT)

    path = os.path.join(OUT, name)
    # 48-colour palette: the card is flat type on a flat ground, so this is visually lossless and a third of the bytes
    im.convert("RGB").quantize(colors=48, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(path, "PNG", optimize=True)
    print("wrote", path, os.path.getsize(path), "bytes,", len(lines), "headline lines")


if __name__ == "__main__":
    import sys
    only = sys.argv[1:]          # e.g. python3 og.py dlffl-week-16.png foh-week-16.png
    for n, s in CARDS.items():
        if not only or n in only:
            card(n, s)
