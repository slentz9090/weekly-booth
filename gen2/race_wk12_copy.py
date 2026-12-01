"""Week 12 THE RACE: data and copy. FantasyPros League Analyzer pulled from Spencer's Chrome after ESPN
rolled Week 12 (2026-12-01, morning); both leagues confirmed at a four-team playoff field and already
synced to the Week 12 records. Run from the repo root to write docs/data/<league>_race_wk12.json.
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DL_ROWS = [  # owner, team, w, l, projW, projL, rank, playoffs, title
    ("Spencer Lentz", "Balls Deep", 10, 2, 11, 3, 1, "100%", "42%"),
    ("Geoff Cavender", "Hawk Tua Tagovailoa", 8, 4, 9, 5, 2, "89%", "13%"),
    ("Kent Frenger", "Berlin Blitz", 7, 5, 8, 6, 3, "78%", "25%"),
    ("Scott Reisert", "Simba St. Gibbs Lion Kings", 7, 5, 8, 6, 4, "63%", "9%"),
    ("DA", "DA The Badenov's", 6, 6, 7, 7, 5, "28%", "5%"),
    ("Scott Howard", "The Scranton Strangler", 6, 6, 7, 7, 6, "20%", "3%"),
    ("Adam Calvelage", "An alBum Cover", 6, 6, 7, 7, 7, "9%", "1%"),
    ("Doug Fields", "Cosby Copperheads", 6, 6, 7, 7, 8, "9%", "1%"),
    ("Casey Couture", "One Under akaThe Mulligan", 6, 6, 7, 7, 9, "4%", "<1%"),
    ("Adam Hershberger", "Holy Rollers", 5, 7, 6, 8, 10, "0%", "0%"),
    ("Ryan Reed", "BearDown", 4, 8, 5, 9, 11, "0%", "0%"),
    ("Mama Beth", "Momma's Boys", 1, 11, 2, 12, 12, "0%", "0%"),
]
FOH_ROWS = [
    ("Spencer Lentz", "Balls Deep", 9, 2, 10, 4, 1, ">99%", "27%"),
    ("Matt Davis", "Dallas Dawgs", 8, 3, 9, 5, 2, "95%", "28%"),
    ("Aron Rogers", "Kim Jong Un Pleasure Squad", 8, 3, 9, 5, 3, "88%", "21%"),
    ("Eric Olson", "Colorado Narcoleptic Kestrels", 8, 3, 9, 5, 4, "75%", "16%"),
    ("Rahul Pahuja", "Pack Up", 6, 5, 7, 7, 5, "27%", "8%"),
    ("Michael Smith", "Midget Grinders", 7, 4, 7, 7, 6, "15%", "1%"),
    ("Bob Dorsch", "WPB Steel City", 5, 6, 6, 8, 7, "0%", "0%"),
    ("Aaron Jezioro", "| croup", 4, 7, 5, 9, 8, "0%", "0%"),
    ("Ryan Kelly", "Old Man Smashers", 2, 8, 3, 11, 9, "0%", "0%"),
    ("Billy Norton", "I Loved You Tom Brady", 2, 9, 3, 11, 10, "0%", "0%"),
    ("Michael Turner", "Napoleon's Army", 1, 10, 2, 12, 11, "0%", "0%"),
]
K = ("owner", "team", "w", "l", "projW", "projL", "projRank", "playoffs", "title")
SRC = "FantasyPros League Analyzer, pulled after ESPN rolled Week 12 (2026-12-01)"
DL = {"league": "dlffl", "week": 12, "spots": 4, "weeksLeft": 2, "rounds": "two weeks each, Weeks 15 to 18",
      "source": SRC, "teams": [dict(zip(K, r)) for r in DL_ROWS],
      "seedsToday": ["Spencer Lentz", "Geoff Cavender", "Kent Frenger", "Scott Reisert"],
      "bracket": [["Spencer Lentz", "Scott Reisert"], ["Geoff Cavender", "Kent Frenger"]]}
FOH = {"league": "foh", "week": 12, "spots": 4, "weeksLeft": 2, "rounds": "one week each, Weeks 15 and 16",
       "source": SRC, "teams": [dict(zip(K, r)) for r in FOH_ROWS],
       "seedsToday": ["Spencer Lentz", "Matt Davis", "Aron Rogers", "Eric Olson"],
       "bracket": [["Spencer Lentz", "Eric Olson"], ["Matt Davis", "Aron Rogers"]]}

INTRO = ("THE RACE, through the playoff cut. Two weeks left in the regular season and four playoff spots. "
         "FantasyPros simulated the rest of the season from every roster as it stands after Week 12. Below is every "
         "team's chance to make the playoffs and its chance to win the title, then the bracket if the season ended today.")
CAP = "After Week 12: chance to make the playoffs and chance to win the title, by FantasyPros, ranked by its projected finish"

DL_COPY = {
    "gilIntro": INTRO,
    "tiles": [
        ["4", "playoff spots. Two-week rounds, Weeks 15 to 18. Seeding ties go to total points."],
        ["5", "teams at 6 and 6, one game behind the last two playoff spots: Scott Howard, DA, Adam Calvelage, Doug Fields and Casey Couture."],
        ["7 and 5", "is the record of both Kent Frenger and Scott Reisert, third and fourth. They play each other Sunday."],
    ],
    "caption": CAP,
    "gilAfter": "Spencer Lentz is 10 and 2 and has clinched a playoff spot. FantasyPros has him at 42% to win the title. By FantasyPros, chances to make the playoffs moved like this: Geoff Cavender 92% to 89%, Kent Frenger 88% to 78%, Scott Reisert 35% to 63%, DA 49% to 28%, Scott Howard 10% to 20%, Adam Calvelage 23% to 9%, Doug Fields 2% to 9% and Casey Couture 1% to 4%. Reisert took the fourth spot from DA, and Frenger's chance to win the title, by FantasyPros, is still 25%, second in the league. If the season ended today: Spencer Lentz against Scott Reisert, Geoff Cavender against Kent Frenger, two weeks a round.",
    "boomer1": "Five teams at 6 and 6. Five. They should take a number. Add up their chances to make the playoffs, by FantasyPros, and you get 70%, and all of it depends on what Kent Frenger and Scott Reisert leave behind. Meanwhile Kent Frenger has lost three straight and is still 25% to win the title, by FantasyPros. FantasyPros looks at Kent the way I look at a restaurant that gave me food poisoning once. I know what happened. I am still going back.",
    "gilFair": "In fairness to the five at 6 and 6, the order among them is set by season points, and Scott Howard leads that count with 1,377.66, ahead of DA at 1,360.40, Adam Calvelage at 1,293.12, Doug Fields at 1,209.94 and Casey Couture at 1,143.46. Kent Frenger and Scott Reisert play each other Sunday, so one of them takes a sixth loss and comes back to the pack. Adam Hershberger at 5 and 7, Ryan Reed at 4 and 8 and Mama Beth at 1 and 11 are all at 0%, by FantasyPros.",
    "boomer2": "DA was in the fourth playoff spot a week ago with a 1.88-point lead in the tiebreaker. He lost by 96.90. The lead is gone, Gil, the spot is gone, and now he is a game back and 42.20 points behind Reisert besides. And Scott Howard, who lost his first four games of the year, is 20% to make the playoffs, by FantasyPros, with four straight wins and the most points of anybody in that pack. He plays Casey Couture on Sunday. One of those two walks out at 7 and 6 and the other one needs a miracle.",
}
FOH_COPY = {
    "gilIntro": INTRO,
    "tiles": [
        ["4", "playoff spots. One-week rounds, Weeks 15 and 16. Seeding ties go to total points."],
        ["3", "teams at 8 and 3, one game behind the leader: Matt Davis, Aron Rogers and Eric Olson."],
        ["5", "teams eliminated: Bob Dorsch, Aaron Jezioro, Ryan Kelly, Billy Norton and Michael Turner."],
    ],
    "caption": CAP,
    "gilAfter": "Spencer Lentz is 9 and 2 and better than 99% to make the playoffs, by FantasyPros, at 27% to win the title. Matt Davis rose from 84% to 95% to make the playoffs and from 24% to 28% to win the title, by FantasyPros, the best title chance in the league. By FantasyPros, Aron Rogers rose from 78% to 88% to make the playoffs and Eric Olson from 60% to 75%, while Rahul Pahuja fell from 51% to 27% with a second straight loss and Michael Smith from 29% to 15%. Bob Dorsch is 5 and 6 and cannot finish better than 7 and 6, and four teams already have eight wins, so he is out. If the season ended today: Spencer Lentz against Eric Olson, Matt Davis against Aron Rogers, one week a round.",
    "boomer1": "Bob Dorsch scored 201.30 and FantasyPros moved his chance to make the playoffs from under 1% to zero. He put up the biggest number this league has on record and the math got worse. And look at the top. Spencer Lentz is in first place and Matt Davis has the better chance to win the title, 28% to 27%, by FantasyPros. Davis also passed him in season points this week, 1,491.36 to 1,474.46, and points break ties. First place has company, and the company brought luggage.",
    "gilFair": "In fairness to Rahul Pahuja, he is 6 and 5 with the fourth-most points in the league, 1,369.74, more than Eric Olson, who is 8 and 3 and holds the fourth spot. Pahuja plays Olson on Sunday. If Pahuja wins that and wins again in Week 14 while Olson loses both and Smith loses at least once, Pahuja and Olson tie at 8 and 5 and points decide it. Michael Smith is 7 and 4 and a game closer, but he has 1,246.46 points, the fewest of the six teams still alive.",
    "boomer2": "So Rahul needs to beat the man he is chasing, then win again, then have that man lose again, and Smith has to lose one too. That is four things. Rahul lost by 90.76 this week to a team that was 4 and 6 and had scored 69 the week before. Smith is closer in the standings and FantasyPros gives him the smaller chance to make the playoffs, 15% to Rahul's 27%, because Smith plays the first-place team on Sunday and has fewer points than Bob Dorsch, who is out. Two men, one door, and neither one has the key.",
}

if __name__ == "__main__":
    for lg, data in (("dlffl", DL), ("foh", FOH)):
        with open(os.path.join(ROOT, "docs", "data", "%s_race_wk12.json" % lg), "w") as f:
            json.dump(data, f, indent=1)
        print("wrote", lg)
