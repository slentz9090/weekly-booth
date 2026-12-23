"""Index pages and the two teaser files.

The league index pages get a Week 2 card above Week 1 and their bench ledger
swapped for the season-to-date table. The homepage's "This Week" cards get
repointed at Week 2. Everything is a targeted patch of the published HTML so
the Week 1 pages keep their exact markup.
"""
import json
import os
import re

from compute import DATA, load

DOCS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs")
SITE = "https://slentz9090.github.io/weekly-booth"

WK = int(os.environ.get("WEEK", "15"))

HEAD = {
    "dlffl": {
        "league": "Dewart Lake FFL",
        "headline": "DA Outscored Three Of The Four Playoff Teams This Week. He Is Playing For Fifth Place.",
        "accent": "var(--gold)",
        "meta": "12 teams · snake · 0.5 PPR",
        "note": ("Owner of the Week: Kent Frenger, 171.54. "
                 "Worst Owner: Doug Fields, 79.18, with 29.90 left on his bench."),
        "date": "December 22, 2026",
        "sub": "The playoff edition: the Winner's Bracket at the halfway mark, the Toilet Bowl in its own half of the page, five pieces of hardware, the Bench Ledger, and twelve calls graded in public.",
    },
    "foh": {
        "league": "Friends of Herb",
        "headline": "Lentz Has Finished Second Four Times And Never Won. Olson Last Won In 2005. One Drought Ends Monday Night.",
        "accent": "var(--blue)",
        "indexAccent": "var(--gold)",
        "meta": "11 teams · auction · 0.5 PPR",
        "note": ("Owner of the Week: Eric Olson, 133.14. Worst Owner: "
                 "Aron Rogers, 83.90, in a semifinal."),
        "date": "December 22, 2026",
        "sub": "The playoff edition: the Winner's Bracket, the Toilet Bowl in its own half of the page, the Freiermuth Rule, the finalists, and eleven calls graded in public.",
    },
}

EXTRA_CARDS = {
    # published between issues; inserted above the previous week, below the new one
    "foh": [(
        "mnf-week-3.html", "Week 3 · Monday Night Special",
        "Aron Rogers Needs A Bear To Outrun His Own Teammate", "September 28, 2026",
        "Two unbeaten teams, fifteen meetings deep, down to two Chicago Bears running backs on Monday night.",
    )],
}

TEASERS = {
    "dlffl": """IT'S THE PLAYOFFS. Week 15 Booth is up.

Nobody is through. Nobody is dead. Two-week rounds, one week left, and all of it gets settled by Monday night.

WINNER'S BRACKET
Frenger hung 171.54 on the two seed. Cavender is down 59 and needs the week of his life.
Lentz is up 19.04 on Reisert. Gibbs goes last, Monday night in Detroit, and he has topped 30 in three of his last five. Lentz gets Hubbard, JSN and Bowers first. Whoever blinks is done.

TOILET BOWL
DA dropped 151.14 down here. More than three of the four playoff teams. For fifth place.
Hershberger started a QB who was out and had no backup on the roster. Casey still only leads him by 6.36.
Doug Fields has two quarterbacks and has picked the wrong one three weeks running.

Boomer went 6 and 6 and bet against first place again. Go read what he said about you.

{site}/dlffl/week-15.html
""",
    "foh": """THE FINAL IS SET. Lentz vs Olson for the Friends of Herb title.

Lentz: zero titles. Runner-up four times (2009, 2010, 2012, 2022). Third four times. 7 and 11 in the playoffs since 2011. Lost last year's semifinal by 1.68.

Olson: won it in 2005. Lost the 2014 final with 79.40 and was not seen again until this year. First season back and he is playing for it.

Head to head: Lentz 4, Olson 3. Never once with the title on it. Week 4 this year went to Lentz, 144.50 to 87.02.

One drought ends Monday night. Boomer is taking Olson.

WINNER'S BRACKET
Lentz 145.06, Smith 98.44.
Olson 133.14, Rogers 83.90. Rogers was the two seed and put up the lowest score in the league.
Third place: Rogers vs Smith.

TOILET BOWL
Davis started a guy who did not play, for the second week in a row. He lost to Pahuja by 8.12 with 8.50 sitting on his bench.
Jezioro had three bench swaps that each win his game. He made none of them and lost to Dorsch by 10.12.
Kelly hung 124.54 on Turner. Norton had the bye.

{site}/foh/week-15.html
""",
}


def season_table(league, teams_note):
    s = load(f"{league}_season.json")
    rows = sorted(s["owners"].items(), key=lambda kv: -kv[1]["totals"]["benchPoints"])
    trs = []
    for i, (owner, o) in enumerate(rows, 1):
        t = o["totals"]
        trs.append(
            f"<tr><td>{i}</td><th scope=\"row\">{o['display']}</th>"
            f"<td>{t['benchPoints']:.2f}</td>"
            f"<td style=\"text-align:right\">{t['pointsFor']:.2f}</td>"
            f"<td style=\"text-align:right;padding-right:0\">{t['allPlayW']}-{t['allPlayL']}</td></tr>"
        )
    cap = f"Season through Week {WK}: points left on the bench, points scored, and record against the whole league"
    return (
        f'<table class="led"><caption>{cap}</caption><thead><tr>'
        f'<th scope="col"><span class="sr">Rank</span></th><th scope="col">Owner</th>'
        f'<th scope="col">Benched</th><th scope="col">Points</th><th scope="col">All-play</th>'
        f"</tr></thead><tbody>{''.join(trs)}</tbody></table>"
        f'<p class="note">{teams_note}</p>'
    )


def league_index(league):
    path = os.path.join(DOCS, league, "index.html")
    h = open(path, encoding="utf-8").read()
    spec = HEAD[league]
    def mk(href, label, headline, date, sub):
        return (
            f'<section class="mcard"><div class="mc-top"><h3 class="mc-rib" style="color:{spec.get("indexAccent", spec["accent"])}">{label}</h3></div>'
            f'<div class="mc-row win"><span class="mc-name"><a href="{href}">{headline}</a></span>'
            f'<span class="mc-sub">{date}</span></div>'
            f'<p class="mc-note">{sub}</p></section>'
        )
    cards = [mk(f"week-{WK}.html", f"Week {WK}", spec["headline"], spec["date"], spec["sub"])]
    cards += [mk(*c) for c in EXTRA_CARDS.get(league, []) if f'href="{c[0]}"' not in h]
    if f'href="week-{WK}.html"' not in h:
        h = h.replace('<h2 id="issues">Installments</h2>', '<h2 id="issues">Installments</h2>\n' + "\n".join(cards), 1)
    else:
        # the card already exists (a republish): keep its headline in step with HEAD
        h = re.sub(rf'(<a href="week-{WK}\.html">)[^<]*(</a>)', lambda m: m.group(1) + spec["headline"] + m.group(2), h, count=1)
    # swap the Week 1 ledger table for the season table
    note = ("Bench points are your best possible lineup minus the one you turned in. All-play is your record "
            "against every other team every week.")
    h = re.sub(r'<table class="led">.*?</table>', lambda _m: season_table(league, note), h, count=1, flags=re.S)
    dup = f'<p class="note">{note}</p>'
    while dup + dup in h:
        h = h.replace(dup + dup, dup)
    # social tags follow the newest week
    desc = {"dlffl": "Gil and Boomer call the Dewart Lake FFL every week of the 2026 season. Latest: " + spec["headline"].rstrip(".!?") + ".",
            "foh": "Gil and Boomer call Friends of Herb every week of the 2026 season. Latest: " + spec["headline"].rstrip(".!?") + "."}[league]
    h = re.sub(r'(<meta (?:name="description"|property="og:description"|name="twitter:description") content=")[^"]*(")',
               lambda m_: m_.group(1) + desc + m_.group(2), h)
    h = re.sub(r'og/' + league + r'-week-\d+\.png', f'og/{league}-week-{WK}.png', h)
    h = h.replace('<h2 id="season">The Bench Ledger</h2>',
                  '<h2 id="season">The Bench Ledger, Season To Date</h2>', 1)
    # the index pages embed the stylesheet they shipped with, so the Week 2
    # additions have to be injected here too
    if ".led th:nth-child(4){text-align:right" not in h:
      h = h.replace("</style>",
                  ".led th:nth-child(4){text-align:right;padding-right:0}\n"
                  "@media print{.led tbody tr:first-child th,"
                  ".led tbody tr:first-child td{color:#000 !important}}\n</style>", 1)
    open(path, "w", encoding="utf-8").write(h)
    print("patched", path, len(h), "bytes")


def homepage():
    """Disabled 2026-09-28. The root page stays neutral and never lists either league:
    the two leagues are separate audiences and must never link to each other."""
    return
    path = os.path.join(DOCS, "index.html")
    h = open(path, encoding="utf-8").read()
    for league in ("dlffl", "foh"):
        spec = HEAD[league]
        new = (
            f'<section class="mcard"><div class="mc-top"><h3 class="mc-rib" style="color:{spec["accent"]}">'
            f'{spec["league"]} · Week 2</h3></div>'
            f'<div class="mc-row win"><span class="mc-name"><a href="{league}/week-2.html">{spec["headline"]}</a></span>'
            f'<span class="mc-sub">{spec["meta"]}</span></div>'
            f'<p class="mc-note">{spec["note"]}</p>'
            f'<p class="note"><a href="{league}/">All {spec["league"]} installments</a></p></section>'
        )
        pat = re.compile(
            r'<section class="mcard">(?:(?!</section>).)*?' + league + r'/week-[12]\.html.*?</section>', re.S)
        if pat.search(h):
            h = pat.sub(lambda _m: new, h, count=1)
        else:
            print("  homepage: no Week 1 card found for", league)
    open(path, "w", encoding="utf-8").write(h)
    print("patched", path, len(h), "bytes")


def teasers():
    for league, text in TEASERS.items():
        p = os.path.join(DOCS, f"{league}-latest.txt")
        body = text.format(site=SITE)
        assert "—" not in body and " ," not in body
        open(p, "w", encoding="utf-8").write(body)
        print("wrote", p, len(body), "bytes")


if __name__ == "__main__":
    for lg in ("dlffl", "foh"):
        league_index(lg)
    homepage()
    teasers()
