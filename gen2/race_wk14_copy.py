"""Week 14 THE RACE, the last one: the playoff cut. FantasyPros League Analyzer pulled from Spencer's
Chrome on 2026-12-16 (evening), after ESPN rolled Week 14; both leagues confirmed at a four-team playoff
field (playoffsTeam 4) and synced to the final regular season records. Run from the repo root to write
docs/data/<league>_race_wk14.json.
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DL_ROWS = [  # owner, team, w, l, projW, projL, rank, playoffs, title
    ("Spencer Lentz", "Balls Deep", 11, 3, 11, 3, 1, "100%", "41%"),
    ("Geoff Cavender", "Hawk Tua Tagovailoa", 9, 5, 9, 5, 2, "100%", "21%"),
    ("Kent Frenger", "Berlin Blitz", 8, 6, 8, 6, 3, "100%", "26%"),
    ("Scott Reisert", "Simba St. Gibbs Lion Kings", 8, 6, 8, 6, 4, "100%", "12%"),
    ("Scott Howard", "The Scranton Strangler", 8, 6, 8, 6, 5, "0%", "0%"),
    ("Adam Calvelage", "An alBum Cover", 8, 6, 8, 6, 6, "0%", "0%"),
    ("DA", "DA The Badenov's", 7, 7, 7, 7, 7, "0%", "0%"),
    ("Doug Fields", "Cosby Copperheads", 7, 7, 7, 7, 8, "0%", "0%"),
    ("Adam Hershberger", "Holy Rollers", 6, 8, 6, 8, 9, "0%", "0%"),
    ("Casey Couture", "One Under akaThe Mulligan", 6, 8, 6, 8, 10, "0%", "0%"),
    ("Ryan Reed", "BearDown", 4, 10, 4, 10, 11, "0%", "0%"),
    ("Mama Beth", "Momma's Boys", 2, 12, 2, 12, 12, "0%", "0%"),
]
FOH_ROWS = [
    ("Spencer Lentz", "Balls Deep", 10, 3, 10, 3, 1, "100%", "39%"),
    ("Aron Rogers", "Kim Jong Un Pleasure Squad", 9, 4, 9, 4, 2, "100%", "26%"),
    ("Eric Olson", "Colorado Narcoleptic Kestrels", 9, 4, 9, 4, 3, "100%", "21%"),
    ("Michael Smith", "Midget Grinders", 9, 4, 9, 4, 4, "100%", "14%"),
    ("Matt Davis", "Dallas Dawgs", 8, 5, 8, 5, 5, "0%", "0%"),
    ("Rahul Pahuja", "Pack Up", 8, 5, 8, 5, 6, "0%", "0%"),
    ("Bob Dorsch", "WPB Steel City", 6, 7, 6, 7, 7, "0%", "0%"),
    ("Aaron Jezioro", "| croup", 4, 8, 4, 8, 8, "0%", "0%"),
    ("Ryan Kelly", "Old Man Smashers", 3, 9, 3, 9, 9, "0%", "0%"),
    ("Michael Turner", "Napoleon's Army", 2, 10, 2, 10, 10, "0%", "0%"),
    ("Billy Norton", "I Loved You Tom Brady", 2, 11, 2, 11, 11, "0%", "0%"),
]
K = ("owner", "team", "w", "l", "projW", "projL", "projRank", "playoffs", "title")
SRC = "FantasyPros League Analyzer, pulled after ESPN rolled Week 14 (2026-12-16)"
DL = {"league": "dlffl", "week": 14, "spots": 4, "weeksLeft": 0, "rounds": "two weeks each, Weeks 15 to 18",
      "source": SRC, "teams": [dict(zip(K, r)) for r in DL_ROWS],
      "bracket": [["Spencer Lentz", "Scott Reisert"], ["Geoff Cavender", "Kent Frenger"]]}
FOH = {"league": "foh", "week": 14, "spots": 4, "weeksLeft": 0, "rounds": "one week each, Weeks 15 and 16",
       "source": SRC, "teams": [dict(zip(K, r)) for r in FOH_ROWS],
       "bracket": [["Spencer Lentz", "Michael Smith"], ["Aron Rogers", "Eric Olson"]]}

INTRO = ("THE RACE, final edition. The regular season is over and the four playoff teams are set. "
         "FantasyPros simulated the playoffs from every roster as it stands after Week 14. Below is every "
         "team's chance to win the title, then the bracket.")
CAP = "After Week 14: the playoff field and each team's chance to win the title, by FantasyPros, in order of finish"

DL_COPY = {
    "gilIntro": INTRO,
    "tiles": [
        ["4", "teams finished 8 and 6. Season points put Kent Frenger third and Scott Reisert fourth, and left Scott Howard and Adam Calvelage out."],
        ["28.58", "is how many season points Scott Howard finished behind Scott Reisert for the last spot, after winning six straight."],
        ["0.84", "is the margin of the game that put Reisert in. A Reisert loss puts Howard in the playoffs."],
    ],
    "caption": CAP,
    "gilAfter": "The semifinals are Spencer Lentz against Scott Reisert and Geoff Cavender against Kent Frenger, two weeks each, Weeks 15 and 16 added together. The final is Weeks 17 and 18. By FantasyPros, the chances to win the title are Lentz 41%, up from 36%, Frenger 26%, the same as last week, Cavender 21%, up from 16%, and Reisert 12%, up from 9%. Scott Howard and Adam Calvelage finished 8 and 6 and are out on season points. DA finished 7 and 7 with the third-most points in the league, 1,609.12, and is out.",
    "boomer1": "Look at the second seed. Geoff Cavender, 9 and 5, with 1,464.00 points. That is the seventh-most in a twelve-team league. Six teams outscored the two seed, Gil. DA outscored him by 145.12 and finished 7 and 7. Cavender did not climb the standings this year. The standings came down and got him.",
    "gilFair": "In fairness to Geoff Cavender, nine wins is nine wins, the schedule is the same length for everyone, and he won the game he had to win this week. It is his first playoff appearance in this league on record. Kent Frenger, the third seed, is the defending champion and has the second-most points in the league, 1,694.60. Frenger has won all three of their meetings.",
    "boomer2": "So the two seed draws the defending champion, who has 230.60 more points than he does and has never lost to him. Welcome to the playoffs, Geoff. And Scotty Reisert, who got in by 0.84 with a perfect lineup and a running back he signed that week, gets the first-place team for two weeks. FantasyPros gives him a 12% chance to win the title. He had about that much margin for error this week and it held. And first place gets two weeks to show it has more than two players.",
}
FOH_COPY = {
    "gilIntro": INTRO,
    "tiles": [
        ["1.10", "is how many more points Matt Davis scored this season than the first seed. Davis led the league with 1,682.38 and finished fifth."],
        ["3", "teams finished 9 and 4 behind Spencer Lentz. Season points put Aron Rogers second, Eric Olson third and Michael Smith fourth."],
        ["7th", "is where Michael Smith ranks in season points, 1,431.72. He is the fourth seed."],
    ],
    "caption": CAP,
    "gilAfter": "The semifinals are Spencer Lentz against Michael Smith and Aron Rogers against Eric Olson, one week each, in Week 15. The final is Week 16. By FantasyPros, the chances to win the title are Lentz 39%, up from 28%, Rogers 26%, down from 31%, Olson 21%, up from 8%, and Smith 14%, up from 5%. Matt Davis and Rahul Pahuja finished 8 and 5 and are out. Davis's chance to win the title, by FantasyPros, was 22% a week ago.",
    "boomer1": "Three of the four playoff teams are not in the top three in points. Read that again. First in points, Matt Davis, home. Third in points, Rahul Pahuja, home. Seventh in points, Michael Smith, in the bracket and feeling fine. Smith's score lost to seven of the other nine teams that played this week and he won his game, because one of the two under him was the one he drew. He has done that two weeks running.",
    "gilFair": "In fairness to Michael Smith, he is 9 and 4, he beat Spencer Lentz twice this season, and he won this league in 2020. In fairness to Matt Davis, a win this week would have made him the second seed, and his best possible lineup would still have lost to Eric Olson by 0.66.",
    "boomer2": "And the first-place team gets Smith. Spencer Lentz is 0 and 2 against him this year. He has a shelf full of top-three finishes in this league and no titles. Nobody has ever asked him to stand in the middle. FantasyPros says 39% to win the title, which also means 61% that the title column stays empty.",
}

if __name__ == "__main__":
    for lg, data in (("dlffl", DL), ("foh", FOH)):
        with open(os.path.join(ROOT, "docs", "data", "%s_race_wk14.json" % lg), "w") as f:
            json.dump(data, f, indent=1)
        print("wrote", lg)
