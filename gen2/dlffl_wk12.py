"""Dewart Lake FFL, Week 12. Editorial.

Boomer runs SCORCHING (standing from Week 6). Gil is the straight man. Nobody is safe, Spencer gets no
alibis and never gloats, clean language on the page, roast cap and Gil defenses apply. Mama Beth and DA,
never "Mother" or "Dad". Mama Beth is never the headline, Worst Owner or Boomer's jab target (standing
rule, 2026-11-03). No new segment: THE RACE (through the playoff cut) after the Scoreboard. No series
line on the cards, no Owner Spotlight. The copy never says or implies who writes the Booth.

Outlier engine, Week 12. HEADLINE: Spencer Lentz 193.24 (8th-highest of 2,934 team-weeks since 2009);
Jahmyr Gibbs 50.70 for Scott Reisert (9th-best start of 12,927 since 2018); Ja'Marr Chase 2.00 on 21.03
for Kent Frenger (18th-worst miss of 7,866). PROMOTE: Spencer by 96.90 over DA (16th-biggest margin of
1,468); Casey Couture 9 and 2 over Ryan Reed; Chuba Hubbard 45.00; Rhamondre Stevenson 43.00 for Doug
Fields. The page leads with Kent Frenger: he lost by 7.92 with T.J. Hockenson's 15.80 on his bench, and
Michael Mayer, the tight end he released this week, also scored 15.80 (verified in ESPN, 2026-12-01).
Leading with the 193.24 would read as the house bragging, so it sits in the dek and on its card.

Verified against dlffl_wk12_facts.json, dlffl_season.json, dlffl_wk12_insights.json,
dlffl_race_wk12.json and gen2/data/dlffl_games.json.
"""
import json
import os

import booth
import race
from booth import award, boomer, calls_list, gil, graded_list, jump, ledger, mcard
from compute import DATA, by_owner, ledger_rows, load

FACTS = load("dlffl_wk12_facts.json")
SEASON = load("dlffl_season.json")
T = by_owner(FACTS)
SCALE = max(t["score"] + t["left"] for t in FACTS["perTeam"])

NAV = (
    '<nav class="nav" aria-label="Sections"><ul>'
    '<li><a href="#board">The Scoreboard</a></li>'
    '<li><a href="#race">The Race</a></li>'
    '<li><a href="#calls">On The Record</a></li>'
    '<li><a href="#hardware">The Hardware</a></li>'
    '<li><a href="#ledger">The Bench Ledger</a></li>'
    '<li><a href="#wire">The Waiver Wire</a></li>'
    '<li><a href="#next">Next Sunday</a></li></ul></nav>'
)

HEADLINE = "Kent Frenger Lost By 7.92. The Tight End On His Bench Scored 15.80. So Did The One He Cut."
DEK = (
    "Kent Frenger has lost three straight and plays Scott Reisert on Sunday, both of them 7 and 5. Five teams are 6 and 6, one game behind the last two playoff spots, with two weeks left. Spencer Lentz scored 193.24, the eighth-highest score this league has on record, and benched a defense that scored 26. Jahmyr Gibbs scored 50.70 for Reisert. Doug Fields followed a 64.90 with a 149.84. Casey Couture is 6 and 6. Boomer picked DA, who lost by 96.90, and went 5 and 7."
)
META = (
    "Gil and Boomer call Week 12 of the Dewart Lake FFL: Kent Frenger loses by 7.92 with a 15.80 on his bench, Spencer Lentz scores 193.24, Jahmyr Gibbs scores 50.70 for Scott Reisert, five teams are 6 and 6, and the race for four playoff spots with two weeks left."
)


def card_rows(win_owner, lose_owner):
    w, l = T[win_owner], T[lose_owner]
    return (
        {"team": w["name"], "owner": SEASON["owners"][win_owner]["display"], "score": w["score"], "left": w["left"]},
        {"team": l["name"], "owner": SEASON["owners"][lose_owner]["display"], "score": l["score"], "left": l["left"]},
    )


def race_section():
    """THE RACE: data from the FantasyPros pull after the ESPN roll, copy from race_wk12_copy.py."""
    p = os.path.join(DATA, "dlffl_race_wk12.json")
    if not os.path.exists(p):
        return '<h2 id="race">The Race</h2>'
    import race_wk12_copy
    return race.render(json.load(open(p)), race_wk12_copy.DL_COPY)


def build():
    parts = []
    teams = [(t["name"], SEASON["owners"][t["owner"]]["display"]) for t in FACTS["perTeam"]]
    parts.append(jump(teams))

    parts.append('<h2 id="board">The Scoreboard</h2>')

    # ---- 1. two tight ends, one number
    w, l = card_rows("Adam Hershberger", "Kent Frenger")
    parts.append(mcard(
        "m-hershberger", "Hershberger by 7.92, over a Frenger bench that held 24.20", w, l,
        "Rome Odunze 23.70 on a projection of 9.33 and Omarion Hampton 21.90 for Adam Hershberger, with Blake Corum's 30.50 on his bench behind Chase Brown's 3.50. Caleb Williams 28.30 and Ka'imi Fairbairn 17.00 for Kent Frenger, with Ja'Marr Chase at 2.00 on a projection of 21.03 and T.J. Hockenson's 15.80 on his bench.",
        SCALE, key=True))
    parts.append(gil(
        "Adam Hershberger wins 106.22 to 98.30 and is 5 and 7. Kent Frenger is 7 and 5 and has lost three straight after winning six straight. He lost by 7.92 with 24.20 on his bench. Antonio Williams, signed this week, started in the flex for 5.20. T.J. Hockenson scored 15.80 behind him and Justice Hill 13.50, and either one in that spot wins the game, Hockenson by 2.68 and Hill by 0.38. The player Frenger released to sign Williams was Michael Mayer, a tight end, who scored 15.80 for nobody. Ja'Marr Chase's 2.00 on a projection of 21.03 is the 18th-worst miss by a starter projected for ten or more in this league since 2018, out of 7,866. Hershberger leads the series 12 and 9."))
    parts.append(boomer(
        "Let me walk you through Kent Frenger's week. He had a tight end named Michael Mayer. He cut him. He signed a receiver named Antonio Williams and put him in the flex. Antonio Williams scored 5.20. The tight end he cut scored 15.80. The other tight end, the one he kept, the one on his own bench, T.J. Hockenson, also scored 15.80. Same number, Gil. To the decimal. One on his bench, one on the curb, and either one beats Hershberger. Kent lost by 7.92. The football gods sent that man a sign, and then they sent it again in case he missed it, and he missed it."))
    parts.append(gil(
        "In fairness to Kent Frenger, Kenneth Walker III and Bhayshul Tuten did not play, and Ja'Marr Chase and DJ Moore gave him 4.50 between them on projections of 31.90. Antonio Williams was projected for 9.84 in the flex to Hockenson's 8.79, so the start was the one the numbers pointed to, and Michael Mayer scored 0.90 on Frenger's bench the week before. Caleb Williams scored 28.30. He is still second in the league in points, 1,459.36. In fairness to Adam Hershberger, he left 29.90 behind himself and won."))
    parts.append(boomer(
        "And Adam Hershberger. Two weeks ago he benched Chase Brown and Brown went off. Last week he started Chase Brown and got 6.10. This week he started Chase Brown again, 3.50, with Blake Corum scoring 30.50 on the bench right behind him. Last week I called those running backs houseplants. I take it back. A houseplant has never cost a man 27 points. He won anyway, because Kent was across the table making a bigger mess. I picked Kent. I said the defending champion does not lose three in a row. He lost three in a row by the width of a tight end."))

    # ---- 2. 193
    w, l = card_rows("Spencer Lentz", "dennis couture")
    parts.append(mcard(
        "m-lentz", "Spencer by 96.90 with 193.24, the eighth-highest score this league has on record", w, l,
        "Chuba Hubbard 45.00 on a projection of 16.87, Bijan Robinson 28.30, C.J. Stroud 27.54 and Jaxon Smith-Njigba 27.30 for Spencer Lentz, with the Steelers defense's 26.00 on his bench. The Commanders defense 20.00 and Christian McCaffrey 16.60 for DA, with Josh Allen at 3.54 on a projection of 18.97.",
        SCALE))
    parts.append(gil(
        "Spencer Lentz wins 193.24 to 96.34, is 10 and 2 with ten straight wins, and has clinched a playoff spot. The 193.24 is the eighth-highest score in 2,934 team-weeks in this league since 2009, and the margin, 96.90, is the 16th-largest in 1,468 games. The record for consecutive wins in one season, playoffs included, is eleven, by Doug Fields in 2024. Chuba Hubbard's 45.00 is the 33rd-best start in this league since 2018. DA had won the last three meetings. Spencer leads the series 23 and 11. DA is 6 and 6 and fell from fourth place to sixth."))
    parts.append(boomer(
        "I picked DA. In ink. For the second week in a row I bet against the first-place team and asked somebody to write it down. Last week it lost by 78.74. This week it lost by 96.90. At this pace my next one loses by 115 and they name the trophy after me. Josh Allen scored 3.54, Gil. DA's kicker more than doubled his quarterback. And since nobody else is going to say it about the winner: Spencer Lentz scored 193 and still benched the wrong defense by ten. The Steelers scored 26 on his bench. He had 203 sitting right there and could not be bothered to pick it up."))
    parts.append(gil(
        "In fairness to DA, he left 4.40 behind and his best lineup was 100.74, so nothing on his bench changes the result. Josh Allen was projected for 18.97. The Commanders defense, signed this week, scored 20.00, and Tucker Kraft, the tight end he claimed, started for 1.90. He is one game behind the fourth spot with two to play, and of the five teams at 6 and 6 only Scott Howard has more points."))
    parts.append(boomer(
        "And who does DA get on Sunday, one game out, with the season on the line? Mama Beth. The man has to go through his own kitchen to make the playoffs. She leads that series 17 and 11, DA, and she knows where you keep everything."))

    # ---- 3. fifty
    w, l = card_rows("Scott Reisert", "Adam Calvelage")
    parts.append(mcard(
        "m-reisert", "Reisert by 43.32 on Jahmyr Gibbs's 50.70, the ninth-best start in this league since 2018", w, l,
        "Jahmyr Gibbs 50.70 on a projection of 25.58 and Javonte Williams 34.80 for Scott Reisert, with Cam Ward's 24.42 on his bench behind Jared Goff's 18.82 and Courtland Sutton at 0.90. CeeDee Lamb 19.90 and Jacory Croskey-Merritt 14.70 for Adam Calvelage, with Jayden Daniels at 7.10 on a projection of 23.02.",
        SCALE))
    parts.append(gil(
        "Scott Reisert wins 140.42 to 97.10, is 7 and 5 and holds the fourth playoff spot. Jahmyr Gibbs's 50.70 is the ninth-best start in this league since 2018, out of 12,927, and the 140.42 is the sixth-best game of Reisert's 68. Adam Calvelage set a perfect lineup and lost. Brock Purdy did not play. Calvelage is 6 and 6 and his three-game winning streak is over. Reisert leads the series 6 and 2."))
    parts.append(boomer(
        "Last week Scott Reisert benched Jared Goff for Cam Ward and was right by 1.86. So this week he went back to Goff, and Ward scored 24.42 on the bench and beat Goff by 5.60. He guessed right, then he guessed wrong, and it did not matter either time, because he also has Jahmyr Gibbs, and Gibbs scored 50.70. That is more than both of his quarterbacks put together. Scotty started Courtland Sutton again after Sutton gave him a zero last week, and Sutton improved all the way to 0.90. He started Mike Washington Jr. for 1.90. Two of his nine starters combined for 2.80 and he won by 43. Scotty does not manage that team so much as hold on to it."))
    parts.append(gil(
        "In fairness to Adam Calvelage, there was nothing on his bench to find: his best lineup was the 97.10 he turned in. Jayden Daniels finished 15.92 under his projection. He is one game behind the fourth spot. In fairness to Scott Reisert, he has the third-most points in the league, 1,402.60, and the fewest scored against him."))
    parts.append(boomer(
        "Calvelage set a perfect lineup. Every man in the right chair, and the chairs scored 97. For three weeks I have yelled at him about Purdy and Daniels, and this week Purdy did not play, so there was no decision to get wrong, and Daniels gave him 7.10 anyway. I called 15 for Jonah Coleman and got 11.20. Calvelage, I am out of advice. You did everything right and it looked like that."))

    # ---- 4. six and six
    w, l = card_rows("Casey Couture", "Ryan Reed")
    parts.append(mcard(
        "m-casey", "Casey by 79.66, his fifth straight over Reed, and he is 6 and 6", w, l,
        "Jonathan Taylor 34.40 on a projection of 13.90, D'Andre Swift 25.70 and Chris Olave 19.40 for Casey Couture, with Emeka Egbuka's 16.90 on his bench. Deshaun Watson 17.40 and Nico Collins 16.20 for Ryan Reed, with Bryce Young's 23.16 on his bench and Chase McLaughlin at zero.",
        SCALE))
    parts.append(gil(
        "Casey Couture wins 144.16 to 64.50 and is 6 and 6, one game behind the fourth playoff spot. The margin, 79.66, is the 43rd-largest in 1,468 games in this league since 2009. He has beaten Ryan Reed five straight times and leads the series 9 and 2. Jonathan Taylor, who had given him 6.90, 11.30 and 4.70 the last three weeks, scored 34.40. Reed's 64.50 is the low score of the week. He is 4 and 8 with four straight losses and is eliminated."))
    parts.append(boomer(
        "Last week I said Casey was carrying Jonathan Taylor up the stairs like a couch. This week the couch got up and carried Casey. Thirty-four forty. A week ago Casey Couture had the fewest points in the league. He is 6 and 6. Nine of the other eleven teams have outscored him this season and he is one game out of the playoffs with two to play. Against the whole league, every week, he is 46 and 86. I have stopped asking how. I picked him this week and I am going to keep picking him until arithmetic files a complaint."))
    parts.append(gil(
        "In fairness to Ryan Reed, Breece Hall, Jaylen Warren and Cam Skattebo were projected for 43.66 between them and scored 14.20. He claimed Deshaun Watson this week and Watson gave him 17.40. In fairness to Casey Couture, he left 6.80 behind, all of it Emeka Egbuka behind Stefon Diggs."))
    parts.append(boomer(
        "Ryan Reed has three quarterbacks. Bo Nix, Bryce Young, and Deshaun Watson, who he claimed this week. He started the new one, and Bryce Young scored 23.16 on the bench. His kicker scored zero. His defense scored one. Ryan lost to all eleven teams. I called 95 for him and he missed it by 30.50. A full roster and an ordinary day, I said. He had the full roster."))

    # ---- 5. the roof again
    w, l = card_rows("Doug Fields", "Beth Couture")
    parts.append(mcard(
        "m-fields", "Fields by 49.28 with a perfect lineup and two starters over 42", w, l,
        "Rhamondre Stevenson 43.00 on a projection of 12.09 and DeVonta Smith 42.50 on a projection of 12.26 for Doug Fields, with Isaiah Likely at 3.50. Zay Flowers 23.50, Chris Rodriguez Jr. 21.80 and the Vikings defense 17.00 for Mama Beth, with Saquon Barkley at 0.70.",
        SCALE))
    parts.append(gil(
        "Doug Fields wins 149.84 to 100.56 and is 6 and 6. It is the 11th-best game of his 134 in this league, on a perfect lineup. Rhamondre Stevenson's 43.00 is the 46th-best start in this league since 2018, and DeVonta Smith's 42.50 was half a point behind it. His last three scores are 131.06, 64.90 and 149.84. Mama Beth scored 100.56, her highest since Week 7, and outscored five teams. Chris Rodriguez Jr., claimed this week, started for her and scored 21.80. She leads the series 12 and 7."))
    parts.append(boomer(
        "I picked Mama Beth again, and she gave me a hundred, and her waiver claim was the best one anybody in this league made all week. Then Saquon Barkley gave her 0.70 and Patrick Mahomes gave her seven. That is on them and on me. Now, Doug Fields. Last week I said he fell off the roof. This week he is back on the roof. 131, 64.90, 149.84. I have seen heart monitors with less going on. Two of his starters scored 85.50. The other seven scored 64.34. I asked for 90 and Doug got most of it out of two men."))
    parts.append(gil(
        "In fairness to Mama Beth, Barkley was projected for 14.42 and Mahomes for 18.22, and they scored 7.86 between them. Tyler Allgeier scored 16.10 on her bench, and her best lineup, 118.36, does not win the game either. In fairness to Doug Fields, the perfect lineup included a kicker at 4.00 and a tight end at 3.50."))
    parts.append(boomer(
        "Doug was Worst Owner seven days ago. Same roster. This week it is a perfect lineup and the second-best score in the league. Derrick Henry gave him 9.10 and nobody noticed, because a Patriots running back and an Eagles receiver decided to have the game of their lives on the same afternoon, for the same man. I do not know which Doug is coming on Sunday and I have stopped pretending."))

    # ---- 6. four straight, 35 on the bench
    w, l = card_rows("Scott Howard", "Geoff Cavender")
    parts.append(mcard(
        "m-howard", "Howard by 46.92 for his fourth straight win, with 35.30 on his bench", w, l,
        "Bucky Irving 32.70, Dak Prescott 25.54 and James Cook III 22.00 for Scott Howard, with Jalen Coker's 28.20 on his bench behind Rashee Rice's 2.90. Amon-Ra St. Brown 21.10 for Geoff Cavender, with Jordan Love at 8.62 and Carnell Tate's 21.10 on his bench.",
        SCALE))
    parts.append(gil(
        "Scott Howard wins 132.44 to 85.52 and is 6 and 6 after starting the season 0 and 4. He has won four straight and five of his last six. He left 35.30 on his bench, the most in the league this week: Jalen Coker scored 28.20 behind Rashee Rice's 2.90, and the Bills defense 6.00 behind the Buccaneers defense's minus 4.00. Geoff Cavender is 8 and 4 and still in second place. His 85.52 beat one team this week. Howard leads the series 4 and 3."))
    parts.append(boomer(
        "I picked Scott Howard and I am taking the win, but look at what he did to get it. Jalen Coker, 28.20, sitting down, behind a receiver who scored 2.90. He started a defense that scored minus four with a real one behind it. Last week I said this man found the lineup page in November. He lost it again. He has left 274.30 points on his bench this season. That is two whole extra weeks of football he played and nobody counted."))
    parts.append(gil(
        "In fairness to Geoff Cavender, Jordan Love was projected for 13.33 and Quinshon Judkins for 15.60, and they scored 16.22 between them. He left 17.70 behind, 14.70 of it Carnell Tate behind Samaje Perine, in a game he lost by 46.92. He is 8 and 4 and 89% to make the playoffs, by FantasyPros. Against the whole league, every week, he is 63 and 69. In fairness to Scott Howard, he started 0 and 4, has won four straight, and has the most points of the five teams at 6 and 6, 1,377.66."))
    parts.append(boomer(
        "Sixty-three and 69 against the league and 8 and 4 where it counts. Geoff beat exactly one team this week. I called 15 for George Pickens and got 9.20. Second place, Gil, with the seventh-most points in the league. I have run out of ways to say it, so I am just going to keep reading the standings out loud until one of us blinks."))

    # ---- THE RACE
    parts.append(race_section())

    # ---- ON THE RECORD
    parts.append('<h2 id="calls">On The Record</h2>')
    parts.append(boomer(
        "Twelve calls came due. Five right, seven wrong. Season record 55 and 77. I bet against first place again and it lost by 96.90. Every call is below, in ink."))
    parts.append(graded_list([
        ("Balls Deep", "C.J. Stroud starts for Spencer Lentz in Week 12.", "RIGHT",
         "He started and scored 27.54. I asked for the chair and the man got the chair. Justin Herbert has been released, so nobody is taking it back."),
        ("DA The Badenov's", "DA beats Spencer Lentz.", "WRONG",
         "Lost by 96.90. I have bet against first place two weeks running and lost by a combined 175.64."),
        ("Berlin Blitz", "Kent Frenger beats Adam Hershberger.", "WRONG",
         "Lost by 7.92 with a 15.80 on the bench and another one on the waiver wire. I bet the defending champion would not lose three straight."),
        ("Holy Rollers", "Trevor Lawrence clears 20 for Adam Hershberger.", "WRONG",
         "16.42 on a projection of 24.62. Hershberger won anyway. The quarterback did less than his share and so did I."),
        ("The Scranton Strangler", "Scott Howard beats Geoff Cavender.", "RIGHT",
         "By 46.92, his fourth straight. I bet on the points over the luck, and for once the points showed up."),
        ("Hawk Tua Tagovailoa", "George Pickens clears 15 for Geoff Cavender.", "WRONG",
         "9.20, a week after 23.30 and two weeks after 41.00. I got on that elevator at the top floor."),
        ("Simba St. Gibbs Lion Kings", "Scott Reisert beats Adam Calvelage.", "RIGHT",
         "By 43.32. I bet on the man who was 1.88 points back. He has the fourth spot now."),
        ("An alBum Cover", "Jonah Coleman clears 15 for Adam Calvelage.", "WRONG",
         "11.20. I quit picking his quarterback, and it turns out I cannot pick his running back either."),
        ("One Under akaThe Mulligan", "Casey Couture beats Ryan Reed.", "RIGHT",
         "By 79.66. Five straight in the series and 6 and 6 on the year."),
        ("BearDown", "Ryan Reed scores 95 or more in Week 12.", "WRONG",
         "64.50. Missed by 30.50, with 23.16 sitting on the bench at quarterback."),
        ("Momma's Boys", "Mama Beth beats Doug Fields.", "WRONG",
         "Lost by 49.28 to a perfect lineup with two starters over 42 in it. She scored 100.56. I picked the right owner in the wrong week again, and the miss is mine."),
        ("Cosby Copperheads", "Doug Fields scores 90 or more in Week 12.", "RIGHT",
         "149.84. I said Doug would find the stairs. He took them four at a time."),
    ]))
    parts.append(gil(
        "Five right, seven wrong. Twelve new ones for Week 13, one per team. Nobody in this league has the week off, but four NFL teams do: the Colts, Raiders, Jets and Ravens. The Chiefs and Rams play Thursday night, and the Cowboys and Seahawks play Monday night."))
    parts.append(calls_list([
        ("Balls Deep", "Jaxon Smith-Njigba clears 20 for Spencer Lentz.",
         "27.30 this week, and Seattle is home to Dallas on Monday night. Brock Bowers is on the bye and Tee Higgins did not play this week, so there is not a lot else to throw to on that roster. I am betting on the one receiver he has who keeps showing up."),
        ("An alBum Cover", "Adam Calvelage beats Spencer Lentz.",
         "Calvelage is the last man to beat him, 137.74 to 95.82 in Week 2, and has won the last two meetings. Spencer leads the series 7 and 3. I have bet against first place two weeks running and lost by 78.74 and 96.90. I am doing it a third time. If this one loses by a hundred I will take the hint."),
        ("Berlin Blitz", "Ja'Marr Chase clears 15 for Kent Frenger.",
         "5.60 and 2.00 the last two weeks, on projections over 21 both times. Cincinnati is at Cleveland. I picked Kent to win two weeks in a row and he lost both, so I am off the team and on the receiver. A player that good does not do that three times. Yes, I said the same thing about Kent's losing streak. I heard it too."),
        ("Simba St. Gibbs Lion Kings", "Scott Reisert beats Kent Frenger.",
         "The series is 3 and 3, and Reisert won 142.08 to 99.72 in Week 2. Both are 7 and 5. The winner is 8 and 5 with one to play. The loser is 7 and 6 with five teams on top of him. Jahmyr Gibbs is at Atlanta. I am betting on the man who has Gibbs, which has been the only safe bet on this page for a month."),
        ("Hawk Tua Tagovailoa", "Geoff Cavender beats Adam Hershberger.",
         "Hershberger leads the series 3 and 1, and Cavender won 114.68 to 58.86 in Week 2. Ashton Jeanty and Tyler Warren are on the bye for Geoff. Six teams have outscored him this season and he is 8 and 4. I have bet against that record all year and it is still 8 and 4. I am betting with it."),
        ("Holy Rollers", "Adam Hershberger leaves under 15 on his bench in Week 13.",
         "34.90, zero and 29.90 the last three weeks. Blake Corum scored 30.50 behind Chase Brown. The Rams host the Chiefs on Thursday night, so that decision comes up first. I am asking for one week with the right running back in the lineup."),
        ("The Scranton Strangler", "Scott Howard beats Casey Couture.",
         "Casey leads the series 7 and 3 and won 94.28 to 71.10 in Week 2. Howard has won four straight. Casey has Jonathan Taylor and his quarterback, Fernando Mendoza, on the bye. Both teams are 6 and 6. I am betting on the man with the points, and asking him, politely, to start them."),
        ("One Under akaThe Mulligan", "D'Andre Swift clears 15 for Casey Couture.",
         "25.70 this week, and Chicago is home to Jacksonville. With Taylor on the bye, Swift is the best running back Casey has left. Casey has made a season out of less."),
        ("BearDown", "Bryce Young clears 15 for Ryan Reed.",
         "23.16 on the bench this week. Deshaun Watson is listed as out, and Carolina is at Minnesota. For this to count Young has to be in the lineup, and Ryan still has Bo Nix. I know. I am betting on Young anyway."),
        ("Cosby Copperheads", "Doug Fields beats Ryan Reed.",
         "Fields leads the series 3 and 1, and Reed won 118.68 to 99.58 in Week 2. Doug's last three scores are 131.06, 64.90 and 149.84, so by the pattern a bad one is due, and Derrick Henry is on the bye. I am betting a bad Doug still beats a team that just scored 64.50."),
        ("DA The Badenov's", "Josh Allen clears 20 for DA.",
         "3.54 this week on a projection of 18.97. He averages 22.5 on the season and Buffalo is at New England. I am betting the quarterback was embarrassed and does something about it."),
        ("Momma's Boys", "Mama Beth beats DA.",
         "She leads the series 17 and 11. DA has won the last two, including 140.02 to 77.96 in Week 2. Zay Flowers and Mark Andrews are on the bye and I do not care. I have picked her two weeks in a row and lost both. DA about needs this game, and he has to get it from the owner who has beaten him 17 times. I am on her side of the table."),
    ]))

    # ---- HARDWARE
    parts.append('<h2 id="hardware">The Hardware</h2>')
    parts.append(gil(
        "One piece of hardware per owner per week. Sit of the Week goes first to a benching that cost a game, then by size. When an owner already holds one, the next name in line takes it."))
    parts.append(award(
        "good", "Owner of the Week", "Spencer Lentz · Balls Deep",
        "193.24, the high score of the week by 43.40 and the eighth-highest in 2,934 team-weeks in this league since 2009. He beat all eleven teams and won by 96.90. Four starters cleared 27: Chuba Hubbard 45.00, Bijan Robinson 28.30, C.J. Stroud 27.54 and Jaxon Smith-Njigba 27.30. Doug Fields was second at 149.84 with a perfect lineup and holds Start of the Week.",
        "I picked against him and he scored 193. I am handing over the hardware so he stops looking at me. Third Owner of the Week this year. For the record: his best lineup was 203.24 and he did not find it, his tight end was a man he signed off the wire this week, and his second receiver scored 6.40. He won by 96.90 with ten points still sitting on the bench. Take the trophy. I am still picking against you."))
    parts.append(award(
        "bad", "Worst Owner of the Week", "Ryan Reed · BearDown",
        "64.50, the low score of the week by 21.02 and a loss to all eleven teams. Bryce Young scored 23.16 on his bench behind Deshaun Watson's 17.40, and Adonai Mitchell's 15.00 and DK Metcalf's 11.10 sat behind Breece Hall's 2.30 and Jaylen Waddle's 7.80. He left 23.76 behind. Chase McLaughlin scored zero and the Texans defense 1.00. It is his fourth straight loss.",
        "Three quarterbacks on the roster and he started the one who finished second. His kicker got shut out. His defense scored one. Second Worst Owner of the year. Ryan, two weeks ago you scored 102. I saw it. It happened. Go find that guy."))
    parts.append(award(
        "good", "Start of the Week", "Doug Fields · Rhamondre Stevenson, 43.00",
        "Projected for 12.09, so 30.91 over, the biggest gap of the week, and the 46th-best start in this league since 2018. His DeVonta Smith was second, 42.50 on a projection of 12.26, which is 30.24 over. Chuba Hubbard's 45.00 for Spencer Lentz was 28.13 over and third, and Jahmyr Gibbs's 50.70 for Scott Reisert was 25.12 over and fourth.",
        "First place and second place in the same award, on the same roster, on the same afternoon. Doug got 85.50 from two men projected for 24.35. First Start of the Week of his season, one week after Worst Owner. He went from the bottom of the league to a perfect lineup in seven days, and the only thing he changed was which Sunday it was."))
    parts.append(award(
        "bad", "Sit of the Week", "Kent Frenger · T.J. Hockenson, 15.80 on the bench",
        "The only benching that cost a game this week. Antonio Williams started in the flex for 5.20, a 10.60 swing in a game Frenger lost by 7.92. Justice Hill's 13.50 in the same spot also wins it. Adam Hershberger's Blake Corum behind Chase Brown was 27.00 and the biggest of the week, and Hershberger won. Scott Howard's Jalen Coker behind Rashee Rice was 25.30, and Howard holds Waste of the Week.",
        "First Sit of the Week of Kent's season, and it comes as a matching set. One 15.80 on the bench and one 15.80 on the waiver wire, where he put it. In three weeks he has lost to a defense he cut, to a man who had never beaten him, and now to his own flex spot. He is still 78% to make the playoffs, by FantasyPros. He just has to stop helping the other side."))
    parts.append(award(
        "bad", "Waste of the Week", "Scott Howard · 35.30 left behind, and he won",
        "Jalen Coker scored 28.20 on his bench behind Rashee Rice's 2.90, and the Bills defense 6.00 behind the Buccaneers defense's minus 4.00. His best lineup was 167.74. Adam Hershberger left 29.90 in his win and Scott Reisert 19.40 in his. Howard leads the league in points left on the bench for the season, at 274.30.",
        "Second Waste of the Week, to go with three Sits. Howard's best lineup was 167.74. That would have been the second-best score in the league, and it spent the weekend in his living room with the lights off. For three weeks he left under ten on the bench and I thought he was cured. He was resting."))

    # ---- LEDGER
    parts.append('<h2 id="ledger">The Bench Ledger</h2>')
    parts.append(boomer(
        "All twelve of you, every week, all season. Scott Howard leads at 274.30 and added 35.30 this week, which is more than DA has left in his last six weeks put together. Adam Hershberger is second at 204.20, the second man over 200. Ryan Reed is third at 192.16. And at the clean end DA took the lead back: 83.10 for the season, with Scott Reisert at 93.30. DA lost the fourth spot to Reisert and took the cleanest bench in the league from him the same week. He would rather have the spot."))
    parts.append(ledger(ledger_rows(FACTS, SEASON), 12, season_note=(
        "Season totals come from the season ledger through Week 12. Scott Howard leads at 274.30, Adam Hershberger is second at 204.20, Ryan Reed third at 192.16. DA has left the fewest, 83.10.")))
    parts.append(gil(
        "One bench cost a game this week: Kent Frenger left 24.20 and lost by 7.92. Scott Howard left 35.30 and won by 46.92, and Adam Hershberger left 29.90 and won by 7.92. Doug Fields and Adam Calvelage each left 0.00."))
    parts.append(boomer(
        "Two perfect lineups again. Doug Fields's scored 149.84 and won by 49. Calvelage's scored 97.10 and lost by 43. Same grade on the test, Gil. Different test."))

    # ---- WIRE
    parts.append('<h2 id="wire">The Waiver Wire</h2>')
    parts.append(gil(
        "<strong>Best move that made a lineup:</strong> Mama Beth claiming Chris Rodriguez Jr., who started and scored 21.80, for Dontayvion Wicks. DA signing the Commanders defense, 20.00 in his lineup, for the Jets defense, which scored 14.00, was next on points. Ryan Reed's claim of Deshaun Watson started for 17.40, and Casey Couture's Drew Stevens and Patriots defense started for 12.00 and 11.00."))
    parts.append(gil(
        "<strong>Worst move that made a lineup:</strong> Kent Frenger releasing Michael Mayer, who scored 15.80, for Antonio Williams, who started for 5.20 in a game Frenger lost by 7.92. Geoff Cavender released the Ravens defense, which scored 7.00, for the Cowboys defense, which started for 3.00."))
    parts.append(boomer(
        "The best move in the league this week belongs to Mama Beth, on a waiver claim, for a running back who outscored Saquon Barkley by 21. And Geoff Cavender handled three defenses this week. He released one that scored seven. He started one that scored three. He kept one on the bench that scored minus four. Three defenses, six points, and the right one was the one he let go."))
    parts.append(gil(
        "Thirteen moves went through, half of last week's twenty-six."))

    # ---- NEXT
    parts.append('<h2 id="next">Next Sunday</h2>')
    parts.append(gil(
        "Scott Reisert at Kent Frenger, Casey Couture at Scott Howard, Spencer Lentz at Adam Calvelage, Adam Hershberger at Geoff Cavender, Doug Fields at Ryan Reed, and Mama Beth at DA. Nobody in the league is off. The Colts, Raiders, Jets and Ravens are on the bye, the Chiefs and Rams play Thursday night, and two weeks remain in the regular season."))
    parts.append(boomer(
        "Reisert at Kent is third place against fourth, both 7 and 5, and the loser lands back in the pile with five teams at 6 and 6 reaching for him. Casey at Howard is two of those five, and one of them is 6 and 7 by Monday night and needs help from everybody. Calvelage gets the first-place team, and he is the last man who beat it. And DA, one game out, has to beat Mama Beth or start asking the rest of the league for help. Set a place at the table, DA. It is going to be a quiet dinner either way."))
    return "".join(parts)


if __name__ == "__main__":
    doc = booth.page(
        "dlffl", 12, HEADLINE, DEK, build(), META, "dlffl-week-12.png", nav=NAV,
        published="2026-12-01T09:30:00-05:00",
    )
    booth.sweep(doc)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs", "dlffl", "week-12.html")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(doc)
    print("wrote", out, len(doc), "bytes")
