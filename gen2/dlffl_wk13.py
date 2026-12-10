"""Dewart Lake FFL, Week 13. Editorial.

Boomer runs FLAMING HOT this week (asked for 2026-12-09), on top of the standing SCORCHING. Gil is the
straight man. Nobody is safe, Spencer gets no alibis and never gloats, clean language on the page, roast
cap and Gil defenses apply. Mama Beth and DA, never "Mother" or "Dad". Mama Beth is never the headline,
Worst Owner or Boomer's jab target (standing rule, 2026-11-03). No new segment: THE RACE (through the
playoff cut) after the Scoreboard. No series line on the cards, no Owner Spotlight. The copy never says
or implies who writes the Booth.

Outlier engine, Week 13, pools recomputed with every same-week game included: 1,471 decided games and
2,946 team-weeks since 2009; 13,142 starts and 7,996 starters projected for ten or more since 2018.
HEADLINE: Jayden Daniels 0.40 on a projection of 22.73 for Adam Calvelage, the third-worst miss of
7,996, in a game he won by 19.88 over the first-place team with Brock Purdy's 32.32 on his bench.
PROMOTE: Geoff Cavender scored 63.48 and left 63.38 behind; Mama Beth by 1.32 over DA (36th-closest of
1,471); Casey Couture 61.46 (second-lowest of his 259); Jaxon Smith-Njigba 4.20 on 22.38 (27th-worst
miss); Spencer Lentz 76.72 (ninth-lowest of his 257) a week after 193.24.

Verified against dlffl_wk13_facts.json, dlffl_season.json, dlffl_race_wk13.json and
gen2/data/dlffl_games.json and dlffl_playerweeks.json with Week 13 appended.
"""
import json
import os

import booth
import race
from booth import award, boomer, calls_list, gil, graded_list, jump, ledger, mcard
from compute import DATA, by_owner, ledger_rows, load

FACTS = load("dlffl_wk13_facts.json")
SEASON = load("dlffl_season.json")
T = by_owner(FACTS)
SCALE = max(t["score"] + t["left"] for t in FACTS["perTeam"])

OWNER_OF_WEEK = "Owner of the Week · Doug Fields, 121.64"
WORST_OWNER = "Worst Owner · Geoff Cavender, 63.48"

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

HEADLINE = "Adam Calvelage's Quarterback Scored 0.40. He Beat The First Place Team By 19.88 Anyway."
DEK = (
    "Jayden Daniels scored 0.40 for Adam Calvelage with Brock Purdy's 32.32 on the bench, and Calvelage still ended Spencer Lentz's ten-game winning streak. Geoff Cavender scored 63.48 and left 63.38 on his bench. Mama Beth beat DA by 1.32, and DA is eliminated. Casey Couture scored 61.46 and is out too. Scott Howard won his fifth straight with 80.42. Three playoff spots are left for six teams with one week to go. Boomer went 6 and 6."
)
META = (
    "Gil and Boomer call Week 13 of the Dewart Lake FFL: Adam Calvelage wins with a quarterback who scored 0.40, Geoff Cavender leaves 63.38 on his bench, Mama Beth beats DA by 1.32, and six teams chase three playoff spots with one week left."
)


def card_rows(win_owner, lose_owner):
    w, l = T[win_owner], T[lose_owner]
    return (
        {"team": w["name"], "owner": SEASON["owners"][win_owner]["display"], "score": w["score"], "left": w["left"]},
        {"team": l["name"], "owner": SEASON["owners"][lose_owner]["display"], "score": l["score"], "left": l["left"]},
    )


def race_section():
    """THE RACE: data from the FantasyPros pull after the ESPN roll, copy from race_wk13_copy.py.
    No data file means no section and no heading (the nav link is dropped with it in __main__)."""
    p = os.path.join(DATA, "dlffl_race_wk13.json")
    if not os.path.exists(p):
        return ""
    import race_wk13_copy
    return race.render(json.load(open(p)), race_wk13_copy.DL_COPY)


def build():
    parts = []
    teams = [(t["name"], SEASON["owners"][t["owner"]]["display"]) for t in FACTS["perTeam"]]
    parts.append(jump(teams))

    parts.append('<h2 id="board">The Scoreboard</h2>')

    # ---- 1. four tenths
    w, l = card_rows("Adam Calvelage", "Spencer Lentz")
    parts.append(mcard(
        "m-calvelage", "Calvelage by 19.88 with 0.40 from his quarterback, ending a ten-game winning streak", w, l,
        "Tetairoa McMillan 19.90, CeeDee Lamb 19.40 and Jonah Coleman 15.80 for Adam Calvelage, with Jayden Daniels at 0.40 on a projection of 22.73 and Brock Purdy's 32.32 on his bench. Bijan Robinson 12.20, C.J. Stroud 11.82 and Chuba Hubbard 11.20 for Spencer Lentz, with Jaxon Smith-Njigba at 4.20 on a projection of 22.38.",
        SCALE, key=True))
    parts.append(gil(
        "Adam Calvelage wins 96.60 to 76.72 and is 7 and 6. Jayden Daniels scored 0.40 on a projection of 22.73, the third-worst miss by a starter projected for ten or more in this league since 2018, out of 7,996. Brock Purdy scored 32.32 on his bench. With Purdy in, Calvelage scores 128.52. Spencer Lentz is 10 and 3. His ten-game winning streak is over, one short of the league record of eleven that Doug Fields set in 2024. The 76.72 is the ninth-lowest score of his 257 games in this league, one week after 193.24. Calvelage has won the last three meetings. Spencer leads the series 7 and 4."))
    parts.append(boomer(
        "Four tenths of a point. From the quarterback. I have gotten more than that out of a kicker who pulled a hamstring in warmups. Calvelage had Brock Purdy scoring 32.32 on the bench, looked right past him, started a man who produced 0.40, and won by twenty. Do you know how bad the other team has to be for that to work? The first-place team scored 76.72. Last week it scored 193.24. That is a drop of 116.52 points in one week, Gil. Elevators with the cable cut come down slower than that."))
    parts.append(gil(
        "In fairness to Adam Calvelage, Daniels was projected for 22.73 and Purdy for 21.65, so the numbers pointed to the man he started. His other eight starters scored 96.20. Spencer Lentz had already clinched the first seed. He beat three teams this week."))
    parts.append(boomer(
        "The seed is safe, Gil. Nothing else on that roster was. His kicker and his best receiver combined for 7.20. Bijan Robinson and Chuba Hubbard gave him 23.40 between them on projections of 39.72. The whole roster went to brunch. I called 20 for Smith-Njigba and missed by 15.80. I also picked Calvelage to win, which makes three straight weeks betting against first place, and this one finally landed. I would like it noted that I was right about the team and wrong about every single player on it."))

    # ---- 2. one point thirty-two
    w, l = card_rows("Beth Couture", "dennis couture")
    parts.append(mcard(
        "m-beth", "Mama Beth by 1.32, and DA is eliminated with 15.80 on his bench", w, l,
        "Justin Jefferson 39.40 on a projection of 15.91, Saquon Barkley 26.30 and Tyler Allgeier 24.30 for Mama Beth. Josh Allen 22.68, Christian McCaffrey 22.30 and Christian Watson 22.30 for DA, with Kyren Williams at 2.00 and Aaron Jones Sr.'s 15.80 on his bench.",
        SCALE))
    parts.append(gil(
        "Mama Beth wins 121.50 to 120.18. The margin, 1.32, is the 36th-closest of 1,471 games in this league since 2009. It is her first win since Week 1 and ends a run of eleven straight losses. Her 121.50 beat ten of the other eleven teams and missed the high score of the week by 0.14. She leads the series 18 and 11. DA is 6 and 7 and eliminated. He outscored nine teams this week and lost. Kyren Williams started for 2.00 with Aaron Jones Sr. at 15.80 on his bench, a swing of 13.80 in a game decided by 1.32."))
    parts.append(boomer(
        "DA needed one game to stay alive. One. And the schedule sent him home to get it. He scored 120.18, which beats nine teams in this league, and he drew one of the two it does not beat, and she lives at his address. Aaron Jones scored 15.80 on his bench. Kyren Williams scored two in his lineup. That is the season, DA. Fourth in the league in points, 1,480.58, and you are done, and you lost it at your own kitchen table. I picked her, by the way. Three weeks in a row I picked her. Twice she lost and I took the blame. This week she won and I am taking the credit and the trophy."))
    parts.append(gil(
        "In fairness to DA, Kyren Williams was projected for 14.69 and Aaron Jones Sr. for 10.18, so he started the back the numbers favored. He has left 99.90 on his bench all season, the fewest in the league. In fairness to Mama Beth, she lost three games this season by fewer than eleven points, and Justin Jefferson's 39.40 was the best start anyone in the league made this week."))
    parts.append(boomer(
        "The cleanest bench in the league all year, Gil. 99.90 for the whole season. And the one time it mattered, the one week the bench held the game, it sat there for sixty minutes. DA went twelve weeks without making that mistake and then made it against the only owner who gets to bring it up at breakfast."))

    # ---- 3. sixty-three and sixty-three
    w, l = card_rows("Adam Hershberger", "Geoff Cavender")
    parts.append(mcard(
        "m-hershberger", "Hershberger by 36.58, over a Cavender bench that held 63.38", w, l,
        "Zach Charbonnet 28.50 and AJ Barner 16.10 for Adam Hershberger, with Rome Odunze's 30.40 and Matthew Golden's 25.60 on his bench. Hunter Henry 10.30 for Geoff Cavender, with Sam Darnold at 6.28, George Pickens at 3.80 and the Jaguars defense at 1.00, and Carnell Tate's 31.70, Jordan Love's 27.76 and the Bears defense's 15.00 on his bench.",
        SCALE))
    parts.append(gil(
        "Adam Hershberger wins 100.06 to 63.48 and is 6 and 7. He is eliminated. Geoff Cavender is 8 and 5 and in third place. He scored 63.48 and left 63.38 on his bench: Carnell Tate 31.70 behind George Pickens's 3.80, Jordan Love 27.76 behind Sam Darnold's 6.28, and the Bears defense 15.00 behind the Jaguars defense's 1.00. His best lineup was 126.86, which wins this game by 26.80 and would have been the high score of the week. The 63.38 is the second-most any owner has left behind in a week this season. Hershberger leads the series 4 and 1."))
    parts.append(boomer(
        "Read those two numbers again. Scored 63.48. Left 63.38. Geoff Cavender built two football teams this week and started the wrong one. Three men on his bench, Tate, Love and the Bears defense, scored 74.46. His nine starters, all nine of them, scored 63.48. His bench beat his lineup three on nine. And here is the part that should keep him up at night: he signed Sam Darnold this week. Went out and got him. Started him for 6.28 with Jordan Love already on the roster scoring 27.76. Geoff went looking for a worse quarterback than the one in his own house and found one."))
    parts.append(gil(
        "In fairness to Geoff Cavender, Ashton Jeanty and Tyler Warren did not play, Darnold was projected for 18.92 to Love's 17.77, and Pickens for 12.91 to Tate's 10.79. Every one of the three starts was the one the projections favored. In fairness to Adam Hershberger, he won by 36.58, and Zach Charbonnet's 28.50 was 12.35 over his projection."))
    parts.append(boomer(
        "And nobody gets to feel good about this game, because Adam Hershberger left 49.40 on his own bench and won by 36. Rome Odunze, 30.40, sitting. Matthew Golden, 25.60, sitting. Jameson Williams started and scored 2.90. Malik Nabers started and scored 3.70. Last week I asked Hershberger for one thing: leave under 15 on the bench. He left 49.40. He beat my number by 34. These two combined to leave 112.78 points on their benches in one game. That is not a matchup. That is a recycling center."))

    # ---- 4. three straight, stopped
    w, l = card_rows("Kent Frenger", "Scott Reisert")
    parts.append(mcard(
        "m-frenger", "Frenger by 16.84, ending a three-game losing streak, with Reisert's Cam Ward at 27.10 on the bench", w, l,
        "Ja'Marr Chase 26.20, Caleb Williams 21.16 and Kenneth Walker III 17.50 for Kent Frenger, with RJ Harvey's 15.10 on his bench. Jahmyr Gibbs 21.00 and Keenan Allen 19.40 for Scott Reisert, with Jared Goff at 15.32, Rico Dowdle at minus 0.20 and Cam Ward's 27.10 on his bench.",
        SCALE))
    parts.append(gil(
        "Kent Frenger wins 119.66 to 102.82, ends a three-game losing streak and is 8 and 5, in second place. Ja'Marr Chase scored 26.20 after 5.60 and 2.00 the two weeks before, and Kenneth Walker III returned with 17.50. Scott Reisert is 7 and 6 and holds the fourth spot on points, 1,505.42. Cam Ward scored 27.10 on his bench behind Jared Goff's 15.32. With Ward in, Reisert scores 114.60 and still loses by 5.06. Frenger leads the series 4 and 3."))
    parts.append(boomer(
        "Scotty Reisert has two quarterbacks and a coin, and the coin hates him. Two weeks ago he benched Goff for Ward and was right by 1.86. So he went back to Goff, and Ward beat him by 5.60 from the bench. So he stayed with Goff, and Ward beat him by 11.78 from the bench. The gap doubles every week, Gil. By the playoffs Cam Ward is going to throw for 400 yards in Scotty's living room while Scotty watches Jared Goff on the other channel. And Rico Dowdle started in the flex and scored minus 0.20. Scotty put a man in his lineup and the man took points out."))
    parts.append(gil(
        "In fairness to Scott Reisert, the quarterback swap does not change the result, and Goff was projected for 19.84 to Ward's 15.56. He has the third-most points in the league. In fairness to Kent Frenger, he left 4.90 behind, and a win on Sunday puts him in the playoffs no matter what else happens."))
    parts.append(boomer(
        "I picked Reisert. Wrong. I called 15 for Ja'Marr Chase and he gave me 26.20. Right. I said a player that good does not vanish three weeks in a row, and he did not. I said the same thing about Kent's losing streak a week early and it cost me. I got the receiver and missed the team, one week late on both, which is about my speed this season."))

    # ---- 5. five straight on 80
    w, l = card_rows("Scott Howard", "Casey Couture")
    parts.append(mcard(
        "m-howard", "Howard by 18.96 for his fifth straight win, on a score that beat four teams", w, l,
        "Bucky Irving 19.30 and James Cook III 13.30 for Scott Howard, with Dak Prescott at 8.82 and Jalen Coker at 1.50. Baker Mayfield 19.36 and Travis Etienne Jr. 15.90 for Casey Couture, with Chris Olave at 1.40, Chig Okonkwo at 2.20 and the Commanders defense at zero.",
        SCALE))
    parts.append(gil(
        "Scott Howard wins 80.42 to 61.46 and is 7 and 6 after starting 0 and 4. He has won five straight. The 80.42 beat four teams this week. Casey Couture is 6 and 7 and eliminated. His 61.46 is the low score of the week, a loss to all eleven teams, and the second-lowest of his 259 games in this league. Six of his nine starters combined for 16.20. Jonathan Taylor did not play. Casey leads the series 7 and 4."))
    parts.append(boomer(
        "Last week Jalen Coker scored 28.20 on Scott Howard's bench and I yelled about it. So this week Howard started him. Coker scored 1.50. Howard chases his lineup decisions down the street, Gil, one week late every time. And he won! Fifth in a row! With 80.42! Seven teams in this league would have beaten that score and Howard drew one of the four who could not. Casey Couture started Chris Olave, D'Andre Swift, Stefon Diggs, Ollie Gordon and Chig Okonkwo and got 16.20 out of the five of them. That is 3.24 a man."))
    parts.append(gil(
        "In fairness to Casey Couture, Jonathan Taylor and Fernando Mendoza did not play, and Baker Mayfield, signed this week, started for 19.36. He left 16.00 behind in a game he lost by 18.96, so his best lineup does not win it either. In fairness to Scott Howard, he has the fifth-most points in the league, 1,458.08, and a win on Sunday finishes him at 8 and 6."))
    parts.append(boomer(
        "I called 15 for D'Andre Swift. He gave me 3.50. I said he was the best running back Casey had left, and I stand by it, which tells you everything about what Casey had left. A week ago Casey was 6 and 6 with a real shot. He needed one good Sunday. He got the second-worst one of his life. Two hundred fifty-nine games, Casey, and you saved the second-worst for the week you were 6 and 6."))

    # ---- 6. the roof, again
    w, l = card_rows("Doug Fields", "Ryan Reed")
    parts.append(mcard(
        "m-fields", "Fields by 46.42 with the high score of the week, 121.64", w, l,
        "Drake London 18.80, Ladd McConkey 17.20 and Isaiah Likely 15.20 for Doug Fields, with Kirk Cousins's 25.68 on his bench behind Joe Burrow's 13.24. Bo Nix 22.42 for Ryan Reed, with Nico Collins at 3.00, Mike Gesicki at 1.70 and the Seahawks defense's 13.00 on his bench.",
        SCALE))
    parts.append(gil(
        "Doug Fields wins 121.64 to 75.22 and is 7 and 6. It is the high score of the week, by 0.14, and he beat all eleven teams. Derrick Henry did not play. His last four scores are 131.06, 64.90, 149.84 and 121.64. Ryan Reed is 4 and 9 and has lost five straight. Fields leads the series 4 and 1."))
    parts.append(boomer(
        "Doug Fields had the best score in the league with Derrick Henry not playing and Joe Burrow giving him 13.24 while Kirk Cousins scored 25.68 on the bench. He left twelve points behind at quarterback and nobody caught him. Audric Estime was projected for 4.26 and scored 13.60. That is what kind of week it was. The bar was on the floor and Doug stepped over it like a champion. And Ryan Reed. Five straight losses. Ryan finally started the right quarterback, Bo Nix, 22.42, and it made no difference at all, because Nico Collins gave him three and his tight end gave him 1.70."))
    parts.append(gil(
        "In fairness to Ryan Reed, Breece Hall and Cam Skattebo did not play, and he chose Bo Nix over Bryce Young correctly, 22.42 to 20.20. He left 15.90 behind, 9.00 of it the Seahawks defense behind the Texans defense. In fairness to Doug Fields, he plays Scott Howard on Sunday for a finish of 8 and 6, and he has never lost to him."))
    parts.append(boomer(
        "Here is my week with Ryan Reed. I called 15 for Bryce Young. Bryce Young scored 20.20. I lost the call, because Ryan benched him. Last week Ryan picked the wrong quarterback, and the one week I bet on him doing it again, he picked the right one. Ryan Reed cannot beat anybody in this league, Gil, but he can beat me, and he does it without even looking up."))

    # ---- THE RACE
    parts.append(race_section())

    # ---- ON THE RECORD
    parts.append('<h2 id="calls">On The Record</h2>')
    parts.append(boomer(
        "Twelve calls came due. Six right, six wrong. Season record 61 and 83. I bet against first place for the third week running and finally hit it, and I lost a call on a quarterback who scored 20.20. Every call is below, in ink."))
    parts.append(graded_list([
        ("Balls Deep", "Jaxon Smith-Njigba clears 20 for Spencer Lentz.", "WRONG",
         "4.20 on a projection of 22.38. I said he was the one receiver on that roster who keeps showing up. He did not show up."),
        ("An alBum Cover", "Adam Calvelage beats Spencer Lentz.", "RIGHT",
         "By 19.88, with 0.40 from his quarterback. Third try betting against first place. I will take it and I will not ask how."),
        ("Berlin Blitz", "Ja'Marr Chase clears 15 for Kent Frenger.", "RIGHT",
         "26.20, after 5.60 and 2.00. More than triple the last two weeks put together."),
        ("Simba St. Gibbs Lion Kings", "Scott Reisert beats Kent Frenger.", "WRONG",
         "Lost by 16.84 with 27.10 on the bench at quarterback. I bet on the man who has Gibbs. Gibbs gave him 21. The flex gave some back."),
        ("Hawk Tua Tagovailoa", "Geoff Cavender beats Adam Hershberger.", "WRONG",
         "Lost by 36.58 with 63.38 on the bench. I bet with his record. His record did not set the lineup."),
        ("Holy Rollers", "Adam Hershberger leaves under 15 on his bench in Week 13.", "WRONG",
         "49.40. I asked for under 15 and he more than tripled it. He won anyway, which is not the point and he knows it."),
        ("The Scranton Strangler", "Scott Howard beats Casey Couture.", "RIGHT",
         "By 18.96, his fifth straight. I asked him to start his points. He started Jalen Coker. We are both counting it."),
        ("One Under akaThe Mulligan", "D'Andre Swift clears 15 for Casey Couture.", "WRONG",
         "3.50. I asked D'Andre Swift for 15 and he sent back a decimal."),
        ("BearDown", "Bryce Young clears 15 for Ryan Reed.", "WRONG",
         "Young scored 20.20 and did it from the bench. Reed started Bo Nix, who scored 22.42. He got it right and I got it wrong on the same decision."),
        ("Cosby Copperheads", "Doug Fields beats Ryan Reed.", "RIGHT",
         "By 46.42. I bet a bad Doug still beats Ryan Reed. I got a good Doug and it was not close."),
        ("DA The Badenov's", "Josh Allen clears 20 for DA.", "RIGHT",
         "22.68, a week after 3.54. The quarterback did his part. The running back spot did the rest."),
        ("Momma's Boys", "Mama Beth beats DA.", "RIGHT",
         "By 1.32. Third week in a row I picked her, and this one I get to keep."),
    ]))
    parts.append(gil(
        "Six right, six wrong. Twelve new ones for Week 14, one per team. Nobody in this league has the week off, but the Cardinals and Cowboys do. The Vikings and Patriots play Thursday night, the Bills and Packers Sunday night, and the Steelers and Jaguars Monday night."))
    parts.append(calls_list([
        ("Berlin Blitz", "Kent Frenger beats Spencer Lentz.",
         "Spencer leads the series 16 and 11 and won 134.26 to 118.70 in Week 3. Kent needs it: a win puts him in. Spencer has the first seed locked and just scored 76.72. Trey McBride is on the bye for Kent. I have bet against first place three weeks running and the last one finally hit, so I am pressing my luck like a man who has learned nothing."),
        ("Balls Deep", "Chuba Hubbard clears 15 for Spencer Lentz.",
         "45.00 in Week 12 and 11.20 in Week 13. Carolina is home to New Orleans. I am betting the first-place team does not get 23 from its two running backs twice in a row. If it does, I will read the roster out loud again, slower."),
        ("Hawk Tua Tagovailoa", "Geoff Cavender beats Casey Couture.",
         "Casey leads the series 3 and 2, and Cavender won 89.04 to 76.18 in Week 3. A win and Geoff is in. A loss and he is 8 and 6 hoping points he does not have will save him. Casey is eliminated and just scored 61.46. All Geoff has to do is start the right nine. I know what I just said."),
        ("One Under akaThe Mulligan", "Jonathan Taylor clears 15 for Casey Couture.",
         "34.40 in Week 12, and Indianapolis is at Philadelphia. Casey has nothing to play for but a say in who gets in, and Taylor is the one player on that roster who can still wreck somebody's Sunday."),
        ("Simba St. Gibbs Lion Kings", "Scott Reisert beats Adam Hershberger.",
         "The series is 4 and 4, and Reisert won 160.76 to 89.88 in Week 3. Reisert holds the fourth spot and has 47.34 more points than the next 7 and 6 team. Jahmyr Gibbs is home to Tennessee. I am betting on Scotty one more time, and I am asking him, as a friend, to flip the quarterbacks."),
        ("Holy Rollers", "Adam Hershberger leaves under 20 on his bench in Week 14.",
         "29.90 and 49.40 the last two weeks. I asked for under 15 and got laughed at, so I moved the line to 20 to give the man some room. Rome Odunze and Matthew Golden scored 56 on that bench. Start one of them, Adam. Either one. Surprise me."),
        ("The Scranton Strangler", "Scott Howard beats Doug Fields.",
         "Fields leads the series 13 and 0, including 105.48 to 84.54 in Week 3. Nobody beats anybody fourteen straight times. Howard has won five in a row and the winner finishes 8 and 6. Dak Prescott is on the bye, so Howard has a decision to make at quarterback, and I have seen how he makes decisions. I am betting on him anyway."),
        ("Cosby Copperheads", "Doug Fields scores 100 or more in Week 14.",
         "131.06, 64.90, 149.84 and 121.64. Three of the last four cleared 120 and Derrick Henry is back, home to Tampa Bay. Yes, I picked Howard to beat him. Doug can score 100 and lose. Doug can do anything. That is the whole problem with Doug."),
        ("An alBum Cover", "Jayden Daniels clears 15 for Adam Calvelage.",
         "0.40 this week on a projection of 22.73. Washington is home to Houston. Josh Allen scored 3.54 in Week 12 and I bet on him to bounce back and he did. For this to count Calvelage has to start Daniels again over Brock Purdy, and after 0.40 that takes a strong stomach. CeeDee Lamb and Brandon Aubrey are on the bye, so he needs every point he can find."),
        ("Momma's Boys", "Mama Beth beats Adam Calvelage.",
         "The series is 4 and 4, and Calvelage won 111.68 to 77.92 in Week 3. She scored 121.50 this week and Zay Flowers and Mark Andrews are back from the bye. Calvelage needs the game to make the playoffs. So did DA. I am on her side of the table for the fourth week in a row."),
        ("DA The Badenov's", "DA beats Ryan Reed.",
         "DA leads the series 5 and 4, and Reed won 112.00 to 101.96 in Week 3. DA scored 120.18 this week and lost. Reed has lost five straight. There is nothing on the line but pride, and DA has a lot of that to win back after the week he just had."),
        ("BearDown", "Ryan Reed scores 85 or more in Week 14.",
         "64.50 and 75.22 the last two weeks. Breece Hall is back, home to Denver. I bet on a number last time, 95, and missed by 30.50, so I came down ten. Ryan, I am meeting you more than halfway."),
    ]))

    # ---- HARDWARE
    parts.append('<h2 id="hardware">The Hardware</h2>')
    parts.append(gil(
        "One piece of hardware per owner per week. Sit of the Week goes first to a benching that cost a game, then by size. When an owner already holds one, the next name in line takes it."))
    parts.append(award(
        "good", "Owner of the Week", "Doug Fields · Cosby Copperheads",
        "121.64, the high score of the week, and a win over all eleven teams. He won by 46.42 with Derrick Henry not playing. Drake London scored 18.80, Ladd McConkey 17.20 and Isaiah Likely 15.20. Mama Beth was second at 121.50 and holds Start of the Week.",
        "First Owner of the Week of his season, and he won it by 0.14 with Kirk Cousins scoring 25.68 on his bench. Two weeks ago Doug was Worst Owner. Last week he had Start of the Week. Now this. Three weeks, three different trophies, and one of them was for being terrible. Doug is not having a season. He is working his way through the trophy case."))
    parts.append(award(
        "bad", "Worst Owner of the Week", "Geoff Cavender · Hawk Tua Tagovailoa",
        "63.48 scored and 63.38 left behind, the most in the league this week. Carnell Tate, Jordan Love and the Bears defense scored 74.46 on his bench, more than his nine starters. His best lineup, 126.86, would have been the high score of the week. He beat one team. Casey Couture's 61.46 was the low score, and Casey's best lineup was 77.46.",
        "First Worst Owner of Geoff's season, and he did it with the best roster in the league this week. That is the part I cannot get past. The top score on the board was sitting in his locker room and he sent out the junior varsity. He is 8 and 5, Gil. Third place. With one week to go and a playoff spot to lock up, the man misplaced half his team."))
    parts.append(award(
        "good", "Start of the Week", "Mama Beth · Justin Jefferson, 39.40",
        "Projected for 15.91, so 23.49 over, the biggest gap of the week and the best start anyone made. Saquon Barkley's 26.30 for her was 13.36 over and second. Zach Charbonnet's 28.50 for Adam Hershberger was 12.35 over and third.",
        "First Start of the Week of her season, and the next name on the list was hers too. Jefferson 39.40, Barkley 26.30, Allgeier 24.30. That is 90 points from three players in a game she won by 1.32. Every one of them was needed. Mama Beth waited through eleven straight losses for a win and then built it out of exactly enough."))
    parts.append(award(
        "bad", "Sit of the Week", "DA · Aaron Jones Sr., 15.80 on the bench",
        "The only benching that cost a game by itself this week. Kyren Williams started for 2.00, a 13.80 swing in a game DA lost by 1.32. Adam Calvelage's Brock Purdy behind Jayden Daniels was 31.92 and the biggest of the week, and Calvelage won. Geoff Cavender's Carnell Tate behind George Pickens was 27.90, and Cavender holds Worst Owner.",
        "First Sit of the Week of DA's season. Twelve weeks of the cleanest bench in the league and then this, in the one game that decided his year, by 1.32, at home. Calvelage benched a 32 and won by twenty. DA benched a 15.80 and it ended his season. The size of the mistake never matters, DA. The timing does."))
    parts.append(award(
        "bad", "Waste of the Week", "Adam Hershberger · 49.40 left behind, and he won",
        "Rome Odunze scored 30.40 on his bench behind Jameson Williams's 2.90, and Matthew Golden 25.60 behind Malik Nabers's 3.70. His best lineup was 149.46. He is second in the league in points left on the bench for the season, at 253.60, behind Scott Howard's 282.90.",
        "First Waste of the Week of his season, which surprises me, because he has been wasting things since September. 149.46 was right there. He would have had the best score in the league by 27.82. Instead he won an ugly one, got eliminated the same day, and left two receivers on the bench who scored 56. Adam, the season is over. You can start them now. Nobody is going to stop you."))

    # ---- LEDGER
    parts.append('<h2 id="ledger">The Bench Ledger</h2>')
    parts.append(boomer(
        "All twelve of you, every week, all season. Scott Howard still leads at 282.90 and only added 8.60, so somebody check on him. Adam Hershberger is second at 253.60 after putting 49.40 on the pile. Ryan Reed is third at 208.06. Geoff Cavender added 63.38 in one week, which is more than DA left in his first eight weeks combined. And DA still has the cleanest bench in the league at 99.90. He left 16.80 this week. It was the wrong 16.80."))
    parts.append(ledger(ledger_rows(FACTS, SEASON), 13, season_note=(
        "Season totals come from the season ledger through Week 13. Scott Howard leads at 282.90, Adam Hershberger is second at 253.60, Ryan Reed third at 208.06. DA has left the fewest, 99.90.")))
    parts.append(gil(
        "Two benches cost a game this week. Geoff Cavender left 63.38 and lost by 36.58. DA left 16.80 and lost by 1.32. Adam Hershberger left 49.40 and won by 36.58, and Adam Calvelage left 33.92 and won by 19.88."))
    parts.append(boomer(
        "Cavender left 63.38 and lost by 36.58. Hershberger left 49.40 and won by 36.58. Same game, same number, and only one of them has to explain it. Meanwhile Scott Howard started a 1.50 and ran his streak to five."))

    # ---- WIRE
    parts.append('<h2 id="wire">The Waiver Wire</h2>')
    parts.append(gil(
        "<strong>Best move that made a lineup:</strong> Casey Couture signing Baker Mayfield, who started and scored 19.36, for Kyler Murray. Adam Hershberger's AJ Barner started for 16.10 and was next. Spencer Lentz's Devaughn Vele and Cade Otton started for 10.50 and 7.80, and DA's Packers defense started for 10.00."))
    parts.append(gil(
        "<strong>Worst move by a team still playing for a playoff spot:</strong> Geoff Cavender signing Sam Darnold, who started for 6.28 with Jordan Love's 27.76 on the bench, and the Jaguars defense, which started for 1.00 with the Bears defense's 15.00 on the bench."))
    parts.append(boomer(
        "One for the family file. DA released the Commanders defense. Casey Couture claimed it off waivers, started it, and it scored zero. DA threw it out and Casey went through the trash. Kent Frenger signed RJ Harvey, who scored 15.10, and left him on the bench, and won anyway, because it was that kind of week."))
    parts.append(gil(
        "Twenty-four moves went through, eleven more than last week."))

    # ---- NEXT
    parts.append('<h2 id="next">Next Sunday</h2>')
    parts.append(gil(
        "Kent Frenger at Spencer Lentz, Geoff Cavender at Casey Couture, Scott Reisert at Adam Hershberger, Scott Howard at Doug Fields, Adam Calvelage at Mama Beth, and Ryan Reed at DA. It is the last week of the regular season. Spencer Lentz has the first seed. Frenger and Cavender are each in with a win. Howard and Fields play each other and the winner finishes 8 and 6. Reisert and Calvelage each need a win and then the points. The Cardinals and Cowboys are on the bye, and the Vikings and Patriots play Thursday night."))
    parts.append(boomer(
        "Howard at Fields is the one I am clearing my afternoon for. Zero and thirteen, and the loser is finished. Geoff Cavender has to beat a man who just scored 61.46 and I am still nervous for him. Calvelage has to go through Mama Beth, and the last owner who needed a win off her is cleaning out his locker. And Kent gets a first-place team that just scored 76.72. I picked Kent. That is four straight weeks betting against first place, and I would like it to stop being interesting."))
    return "".join(parts)


if __name__ == "__main__":
    body = build()
    nav = NAV if 'id="race"' in body else NAV.replace('<li><a href="#race">The Race</a></li>', "")
    doc = booth.page(
        "dlffl", 13, HEADLINE, DEK, body, META, "dlffl-week-13.png", nav=nav,
        published="2026-12-10T01:00:00-05:00",
    )
    booth.sweep(doc)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs", "dlffl", "week-13.html")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(doc)
    print("wrote", out, len(doc), "bytes")
