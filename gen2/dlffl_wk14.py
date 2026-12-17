"""Dewart Lake FFL, Week 14, the last week of the regular season. Editorial.

Boomer runs SCORCHING (standing). Gil is the straight man. Nobody is safe, Spencer gets no alibis and
never gloats, clean language on the page, roast cap and Gil defenses apply. Mama Beth and DA, never
"Mother" or "Dad". Mama Beth is never the headline, Worst Owner or Boomer's jab target (standing rule,
2026-11-03). No new segment: THE RACE (final edition, the playoff cut) after the Scoreboard. No series
line on the cards, no Owner Spotlight. The copy never says or implies who writes the Booth.

Outlier engine, Week 14. HEADLINE: Scott Howard beat Doug Fields for the first time in 14 meetings and
missed the playoffs on season points; the spot went to Scott Reisert, who won by 0.84 over Adam
Hershberger, who had Jameson Williams's 31.50 on his bench. PROMOTE: Casey Couture benched Baker
Mayfield's 31.24 and lost by 14.54. Verified against dlffl_wk14_facts.json, dlffl_season.json,
dlffl_race_wk14.json and gen2/data with Week 14 appended.
"""
import json
import os

import booth
import race
import custer_wk14
from booth import award, boomer, calls_list, gil, graded_list, jump, ledger, mcard
from compute import DATA, by_owner, ledger_rows, load

FACTS = load("dlffl_wk14_facts.json")
SEASON = load("dlffl_season.json")
T = by_owner(FACTS)
SCALE = max(t["score"] + t["left"] for t in FACTS["perTeam"])

OWNER_OF_WEEK = "Owner of the Week · Scott Howard, 114.70"
WORST_OWNER = "Worst Owner · Doug Fields, 89.34"

NAV = (
    '<nav class="nav" aria-label="Sections"><ul>'
    '<li><a href="#custer" style="background:#d4a640;color:#1a1408;border-color:#d4a640;font-weight:600">The Custer Awards &#8595;</a></li>'
    '<li><a href="#board">The Scoreboard</a></li>'
    '<li><a href="#race">The Race</a></li>'
    '<li><a href="#calls">On The Record</a></li>'
    '<li><a href="#hardware">The Hardware</a></li>'
    '<li><a href="#ledger">The Bench Ledger</a></li>'
    '<li><a href="#wire">The Waiver Wire</a></li>'
    '<li><a href="#next">The Playoffs</a></li>'
    '</ul></nav>'
)

HEADLINE = "Scott Howard Beat Doug Fields For The First Time In 14 Tries. He Missed The Playoffs Anyway."
DEK = (
    "Howard won his sixth straight with a perfect lineup, finished 8 and 6, and lost the last playoff spot on season points to Scott Reisert, who won his game by 0.84. Adam Hershberger had Jameson Williams's 31.50 on his bench in that game. Casey Couture benched a quarterback who scored 31.24. Geoff Cavender is the second seed with the seventh-most points in the league. The semifinals are Spencer Lentz against Reisert and Cavender against Kent Frenger. Boomer went 7 and 5."
)
META = (
    "Gil and Boomer call Week 14 of the Dewart Lake FFL: Scott Howard beats Doug Fields for the first time in 14 meetings and misses the playoffs on points, Scott Reisert gets in by 0.84, and the four-team bracket is set."
)


def card_rows(win_owner, lose_owner):
    w, l = T[win_owner], T[lose_owner]
    return (
        {"team": w["name"], "owner": SEASON["owners"][win_owner]["display"], "score": w["score"], "left": w["left"]},
        {"team": l["name"], "owner": SEASON["owners"][lose_owner]["display"], "score": l["score"], "left": l["left"]},
    )


def race_section():
    p = os.path.join(DATA, "dlffl_race_wk14.json")
    if not os.path.exists(p):
        return ""
    import race_wk14_copy
    return race.render(json.load(open(p)), race_wk14_copy.DL_COPY)


def build():
    parts = []
    teams = [(t["name"], SEASON["owners"][t["owner"]]["display"]) for t in FACTS["perTeam"]]
    parts.append(jump(teams))

    parts.append('<h2 id="board">The Scoreboard</h2>')

    # ---- 1. one and thirteen
    w, l = card_rows("Scott Howard", "Doug Fields")
    parts.append(mcard(
        "m-howard", "Howard by 25.36, his first win over Fields in 14 meetings, with a perfect lineup", w, l,
        "James Cook III 25.20, Jason Sanders 18.00 and Shedeur Sanders 15.70 for Scott Howard, with Bucky Irving at 7.80 on a projection of 19.97. Drake London 25.60 and Isaiah Likely 16.10 for Doug Fields, with DeVonta Smith at zero on a projection of 16.04, Kirk Cousins at 4.54, and Tre Tucker's 17.20 and Joe Burrow's 14.68 on his bench.",
        SCALE, key=True))
    parts.append(gil(
        "Scott Howard wins 114.70 to 89.34. It is his first win over Doug Fields in 14 meetings, going back to 2019, and the series is now 13 and 1. Howard started the season 0 and 4, won six straight to finish it, and is 8 and 6. He left nothing on his bench: his lineup was the best one his roster could make. He misses the playoffs. Four teams finished 8 and 6 for two spots, season points break the tie, and Howard's 1,572.78 is 28.58 behind Scott Reisert's 1,601.36. Doug Fields is 7 and 7. His 89.34 was the low score of the week and lost to all eleven teams."))
    parts.append(boomer(
        "Thirteen straight losses to one man. Eight seasons of it. And Scott Howard finally beats Doug Fields, with a perfect lineup, for his sixth win in a row, in the last week of the season, and the league looks at him and says thank you, that will be all. He did everything, Gil. He started a kicker who scored 18. He started a quarterback named Shedeur Sanders with Lamar Jackson and Dak Prescott both unavailable and got 15.70. He benched nobody he should have played. And he lost the tiebreaker by 28.58 points that he left behind in the first month, when he opened 0 and 4 and led this league in bench points. The Scott of the last six weeks is a playoff team. The Scott of the first four kept him home."))
    parts.append(gil(
        "In fairness to Doug Fields, DeVonta Smith was projected for 16.04 and Kirk Cousins for 16.99, and a win would not have put him in the playoffs either, because he had the fewest points of the teams in the tie. In fairness to Scott Howard, his six straight wins are the longest active streak in the league."))
    parts.append(boomer(
        "Now Doug. Last week Kirk Cousins scored 25.68 on Doug's bench while Joe Burrow started. So this week Doug started Cousins. Cousins scored 4.54. Burrow scored 14.68, on the bench. Doug does not pick a quarterback, he arrives one week after the quarterback has left. His best lineup was 122.68, which wins the game by 7.98 and keeps the streak alive at fourteen. He had Scott Howard beaten and left it in the garage."))

    # ---- 2. eighty-four hundredths
    w, l = card_rows("Scott Reisert", "Adam Hershberger")
    parts.append(mcard(
        "m-reisert", "Reisert by 0.84 with a perfect lineup, and it puts him in the playoffs", w, l,
        "Jared Goff 25.84 and Raheim Sanders 25.70 for Scott Reisert, with Sione Vaki at 5.40 and Dominic Zvada at 3.00. Matthew Golden 23.40 and Zach Charbonnet 15.90 for Adam Hershberger, with Trevor Lawrence at 7.20 and AJ Barner at 1.50, and Jameson Williams's 31.50 and Chase Brown's 19.00 on his bench.",
        SCALE))
    parts.append(gil(
        "Scott Reisert wins 95.94 to 95.10 and is 8 and 6, the fourth seed. The margin, 0.84, is one of the 25 closest in nearly 1,500 games in this league since 2009. Reisert left nothing on his bench. Jahmyr Gibbs, Javonte Williams, Jeremiyah Love and Davante Adams did not play, and Raheim Sanders, signed this week, scored 25.70 on a projection of 8.41. Adam Hershberger is 6 and 8. He left 32.50 behind. Jameson Williams scored 31.50 on his bench behind Malik Nabers's 10.10, and Chase Brown 19.00 behind Blake Corum's 11.60. Either swap wins the game. Reisert leads the series 5 and 4."))
    parts.append(boomer(
        "Follow the bouncing ball. Last week Hershberger started Jameson Williams and he scored 2.90, so this week he benched him, and he scored 31.50. Last week he benched Matthew Golden and Golden scored 25.60, so this week he started him, and that part worked, which is how you know it was an accident. He lost by 0.84. Chase Brown alone wins it. Williams alone wins it by 20. And Adam was already eliminated, so the only thing his bench decided was somebody else's season. If Hershberger wins, Reisert is 7 and 7 and Scott Howard is in the playoffs. Scott Howard beat a 13-game curse this week and got knocked out by Adam Hershberger's bench."))
    parts.append(gil(
        "In fairness to Adam Hershberger, Corum was projected for 16.82 and Brown for 10.17, and Nabers and Williams were projected 1.37 apart. In fairness to Scott Reisert, he won with four of his best players out and got every available point out of the nine he started. His 95.94 beat four teams this week."))
    parts.append(boomer(
        "Scotty Reisert made the playoffs with 95.94. Seven teams outscored him this week and none of them was the one across from him. He started a kicker who scored three. And it all held, by less than a point, because a running back he picked up that week went for 25.70. Raheim Sanders was not on this team a week ago, Gil. He is the reason this team is still playing. I picked Scotty. I am taking the win and I am not looking at how it happened."))

    # ---- 3. two players
    w, l = card_rows("Spencer Lentz", "Kent Frenger")
    parts.append(mcard(
        "m-lentz", "Lentz by 31.68 with the high score of the week, 84.10 of it from two players", w, l,
        "Jaxon Smith-Njigba 42.60 and Chuba Hubbard 41.50 for Spencer Lentz, with C.J. Stroud at 13.26, Brock Bowers at 7.00, Tee Higgins at 6.10 and Cade Otton's 17.00 on his bench. Tony Pollard 22.30 and Caleb Williams 17.88 for Kent Frenger, with Ja'Marr Chase at 11.50 and Kenneth Walker III at 9.00, and five bench players in double figures.",
        SCALE))
    parts.append(gil(
        "Spencer Lentz wins 147.26 to 115.58 and finishes 11 and 3, the first seed. It was the high score of the week and beat all eleven teams. Jaxon Smith-Njigba scored 42.60 and Chuba Hubbard 41.50. Kent Frenger finishes 8 and 6 and is the third seed, with the second-most points in the league, 1,694.60. His 115.58 beat eight teams. Trey McBride was on the bye. Lentz leads the series 17 and 11."))
    parts.append(boomer(
        "Two players scored 84.10. The other seven starters on the first-place team scored 63.16 between them, which is nine points a man. The quarterback gave him 13.26. Brock Bowers gave him seven. He started Tee Higgins in the flex for 6.10 with a tight end scoring 17 on his bench. Take Smith-Njigba and Hubbard off that roster and this is Ryan Reed with a nicer record. I picked Kent, by the way. Fourth week in a row betting against first place. One for four. I am going to keep doing it until the math or the man breaks."))
    parts.append(gil(
        "In fairness to Kent Frenger, he left 9.30 behind, and his bench of Pat Bryant, Bhayshul Tuten, RJ Harvey, Justice Hill and Jordyn Tyson scored 62.90 with nowhere to play most of it."))
    parts.append(boomer(
        "Kent Frenger's bench had five men in double figures and his lineup had Kenneth Walker at nine on a projection of 21.65. He has depth for a six-team league and a lineup that only lets him start nine. He is the defending champion, he has the second-most points in the league, and he finished third behind a man six teams outscored. I would be furious. Kent is probably just setting his lineup."))

    # ---- 4. the two seed
    w, l = card_rows("Geoff Cavender", "Casey Couture")
    parts.append(mcard(
        "m-cavender", "Cavender by 14.54 for the second seed, over a quarterback Casey left on the bench at 31.24", w, l,
        "Jordan Love 29.28, Carnell Tate 23.20 and Amon-Ra St. Brown 20.20 for Geoff Cavender, with Mike Evans at 2.30, the Bears defense at minus 1.00 and Sam Darnold's 30.36 on his bench. Chris Olave 27.10 and Jonathan Taylor 24.50 for Casey Couture, with Fernando Mendoza at 10.34 and D'Andre Swift at zero, and Baker Mayfield's 31.24 on his bench.",
        SCALE))
    parts.append(gil(
        "Geoff Cavender wins 109.98 to 95.44, finishes 9 and 5 and is the second seed. It is his first playoff appearance in this league on record. Casey Couture finishes 6 and 8. He left 37.70 behind, the most in the league this week. Baker Mayfield scored 31.24 on his bench behind Fernando Mendoza's 10.34, a swing of 20.90 in a game he lost by 14.54. J.K. Dobbins scored 10.70 on his bench with D'Andre Swift in the lineup at zero. His best lineup was 133.14. The series is 3 and 3."))
    parts.append(boomer(
        "Casey signed Baker Mayfield last week and started him. Mayfield gave him 19.36, the best thing on that roster. So this week Casey sat him for Fernando Mendoza, and Mayfield scored 31.24 from the bench. Twenty-one points of difference in a game he lost by 14 and a half. And D'Andre Swift started at running back and did not play. Did not suit up. Casey had J.K. Dobbins scoring 10.70 one chair over. Two titles in this league since 2020 and he finished the year starting a man in street clothes."))
    parts.append(gil(
        "In fairness to Casey Couture, Mendoza was projected for 18.78 and Mayfield for 15.49. In fairness to Geoff Cavender, he started Jordan Love this week, one week after leaving him on the bench, and Love scored 29.28."))
    parts.append(boomer(
        "He did start Love. Fair is fair. And Sam Darnold, the quarterback he benched to do it, scored 30.36. Geoff has two quarterbacks and whichever one he sits has the game of his life. Now the defense. Last week he started the Jaguars for 1.00 with the Bears scoring 15.00 on his bench. This week he started the Bears. Minus one. The Jaguars scored 10.00 on his bench. He has had the right defense on his roster two weeks running and has started the other one both times. I picked him to win and he did. I would not let him pick my lunch."))

    # ---- 5. out on points
    w, l = card_rows("Adam Calvelage", "Beth Couture")
    parts.append(mcard(
        "m-calvelage", "Calvelage by 31.46 to finish 8 and 6, and out of the playoffs on points", w, l,
        "Travis Kelce 22.50, Brock Purdy 19.48 and Jakobi Meyers 19.30 for Adam Calvelage, with CeeDee Lamb and Brandon Aubrey on the bye. Zay Flowers 19.80, Luther Burden III 14.10 and the Vikings defense 13.00 for Mama Beth, with Saquon Barkley at 5.60 and Darren Waller at zero.",
        SCALE))
    parts.append(gil(
        "Adam Calvelage wins 121.28 to 89.82 and finishes 8 and 6. It was the third-best score of the week and beat nine teams. He is out of the playoffs. His 1,511.00 points are the fewest of the four teams at 8 and 6, 90.36 behind Scott Reisert. He started Brock Purdy this week, and Purdy's 19.48 was 4.82 better than Jayden Daniels's 14.66 on his bench. Mama Beth finishes 2 and 12. She left 3.30 behind, the cleanest lineup of any team that lost. Calvelage has won the last four meetings and leads the series 5 and 4."))
    parts.append(boomer(
        "Adam Calvelage won four of his last five, beat the first-place team with a quarterback who scored 0.40, got the quarterback right this week, put up 121.28 without CeeDee Lamb, and is going home. Ninety points short of Scotty Reisert, who scored 95.94 this week and is still playing. Calvelage outscored him by 25 in the week it was decided and it did not move the line an inch. And my call was Jayden Daniels to clear 15. Daniels scored 14.66 and did it on the bench, so I lost it twice. I also picked Mama Beth, for the fourth week in a row. I went one for four on her and I would do all four again."))
    parts.append(gil(
        "In fairness to Mama Beth, her lineup left 3.30 on the bench, Saquon Barkley was projected for 13.66 and scored 5.60, and she lost three games this season by fewer than eleven points."))

    # ---- 6. third in points
    w, l = card_rows("dennis couture", "Ryan Reed")
    parts.append(mcard(
        "m-da", "DA by 27.16 with the second-best score of the week, to finish 7 and 7", w, l,
        "Josh Allen 35.14, Khalil Shakir 16.80 and Kyle Monangai 15.70 for DA. Bryce Young 32.18 and Harold Fannin Jr. 13.50 for Ryan Reed, with Chase McLaughlin at 3.00 and the Seahawks defense's 17.00 on his bench behind the Texans defense's 5.00.",
        SCALE))
    parts.append(gil(
        "DA wins 128.54 to 101.38 and finishes 7 and 7. It was the second-best score of the week and beat ten teams. He finishes with 1,609.12 points, the third-most in the league, and out of the playoffs. He has left 106.30 on his bench all season, the fewest in the league. Ryan Reed finishes 4 and 10 and has lost six straight. Bryce Young scored 32.18 for him. DA leads the series 6 and 4."))
    parts.append(boomer(
        "Third in the league in points. Cleanest bench in the league. Seven and seven. DA scored more than the two seed, the four seed, and both 8 and 6 teams that missed, and he will watch the playoffs from the same couch as Ryan Reed. He lost in Week 13 by 1.32 to Mama Beth and that was the season. Josh Allen gave him 35.14 this week and all it changed was the last word. DA, you ran the best 7 and 7 team I have ever seen, and I mean that as an insult to the schedule."))
    parts.append(gil(
        "In fairness to Ryan Reed, he started Bryce Young this week and got 32.18, his 101.38 cleared the 85 Boomer asked for, and Breece Hall was back in his lineup."))
    parts.append(boomer(
        "I asked Ryan for 85 and he gave me 101.38 and I am grateful. I would also like to point out that the Seahawks defense scored 17 on his bench behind the Texans defense, which scored five, and that it is the second week in a row the Seahawks have outscored the Texans from that exact chair. Two weeks, same two defenses, same wrong one. Ryan Reed is 4 and 10 and has a system."))

    # ---- THE RACE
    parts.append(race_section())

    # ---- ON THE RECORD
    parts.append('<h2 id="calls">On The Record</h2>')
    parts.append(boomer(
        "Twelve calls came due. Seven right, five wrong. Season record 68 and 88. A winning week, and I lost one of the five on a quarterback who scored 14.66 from the bench. Every call is below, in ink."))
    parts.append(graded_list([
        ("Balls Deep", "Chuba Hubbard clears 15 for Spencer Lentz.", "RIGHT",
         "41.50. I asked for 15 and he nearly tripled it. The rest of that lineup should send him a card."),
        ("Berlin Blitz", "Kent Frenger beats Spencer Lentz.", "WRONG",
         "Lost by 31.68. I have picked against first place four weeks running. First place has noticed once."),
        ("Hawk Tua Tagovailoa", "Geoff Cavender beats Casey Couture.", "RIGHT",
         "By 14.54. I said all he had to do was start the right nine. He started the right eight and a defense that scored minus one."),
        ("One Under akaThe Mulligan", "Jonathan Taylor clears 15 for Casey Couture.", "RIGHT",
         "24.50. The one player on that roster I trusted, and the one decision Casey did not have to make."),
        ("Simba St. Gibbs Lion Kings", "Scott Reisert beats Adam Hershberger.", "RIGHT",
         "By 0.84. I will take it. I am not giving it back and I am not watching the replay."),
        ("Holy Rollers", "Adam Hershberger leaves under 20 on his bench in Week 14.", "WRONG",
         "32.50. I moved the line from 15 to 20 to give him room. He used the room."),
        ("The Scranton Strangler", "Scott Howard beats Doug Fields.", "RIGHT",
         "By 25.36. I said nobody beats anybody fourteen straight times. Thirteen was the limit."),
        ("Cosby Copperheads", "Doug Fields scores 100 or more in Week 14.", "WRONG",
         "89.34, the low score of the week. I said Doug can do anything. He picked this."),
        ("An alBum Cover", "Jayden Daniels clears 15 for Adam Calvelage.", "WRONG",
         "Daniels scored 14.66 and did not start. Calvelage went with Brock Purdy, who scored 19.48. He was right and I was wrong, twice, on one player."),
        ("Momma's Boys", "Mama Beth beats Adam Calvelage.", "WRONG",
         "Lost by 31.46. That one is on me. Her lineup left 3.30 behind. Wrong week. Right owner."),
        ("DA The Badenov's", "DA beats Ryan Reed.", "RIGHT",
         "By 27.16. Third in points, cleanest bench, 7 and 7. DA keeps winning arguments nobody is having."),
        ("BearDown", "Ryan Reed scores 85 or more in Week 14.", "RIGHT",
         "101.38. I came down ten to meet him and he walked right past me."),
    ]))
    parts.append(gil(
        "Seven right, five wrong. Twelve new ones for Week 15, one per team. The playoff rounds in this league run two weeks, so nobody wins or loses a matchup this week, and every call below is on a player, a lineup or a score. The 49ers and Chargers play Thursday night. The Seahawks and Eagles and the Bears and Bills play Saturday. The Lions and Vikings play Sunday night and the Patriots and Chiefs Monday night."))
    parts.append(calls_list([
        ("Balls Deep", "C.J. Stroud clears 15 for Spencer Lentz.",
         "11.82 and 13.26 the last two weeks. Houston is home to Jacksonville. The first-place team just won with two players, and a two-week semifinal is a long time to go without a quarterback."),
        ("Simba St. Gibbs Lion Kings", "Scott Reisert scores 100 or more in Week 15.",
         "95.94 with four of his best players out. If Jahmyr Gibbs and Javonte Williams are back, this is a different team than the one that got in by 0.84. I am betting it is."),
        ("Hawk Tua Tagovailoa", "Jordan Love clears 18 for Geoff Cavender.",
         "27.76 and 29.28 the last two weeks, and Green Bay is home to Miami. This only counts if Geoff starts him. Sam Darnold scored 30.36 on that bench this week, so there is a real chance Geoff talks himself out of it."),
        ("Berlin Blitz", "Kent Frenger scores 115 or more in Week 15.",
         "119.66 and 115.58 the last two weeks, and Trey McBride is back from the bye. Second-most points in the league, playing a man six teams outscored. I want a big first week out of the champion."),
        ("The Scranton Strangler", "Scott Howard scores 100 or more in Week 15.",
         "Six straight wins and a perfect lineup, and he is playing for fifth place. I am betting he is too angry to let up."),
        ("An alBum Cover", "Brock Purdy starts for Adam Calvelage in Week 15.",
         "Purdy 19.48, Daniels 14.66. He got it right this week. San Francisco plays Thursday night at the Chargers, so he has to decide early, and I am betting he stays where he is."),
        ("DA The Badenov's", "Josh Allen clears 20 for DA.",
         "22.68 and 35.14 the last two weeks. Buffalo is home to Chicago on Saturday night. DA has nothing left to play for but the points title among teams that are not playing for anything, and I think he wants it."),
        ("Cosby Copperheads", "Doug Fields leaves under 20 on his bench in Week 15.",
         "33.34 this week, with a quarterback and a defense on the wrong side of the line. Doug, pick the quarterback who is about to be good. You have been one week behind for two weeks."),
        ("Holy Rollers", "Jameson Williams starts for Adam Hershberger in Week 15.",
         "2.90 as a starter, 31.50 on the bench. If the pattern holds, Adam starts him this week and he scores four. I am only calling the first half of that."),
        ("One Under akaThe Mulligan", "Baker Mayfield starts for Casey Couture in Week 15.",
         "19.36 as a starter, 31.24 on the bench. Tampa Bay is home to New Orleans. Casey, he is the best player you have signed all year. He is allowed in the lineup."),
        ("BearDown", "Bryce Young clears 15 for Ryan Reed.",
         "20.20 and 32.18 the last two weeks. Carolina is home to Cincinnati. For this to count Ryan has to start him again. He sat him for 20.20 in Week 13."),
        ("Momma's Boys", "Mama Beth scores 90 or more in Week 15.",
         "121.50 and 89.82 the last two weeks. I am on her side of the table for the fifth week running. Justin Jefferson is home to Detroit on Sunday night."),
    ]))

    # ---- HARDWARE
    parts.append('<h2 id="hardware">The Hardware</h2>')
    parts.append(gil(
        "One piece of hardware per owner per week. Sit of the Week goes first to a benching that cost a game, then by size. When an owner already holds one, the next name in line takes it."))
    parts.append(award(
        "good", "Owner of the Week", "Scott Howard · The Scranton Strangler",
        "114.70 with nothing left on his bench, his first win over Doug Fields in 14 meetings, and his sixth straight win. Spencer Lentz had the high score of the week, 147.26, and holds Start of the Week. Scott Reisert also set a perfect lineup and won by 0.84.",
        "Third Owner of the Week of his season, and the first one that comes with a goodbye. A perfect lineup, Gil. In the one game he had never won. And when it was over the standings handed him fifth place and a pat on the head. I have given this man two Worst Owners and three Sits. This one he keeps forever. Scott, you beat Doug. Nobody can take that from you. They took everything else."))
    parts.append(award(
        "bad", "Worst Owner of the Week", "Doug Fields · Cosby Copperheads",
        "89.34, the low score of the week and a loss to all eleven teams. He left 33.34 behind and lost by 25.36. Kirk Cousins started for 4.54 with Joe Burrow's 14.68 on his bench, DeVonta Smith started for zero with Tre Tucker's 17.20 on his bench, and the Browns defense started for 8.00 with the Bengals defense's 14.00 on his bench. His best lineup, 122.68, wins.",
        "Second Worst Owner of his season, one week after he was Owner of the Week. Top of the league to the bottom of it in one week, and he ended a 13-game winning streak over Scott Howard on the way down. He had the win on his bench at three positions. Doug was the last man in this league Howard could not beat, and Doug fixed that for him personally."))
    parts.append(award(
        "good", "Start of the Week", "Spencer Lentz · Jaxon Smith-Njigba, 42.60",
        "Projected for 17.83, so 24.77 over, the biggest gap of the week and the best start anyone made. Chuba Hubbard's 41.50 for him was 19.02 over and second. Raheim Sanders's 25.70 for Scott Reisert was 17.29 over and third.",
        "Third Start of the Week of his season, for the bold decision to start Jaxon Smith-Njigba. Every owner in America starts Jaxon Smith-Njigba. The trophy should go to Smith-Njigba's parents. The real start of the week was third on the list: Scotty Reisert putting a man he had just signed into a win-or-go-home lineup and getting 25.70. But the rule says the biggest gap, and the biggest gap belongs to a man who started the obvious player."))
    parts.append(award(
        "bad", "Sit of the Week", "Adam Hershberger · Jameson Williams, 31.50 on the bench",
        "Malik Nabers started for 10.10, a 21.40 swing in a game he lost by 0.84. Casey Couture's Baker Mayfield behind Fernando Mendoza was 20.90 in a game he lost by 14.54, and Casey holds Waste of the Week.",
        "Second Sit of the Week of his season. He lost by 0.84 with 31.50 on the bench, and Chase Brown's 19.00 sitting right next to it would have done the job too. Two different ways to win and he found neither. And here is what makes it the Sit of the year: it did not even matter to Adam. He was already out. The man it finished was Scott Howard, who was not in the game, has never done anything to Adam, and is now going to think about Malik Nabers every day until August."))
    parts.append(award(
        "bad", "Waste of the Week", "Casey Couture · 37.70 left behind",
        "The most left on a bench in the league this week. Baker Mayfield 31.24 behind Fernando Mendoza's 10.34, J.K. Dobbins 10.70 behind D'Andre Swift, who did not play, and Pat Freiermuth 7.20 behind Chig Okonkwo's 2.70. His best lineup was 133.14, which beats Geoff Cavender by 23.16.",
        "First Waste of the Week of his season. 133.14 was in that locker room. That would have been the second-best score in the league this week and it beats the two seed by 23. Instead Casey started a quarterback for 10.34, a running back who was not at the game, and a tight end for 2.70, and finished 6 and 8. Three Worst Owners this year and now this. Casey, you won this league in 2020 and 2021. I have seen the banner. I am starting to think somebody else set those lineups."))

    # ---- LEDGER
    parts.append('<h2 id="ledger">The Bench Ledger</h2>')
    parts.append(boomer(
        "All twelve of you, every week, the whole regular season. And we have a new leader in the last week. Adam Hershberger added 32.50 and finishes at 286.10. Scott Howard left zero, the second time all year, and finishes second at 282.90. He lost the bench title by 3.20 and the playoffs by 28.58, both in the same week, both to things Adam Hershberger did. Ryan Reed is third at 223.56. DA has the cleanest bench in the league at 106.30, and Scott Reisert is next at 108.38."))
    parts.append(ledger(ledger_rows(FACTS, SEASON), 14, season_note=(
        "Season totals come from the season ledger through Week 14. Adam Hershberger leads at 286.10, Scott Howard is second at 282.90, Ryan Reed third at 223.56. DA has left the fewest, 106.30.")))
    parts.append(gil(
        "Three benches cost a game this week. Adam Hershberger left 32.50 and lost by 0.84. Casey Couture left 37.70 and lost by 14.54. Doug Fields left 33.34 and lost by 25.36. Scott Howard and Scott Reisert each left nothing, and both won."))
    parts.append(boomer(
        "Two perfect lineups in one week, and they belonged to the two men fighting over the last playoff spot. One got in and one did not, and the difference was a third man's bench. If you want this league explained to a stranger, that is the whole thing."))

    # ---- WIRE
    parts.append('<h2 id="wire">The Waiver Wire</h2>')
    parts.append(gil(
        "<strong>Best move that made a lineup:</strong> Scott Reisert signing Raheim Sanders, who started and scored 25.70, for Rico Dowdle. Reisert won by 0.84. Scott Howard's Jason Sanders started for 18.00 and his Shedeur Sanders for 15.70, Ryan Reed's Jaylen Wright started for 13.20, and DA's Chargers defense started for 10.00."))
    parts.append(gil(
        "<strong>A move that went backwards:</strong> Casey Couture released the Commanders defense, which scored 3.00, and started the Raiders defense, which scored 1.00. Doug Fields used a waiver claim on the Browns defense, which started for 8.00 while the Bengals defense on his bench scored 14.00."))
    parts.append(boomer(
        "Three men named Sanders were signed in this league this week. Raheim, Jason and Shedeur. All three started. They scored 59.40. One of them put Scotty Reisert in the playoffs and the other two gave Scott Howard a perfect lineup. If your name is Sanders and you are reading this, two men in this league would like to shake your hand."))
    parts.append(gil(
        "Fifteen moves went through, nine fewer than last week."))

    # ---- NEXT
    parts.append('<h2 id="next">The Playoffs</h2>')
    parts.append(gil(
        "The semifinals run two weeks, Weeks 15 and 16 added together. Spencer Lentz, the first seed, plays Scott Reisert, the fourth. Reisert leads the series 5 and 4, and Lentz won 165.18 to 137.68 in Week 4. Geoff Cavender, the second seed, plays Kent Frenger, the third. Frenger has won all three of their meetings, including 133.52 to 110.86 in Week 7. In the consolation games, Scott Howard plays Adam Calvelage, DA plays Doug Fields, Adam Hershberger plays Casey Couture, and Ryan Reed plays Mama Beth. The 49ers and Chargers start it Thursday night."))
    parts.append(boomer(
        "Four teams. The one in first place, the one with all the wins and none of the points, the defending champion, and the one that got in by 0.84 on a perfect lineup. Scotty won this league in 2023 and he may get Jahmyr Gibbs back, and he leads the series against first place. I have bet against Spencer Lentz four weeks running and I will make my call when Week 15 is in, but I will say this. The best record does not mean a thing now. Ask DA how far the points get you."))
    parts.append(custer_wk14.dlffl())
    return "".join(parts)


if __name__ == "__main__":
    body = build()
    nav = NAV if 'id="race"' in body else NAV.replace('<li><a href="#race">The Race</a></li>', "")
    doc = booth.page(
        "dlffl", 14, HEADLINE, DEK, body, META, "dlffl-week-14.png", nav=nav,
        published="2026-12-17T00:30:00-05:00",
    )
    booth.sweep(doc)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs", "dlffl", "week-14.html")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(doc)
    print("wrote", out, len(doc), "bytes")
