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

WK = int(os.environ.get("WEEK", "16"))

HEAD = {
    "dlffl": {
        "league": "Dewart Lake FFL",
        "headline": "Kent Frenger Lost Week 16 By 35.80 And Made The Final Anyway. He Plays Spencer Lentz For The Title Over The Next Two Weeks.",
        "accent": "var(--gold)",
        "meta": "12 teams · snake · 0.5 PPR",
        "note": ("Owner of the Week: Spencer Lentz, 120.86. "
                 "Worst Owner: Ryan Reed, 71.78, the low score of the week in a round he won."),
        "date": "December 30, 2026",
        "sub": "The final is set: the tale of the tape for Lentz and Frenger, both two-week semifinals, the Toilet Bowl, five pieces of hardware, the Bench Ledger, and twelve calls graded in public.",
    },
    "foh": {
        "league": "Friends of Herb",
        "headline": "Eric Olson Was Gone For Eleven Seasons. He Came Back And Won The Title. Spencer Lentz Finished Second For The Fifth Time.",
        "accent": "var(--blue)",
        "indexAccent": "var(--gold)",
        "meta": "11 teams · auction · 0.5 PPR",
        "note": ("Owner of the Week: Eric Olson, 119.50, the champion. Worst Owner: "
                 "Michael Smith, 60.94, with 73.24 left on his bench."),
        "date": "December 30, 2026",
        "sub": "The last issue of the season: the title game, third place, the Toilet Bowl, the Freiermuth Rule, the final Bench Ledger, and the last eleven calls graded in public.",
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
    "dlffl": """THE FINAL IS SET!!!! Week 16 Booth is up.

Lentz vs Frenger for the Dewart Lake title. Two weeks, Weeks 17 and 18, and it starts Thursday night.

Lentz: four titles, none since 2019. A fifth ties Casey for the most ever.
Frenger: defending champ, trying to go back to back. Only Casey has done that.
They have played 28 times and for the title once. Their one two-week game in the Winner's Bracket went to Frenger by 47.
Hubbard, JSN and Bowers on one side. Walker, Chase and Caleb Williams on the other. Higgins and Chase are both in Thursday night's game.

WINNER'S BRACKET
Frenger 262.24, Cavender 238.80. Cavender won the week by 35.80 and left Samaje Perine's 33.10 on his bench. He lost the round by 23.44.
Lentz 253.26, Reisert 202.46.
Third place: Cavender vs Reisert.

TOILET BOWL
DA put up 259.24 over two weeks, more than Lentz, and beat Fields by 96.
Reed had the lowest score in the league and advanced anyway.
Casey started a tight end and a kicker who scored zero and still beat Hershberger.
Mama Beth benched Mahomes for a QB she signed this week and was right by 10.68.

Boomer went 1 and 11 and still picked against Lentz in the final. Go read what he said about you.

{site}/dlffl/week-16.html
""",
    "foh": """WE HAVE A CHAMPION. Eric Olson wins the Friends of Herb title.

Olson 119.50, Lentz 100.30.

Olson: first title since 2005. Gone eleven seasons, came back, took the three seed and won the whole thing. Josh Allen 32.14.

Lentz: second place for the fifth time (2009, 2010, 2012, 2022, 2026). Nine top-three finishes, zero titles. 0 and 3 in finals since 2011. He cut Mahomes, benched Lawrence and started Cam Ward, who scored 8.50. Boomer had a lot to say about it.

Third place: Rogers 137.92, Smith 60.94. Smith's bench outscored his lineup, 100.08 to 60.94.

TOILET BOWL
Pahuja beat the defending champ by 31.48.
Davis finished with the most points in the league and no playoff spot.
Jezioro started two guys who did not play and left 43.80 on his bench.
Kelly had two kickers who combined for minus 2. Turner had the bye.

Boomer called the final in ink and finishes the year 81 and 83. Last Booth of the season.

{site}/foh/week-16.html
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
