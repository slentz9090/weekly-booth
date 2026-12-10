"""Week 13 THE RACE: data and copy. FantasyPros League Analyzer pulled from Spencer's Chrome on
2026-12-09 (evening), after ESPN rolled Week 13; both leagues confirmed at a four-team playoff field
(playoffsTeam 4) and synced to the Week 13 records. Run from the repo root to write
docs/data/<league>_race_wk13.json.
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DL_ROWS = [  # owner, team, w, l, projW, projL, rank, playoffs, title
    ("Spencer Lentz", "Balls Deep", 10, 3, 11, 3, 1, "100%", "36%"),
    ("Kent Frenger", "Berlin Blitz", 8, 5, 8, 6, 2, ">99%", "26%"),
    ("Geoff Cavender", "Hawk Tua Tagovailoa", 8, 5, 8, 6, 3, "75%", "16%"),
    ("Scott Reisert", "Simba St. Gibbs Lion Kings", 7, 6, 8, 6, 4, "50%", "9%"),
    ("Scott Howard", "The Scranton Strangler", 7, 6, 7, 7, 5, "31%", "5%"),
    ("Adam Calvelage", "An alBum Cover", 7, 6, 7, 7, 6, "25%", "4%"),
    ("Doug Fields", "Cosby Copperheads", 7, 6, 7, 7, 7, "19%", "3%"),
    ("DA", "DA The Badenov's", 6, 7, 7, 7, 8, "0%", "0%"),
    ("Adam Hershberger", "Holy Rollers", 6, 7, 6, 8, 9, "0%", "0%"),
    ("Casey Couture", "One Under akaThe Mulligan", 6, 7, 6, 8, 10, "0%", "0%"),
    ("Ryan Reed", "BearDown", 4, 9, 4, 10, 11, "0%", "0%"),
    ("Mama Beth", "Momma's Boys", 2, 11, 2, 12, 12, "0%", "0%"),
]
FOH_ROWS = [
    ("Spencer Lentz", "Balls Deep", 9, 3, 10, 4, 1, "100%", "28%"),
    ("Aron Rogers", "Kim Jong Un Pleasure Squad", 9, 3, 9, 5, 2, "100%", "31%"),
    ("Matt Davis", "Dallas Dawgs", 8, 4, 9, 5, 3, "82%", "22%"),
    ("Michael Smith", "Midget Grinders", 8, 4, 9, 5, 4, "50%", "5%"),
    ("Eric Olson", "Colorado Narcoleptic Kestrels", 8, 4, 8, 6, 5, "49%", "8%"),
    ("Rahul Pahuja", "Pack Up", 7, 5, 8, 6, 6, "18%", "5%"),
    ("Bob Dorsch", "WPB Steel City", 6, 6, 6, 8, 7, "0%", "0%"),
    ("Aaron Jezioro", "| croup", 4, 8, 5, 9, 8, "0%", "0%"),
    ("Ryan Kelly", "Old Man Smashers", 3, 8, 3, 11, 9, "0%", "0%"),
    ("Billy Norton", "I Loved You Tom Brady", 2, 10, 2, 12, 10, "0%", "0%"),
    ("Michael Turner", "Napoleon's Army", 1, 10, 2, 12, 11, "0%", "0%"),
]
K = ("owner", "team", "w", "l", "projW", "projL", "projRank", "playoffs", "title")
SRC = "FantasyPros League Analyzer, pulled after ESPN rolled Week 13 (2026-12-09)"
DL = {"league": "dlffl", "week": 13, "spots": 4, "weeksLeft": 1, "rounds": "two weeks each, Weeks 15 to 18",
      "source": SRC, "teams": [dict(zip(K, r)) for r in DL_ROWS],
      "seedsToday": ["Spencer Lentz", "Kent Frenger", "Geoff Cavender", "Scott Reisert"],
      "bracket": [["Spencer Lentz", "Scott Reisert"], ["Kent Frenger", "Geoff Cavender"]]}
FOH = {"league": "foh", "week": 13, "spots": 4, "weeksLeft": 1, "rounds": "one week each, Weeks 15 and 16",
       "source": SRC, "teams": [dict(zip(K, r)) for r in FOH_ROWS],
       "seedsToday": ["Spencer Lentz", "Aron Rogers", "Matt Davis", "Eric Olson"],
       "bracket": [["Spencer Lentz", "Eric Olson"], ["Aron Rogers", "Matt Davis"]]}

INTRO = ("THE RACE, at the playoff cut. One week left in the regular season and four playoff spots. "
         "FantasyPros simulated the rest of the season from every roster as it stands after Week 13. Below is every "
         "team's chance to make the playoffs and its chance to win the title, then the bracket if the season ended today.")
CAP = "After Week 13: chance to make the playoffs and chance to win the title, by FantasyPros, ranked by its projected finish"

DL_COPY = {
    "gilIntro": INTRO,
    "tiles": [
        ["3", "playoff spots left for six teams. Spencer Lentz has clinched the first seed. Two-week rounds, Weeks 15 to 18."],
        ["4", "teams at 7 and 6, one game behind second and third: Scott Reisert, Scott Howard, Adam Calvelage and Doug Fields. Season points break the ties."],
        ["0 and 13", "is Scott Howard's record against Doug Fields. They play Sunday, and the winner finishes 8 and 6."],
    ],
    "caption": CAP,
    "gilAfter": "Spencer Lentz is 10 and 3 and has clinched the first seed. FantasyPros has him at 36% to win the title, down from 42%. By FantasyPros, chances to make the playoffs moved like this: Kent Frenger 78% to better than 99%, Geoff Cavender 89% to 75%, Scott Reisert 63% to 50%, Scott Howard 20% to 31%, Adam Calvelage 9% to 25% and Doug Fields 9% to 19%. By FantasyPros, DA's chance to make the playoffs fell from 28% to 0% and Casey Couture's from 4% to 0%. DA, Adam Hershberger, Casey Couture, Ryan Reed and Mama Beth are eliminated. If the season ended today: Spencer Lentz against Scott Reisert, Kent Frenger against Geoff Cavender, two weeks a round.",
    "boomer1": "Geoff Cavender is 8 and 5 and in third place, and FantasyPros still only gives him a 75% chance to make the playoffs. You know why? Because FantasyPros can count. Six teams have outscored him this season. He has 1,354.02 points, which is fewer than DA, and DA is eliminated. If Geoff wins Sunday he is in, period. If he loses he is 8 and 6 with fewer points than three of the four teams at 7 and 6, and all four of them are standing behind him with a crowbar.",
    "gilFair": "In fairness to Geoff Cavender, a win over Casey Couture on Sunday puts him in no matter what anyone else does, and the same is true of Kent Frenger against Spencer Lentz. Among the four teams at 7 and 6, season points set the order: Scott Reisert 1,505.42, Scott Howard 1,458.08, Adam Calvelage 1,389.72 and Doug Fields 1,331.58. Howard and Fields play each other, so one of them finishes 8 and 6 and the other is 7 and 7.",
    "boomer2": "Scott Howard started this season 0 and 4. He has won five straight. He is one win from 8 and 6, and the man in his way is Doug Fields, who has played him thirteen times and beaten him thirteen times. Not most of them, Gil. All of them. Thirteen tries, thirteen losses, and now the fourteenth one is to stay alive. FantasyPros gives Howard a 31% chance to make the playoffs. Howard's own history against Doug gives him zero for thirteen.",
}
FOH_COPY = {
    "gilIntro": INTRO,
    "tiles": [
        ["2", "playoff spots left for four teams. Spencer Lentz and Aron Rogers are in at 9 and 3. One-week rounds, Weeks 15 and 16."],
        ["3", "teams at 8 and 4: Matt Davis, Eric Olson and Michael Smith. Olson plays Davis on Sunday, and the loser is 8 and 5."],
        ["81.90", "is the lead Spencer Lentz holds over Aron Rogers in season points, which decides the first seed if they finish level."],
    ],
    "caption": CAP,
    "gilAfter": "Spencer Lentz and Aron Rogers are 9 and 3 and have clinched playoff spots. Rogers has the best chance to win the title, 31%, by FantasyPros, up from 21%, with Lentz at 28% and Matt Davis at 22%, down from 28%. By FantasyPros, chances to make the playoffs moved like this: Davis 95% to 82%, Eric Olson 75% to 49%, Michael Smith 15% to 50% and Rahul Pahuja 27% to 18%. Bob Dorsch, Aaron Jezioro, Ryan Kelly, Billy Norton and Michael Turner are eliminated. If the season ended today: Spencer Lentz against Eric Olson, Aron Rogers against Matt Davis, one week a round.",
    "boomer1": "Michael Smith scored 89.02 this week. He beat two teams in the whole league with it, and one of them was the first-place team, so his chance to make the playoffs went from 15% to 50%, by FantasyPros. That is the biggest jump on the board, Gil, and he made it on the eighth-best score of the ten teams that played. Smith showed up with the eighth-best score of ten and the first-place team waved him through.",
    "gilFair": "In fairness to Michael Smith, he is 8 and 4 and hosts Ryan Kelly, who is 3 and 8, while Eric Olson and Matt Davis play each other. Davis has the most points in the league, 1,585.50, so he wins any tie on points. Olson has 1,403.20 and Smith 1,335.48. Rahul Pahuja is 7 and 5 with 1,485.66, more points than Olson or Smith, and needs a win over Aron Rogers, a Michael Smith loss, and then the points at 8 and 5.",
    "boomer2": "Eric Olson has played Matt Davis nine times and won eight. Eight and one against the man with the most points in the league. And he might need every bit of it, because the loser of that game is 8 and 5 and sweating out Michael Smith against a 3 and 8 team. Meanwhile Rahul has more points than both of them and needs help from two directions. Rahul lost in Week 11 and lost in Week 12, and those two Sundays are the whole gap.",
}

if __name__ == "__main__":
    for lg, data in (("dlffl", DL), ("foh", FOH)):
        with open(os.path.join(ROOT, "docs", "data", "%s_race_wk13.json" % lg), "w") as f:
            json.dump(data, f, indent=1)
        print("wrote", lg)
