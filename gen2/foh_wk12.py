"""Friends of Herb, Week 12. Editorial.

Boomer runs SCORCHING (standing from Week 6). Gil is the straight man. Nobody is safe, Spencer gets no
alibis and never gloats, clean language on the page, roast cap and Gil defenses apply. No new segment:
THE RACE (through the playoff cut) after the Scoreboard. No series line on the cards, no Owner
Spotlight. Nothing on this page refers to any other league, and the copy never says or implies who
writes the Booth.

Outlier engine, Week 12. HEADLINE: Bob Dorsch 201.30, the highest score in 2,728 team-weeks since 2011
(old mark Michael Turner 197.60, 2016 Week 3); Matt Davis eight straight over Michael Smith; Jahmyr
Gibbs 49.70 for Davis (17th-best start of 11,306). PROMOTE: Spencer Lentz by 92.94 and seven straight
over Aaron Jezioro; Dorsch by 90.76; Davis 173.54 (5th-best of his 246); Turner 59.20 and Jezioro
61.02. The page leads with Dorsch: record score, 36.00 left behind (best lineup 237.30), and
eliminated the same week (5 and 6, cannot pass four teams that already have eight wins).

Verified against foh_wk12_facts.json, foh_season.json, foh_wk12_insights.json, foh_race_wk12.json and
gen2/data/foh_games.json.
"""
import json
import os

import booth
import race
from booth import award, boomer, byecard, calls_list, gil, graded_list, jump, ledger, mcard
from compute import DATA, by_owner, ledger_rows, load

FACTS = load("foh_wk12_facts.json")
SEASON = load("foh_season.json")
T = by_owner(FACTS)
SCALE = max(t["score"] + t["left"] for t in FACTS["perTeam"])

NAV = (
    '<nav class="nav" aria-label="Sections"><ul>'
    '<li><a href="#board">The Scoreboard</a></li>'
    '<li><a href="#race">The Race</a></li>'
    '<li><a href="#freiermuth">The Freiermuth Rule</a></li>'
    '<li><a href="#calls">On The Record</a></li>'
    '<li><a href="#hardware">The Hardware</a></li>'
    '<li><a href="#ledger">The Bench Ledger</a></li>'
    '<li><a href="#wire">The Waiver Wire</a></li>'
    '<li><a href="#next">Next Sunday</a></li></ul></nav>'
)

HEADLINE = "Bob Dorsch Scored 201.30, The Most This League Has On Record, Left 36 More On His Bench, And Was Eliminated The Same Week."
DEK = (
    "The 201.30 is the first 200 in 2,728 team-weeks since 2011 and beat a mark that had stood since 2016. His best lineup was 237.30. He is 5 and 6, four teams already have eight wins, and he is out. Matt Davis scored 173.54 on a third straight perfect lineup, beat Michael Smith for the eighth straight time and passed Spencer Lentz for the most points in the league. Three teams are 8 and 3, one game out of first. Aaron Jezioro started a tight end who did not play, for the second straight week. Boomer went 5 and 6."
)
META = (
    "Gil and Boomer call Week 12 of Friends of Herb: Bob Dorsch scores 201.30, the highest score on record, and is eliminated the same week, Matt Davis beats Michael Smith for the eighth straight time, three teams are 8 and 3, and the race for four playoff spots with two weeks left."
)


def card_rows(win_owner, lose_owner):
    w, l = T[win_owner], T[lose_owner]
    return (
        {"team": w["name"], "owner": SEASON["owners"][win_owner]["display"], "score": w["score"], "left": w["left"]},
        {"team": l["name"], "owner": SEASON["owners"][lose_owner]["display"], "score": l["score"], "left": l["left"]},
    )


def race_section():
    """THE RACE: data from the FantasyPros pull after the ESPN roll, copy from race_wk12_copy.py."""
    p = os.path.join(DATA, "foh_race_wk12.json")
    if not os.path.exists(p):
        return '<h2 id="race">The Race</h2>'
    import race_wk12_copy
    return race.render(json.load(open(p)), race_wk12_copy.FOH_COPY)


def build():
    parts = []
    teams = [(t["name"], SEASON["owners"][t["owner"]]["display"]) for t in FACTS["perTeam"]]
    parts.append(jump(teams))

    parts.append('<h2 id="board">The Scoreboard</h2>')

    # ---- 1. two hundred and one
    w, l = card_rows("Bob Dorsch", "Rahul Pahuja")
    parts.append(mcard(
        "m-dorsch", "Dorsch by 90.76 with 201.30, the highest score this league has on record", w, l,
        "DeVonta Smith 45.50 on a projection of 12.06, Rhamondre Stevenson 42.00, Bijan Robinson 27.30 and Zay Flowers 24.50 for Bob Dorsch, with Jalen Coker's 27.20 and the Steelers defense's 25.00 on his bench. C.J. Stroud 29.54 and Jaxon Smith-Njigba 28.30 for Rahul Pahuja, with Bryce Young's 25.16 on his bench.",
        SCALE, key=True))
    parts.append(gil(
        "Bob Dorsch wins 201.30 to 110.54. It is the highest score in 2,728 team-weeks in this league since 2011, when the weekly records begin, and the first to reach 200. The old mark was Michael Turner's 197.60 in Week 3 of 2016. Dorsch now has four of the nine highest scores on record. He left 36.00 on his bench, so his best lineup was 237.30. The margin, 90.76, is the 18th-largest in 1,364 games, and it ended Rahul Pahuja's five-game winning streak in the series, which Dorsch leads 15 and 8. Dorsch is 5 and 6. He cannot finish better than 7 and 6, four teams already have eight wins, and he is eliminated."))
    parts.append(boomer(
        "Two hundred and one. Nobody on record in this league had seen a score that started with a two, and Bob Dorsch scored 69 last week. Sixty-nine. He nearly tripled it. And here is the part I cannot get past, Gil. He left 36 on the bench. Jalen Coker, who he signed this week, scored 27.20 sitting down while Saquon Barkley started and scored 0.70. The Steelers defense scored 25 behind a defense that scored 20. The record is 201.30 and it should be 237.30. He set the mark with 36 points still sitting on the bench. And he got eliminated anyway. Highest score on record and out of the playoffs, same day, and he is the defending champion."))
    parts.append(gil(
        "In fairness to Bob Dorsch, Saquon Barkley was projected for 14.13 and Jalen Coker for 7.64, so the lineup was the reasonable one, and this week is not what ended his season. He was 4 and 6 coming in. In fairness to Rahul Pahuja, 110.54 beat four teams, C.J. Stroud and Jaxon Smith-Njigba scored 57.84 between them, and he left 15.40 behind, 11.00 of it Kyle Monangai behind Matthew Golden."))
    parts.append(boomer(
        "Rahul scored 173 two weeks in a row and I called him a machine. Since then: 110.86, 110.54, two losses, and his chance to make the playoffs went from 67% to 27%, by FantasyPros. The machine is fine. It just keeps getting parked in front of somebody having the day of his life. Last week it was Dak Prescott's 44.90. This week it was the highest score anybody has on record. I picked Rahul both times. Rahul, stay away from me."))

    # ---- 2. eight straight
    w, l = card_rows("Matt Davis", "Michael Smith")
    parts.append(mcard(
        "m-davis", "Davis by 44.10 on a perfect lineup, his eighth straight win over Smith", w, l,
        "Jahmyr Gibbs 49.70 on a projection of 25.04, Bucky Irving 30.70 and Joe Burrow 21.14 for Matt Davis, with T.J. Hockenson at 15.80 the week he signed him. Jonathan Taylor 33.40 and Dak Prescott 29.54 for Michael Smith, with Mike Evans at 4.90.",
        SCALE))
    parts.append(gil(
        "Matt Davis wins 173.54 to 129.44 and is 8 and 3 with three straight wins. He set a perfect lineup for the third week in a row, and the 173.54 is the fifth-best game of his 246 in this league. Jahmyr Gibbs's 49.70 is the 17th-best start in this league since 2018, out of 11,306. Davis has beaten Michael Smith eight straight times and leads the series 15 and 7. He also passed Spencer Lentz for the most points in the league, 1,491.36 to 1,474.46. Smith's 129.44 is the 51st-most points in a loss in 1,364 games. He is 7 and 4, a game behind the fourth spot."))
    parts.append(boomer(
        "I picked Davis and I am keeping it, but I want it noted that Michael Smith scored 129.44 and lost by 44. He left 1.90 on his bench. Jonathan Taylor gave him 33, Dak gave him 29, and he walked into a man whose running back scored 49.70. Eight straight losses to Davis. At some point it stops being a rivalry and starts being a tradition. And here is the insult. Bob Dorsch released T.J. Hockenson this week. Davis signed him, started him and got 15.80. Last week it was the Texans defense. That is two straight weeks Davis has started something Bob threw out, and he is 2 and 0 doing it."))
    parts.append(gil(
        "In fairness to Michael Smith, 129.44 beat five of the other nine teams that played, and no lineup on his roster wins this game: his best was 131.34. Puka Nacua is on injured reserve. He is 7 and 4 and plays the first-place team on Sunday."))
    parts.append(boomer(
        "I called 25 for Dak and he scored 29.54. Dak Prescott has scored 119.86 for Smith in three weeks and Smith went 2 and 1, and the one was to Davis, because the one is always to Davis."))

    # ---- 3. the tight end who was not there
    w, l = card_rows("Spencer Lentz", "Aaron Jezioro")
    parts.append(mcard(
        "m-lentz", "Spencer by 92.94, his seventh straight over Jezioro, who started a tight end who did not play", w, l,
        "Chuba Hubbard 44.00 on a projection of 16.58, Javonte Williams 33.80, and 18.00 each from Ka'imi Fairbairn and the Vikings defense for Spencer Lentz, with Patrick Mahomes at 7.16 and Colston Loveland at minus 1.00. Carnell Tate 20.10 and Trevor Lawrence 16.42 for Aaron Jezioro, with Ja'Marr Chase at 2.00 and Rome Odunze's 24.70 on his bench.",
        SCALE))
    parts.append(gil(
        "Spencer Lentz wins 153.96 to 61.02 and is 9 and 2 with eight straight wins. The margin, 92.94, is the 14th-largest in 1,364 games in this league since 2011 and the second-largest in this series, 0.64 behind the 93.58 of 2018. He has beaten Aaron Jezioro seven straight times and leads the series 13 and 7. Jezioro's 61.02 is the 60th-lowest score in 2,728 team-weeks. He started Brock Bowers, who did not play, at tight end, and left Rome Odunze's 24.70 on his bench behind Ja'Marr Chase's 2.00. He is 4 and 7, has lost three straight and is eliminated."))
    parts.append(boomer(
        "Aaron Jezioro won three titles in a row once. This week he started a tight end who was not playing, and it was not a secret, because ESPN had the man down for zero. It says so right next to the name. Then he benched Rome Odunze, 24.70, for Ja'Marr Chase, 2.00, which I understand, because it is Ja'Marr Chase, and I am holding it against him anyway. Now the winner. Spencer Lentz set a perfect lineup, and I want to tell you how. Three of the five men on his bench did not play. You cannot sit the wrong man when the bench looks like a doctor's office. His quarterback scored 7.16. His tight end scored minus one. He started Brian Thomas Jr. for 1.20. Three starters, 7.36 points, and he won by 92.94 because Chuba Hubbard scored 44."))
    parts.append(gil(
        "In fairness to Aaron Jezioro, Brock Purdy did not play either, Trevor Lawrence finished 12.88 under his projection, and Chase was projected for 20.63 to Odunze's 9.25. His best lineup was 84.52, which does not win the game."))
    parts.append(boomer(
        "I called under ten on Spencer's bench and he left zero, so that is a win for me, and I got it because three of the five men on his bench were in street clothes. I also called 20 for Brock Purdy, and Purdy did not play. Jezioro had a quarterback who was out on his bench and a tight end who was out in his lineup."))

    # ---- 4. the low score
    w, l = card_rows("Aron Rogers", "Michael Turner")
    parts.append(mcard(
        "m-rogers", "Rogers by 74.72, and he is one game out of first", w, l,
        "D'Andre Swift 25.70, Amon-Ra St. Brown 20.10 and CeeDee Lamb 18.90 for Aron Rogers, with Jacory Croskey-Merritt's 14.70 on his bench. Chris Olave 18.40 and Drake London 15.80 for Michael Turner, with Jayden Daniels at 7.10 on a projection of 26.19.",
        SCALE))
    parts.append(gil(
        "Aron Rogers wins 133.92 to 59.20 and is 8 and 3. The margin, 74.72, is the 51st-largest in 1,364 games. He left 5.50 behind and has left 73.48 all season, the fewest in the league. He has beaten Michael Turner three straight times and leads the series 10 and 5. Turner's 59.20 is the low score of the week and the 41st-lowest in 2,728 team-weeks. J.K. Dobbins and Josh Jacobs were in his lineup with projections of zero and scored zero. He is 1 and 10 with nine straight losses."))
    parts.append(boomer(
        "Last week Michael Turner started three men on their bye, and I said this week would be simple, because no NFL team was off. I said he could not start a man on his bye if he tried. So Turner started the same two running backs who gave him zero in Week 10 and zero in Week 11, and they gave him zero. Three weeks. Same two men. Fifty-six, fifty-four, fifty-nine. That is his last three weeks, and the 59.20 is the good one."))
    parts.append(gil(
        "In fairness to Michael Turner, Lamar Jackson is on injured reserve, Jayden Daniels finished 19.09 under his projection, and the best lineup on his roster was 70.90. The only running back on his bench, Breece Hall, scored 2.30. Nothing he could have set comes within sixty points of winning this game."))
    parts.append(boomer(
        "Gil is right. I looked at that bench and there is nobody on it. The quarterback Aaron Rodgers is on it, and he does not have an NFL team. Turner has the bye next week, and I say this with love: it is the best matchup he has had since September. Now the winner, the owner, Aron Rogers. 133.92, 5.50 on the bench, 8 and 3. He is the least interesting good team in the league and that is the highest praise I have."))

    # ---- 5. three and a half from the quarterback
    w, l = card_rows("Eric Olson", "Billy Norton")
    parts.append(mcard(
        "m-olson", "Olson by 14.40 with Josh Allen at 3.54", w, l,
        "Chris Rodriguez Jr. 21.80 the week he signed him, Trey McBride 15.70 and Cam Little 15.00 for Eric Olson, with Josh Allen at 3.54 on a projection of 20.38 and Emeka Egbuka's 16.90 on his bench. James Cook III 21.00 and Omarion Hampton 20.90 for Billy Norton, with DJ Moore at 2.50 and Juwan Johnson at zero.",
        SCALE))
    parts.append(gil(
        "Eric Olson wins 105.84 to 91.44 and is 8 and 3, holding the fourth playoff spot. Josh Allen scored 3.54 on a projection of 20.38, the 63rd-worst miss by a starter projected for ten or more in this league since 2018, and Olson won anyway. Chris Rodriguez Jr., signed this week, led his lineup with 21.80. Billy Norton is 2 and 9. He left 2.30 behind and his best lineup was 93.74."))
    parts.append(boomer(
        "Eric Olson's quarterback scored 3.54 and he won. Billy, I need you to sit with that. Josh Allen gave the man three and a half points, Olson benched a 16.90 for a 5.20 on top of it, and you still lost by two touchdowns. I called 20 for Allen and missed by 16.46. Olson got rescued by a running back he found on the wire this week, which is the second-best thing anybody found all week, behind Bob Dorsch finding 201 points."))
    parts.append(gil(
        "In fairness to Billy Norton, James Cook III and Omarion Hampton scored 41.90 between them, the Jets defense scored 12.00, and he set nearly the best lineup he had. Kirk Cousins was projected for 21.72 and scored 11.24. Ladd McConkey, the subject of last week's call, was on his bench for 4.80, and DJ Moore started and scored 2.50."))
    parts.append(boomer(
        "I called Ladd McConkey to start. Billy benched him. McConkey scored 4.80 and the man who started scored 2.50, so Billy chose between two receivers and both of them took the day off. Juwan Johnson started at tight end and scored zero. Two running backs gave him 41.90 and the other seven starters gave him 49.54. Billy Norton has won this league four times, Gil. I keep saying it out loud to see if it starts sounding true."))

    # ---- the bye
    o = T["Ryan Kelly"]
    parts.append(byecard(
        "m-bye", "Ryan Kelly on the bye: 96.30, with Blake Corum's 29.50 on his bench",
        {"team": o["name"], "owner": "Ryan Kelly", "score": o["score"], "left": o["left"]},
        "Caleb Williams 30.30 and Tyler Allgeier 16.10 for Ryan Kelly, with Blake Corum's 29.50 on his bench behind Cam Skattebo's 6.80. Bye-week scores never take a trophy and do not count in the standings.",
        SCALE))
    parts.append(gil(
        "Ryan Kelly had the bye and is 2 and 8. His lineup scored 96.30 and he left 30.00 behind, 22.70 of it Blake Corum behind Cam Skattebo. His best lineup was 126.30."))
    parts.append(boomer(
        "I called 100 for Ryan on his week off and he gave me 96.30, with 29.50 sitting on the bench in the same position. He missed my number by 3.70 and the answer was right there. On a week that did not count, Ryan still found a way to cost somebody, and the somebody was me."))

    # ---- THE RACE
    parts.append(race_section())

    # ---- FREIERMUTH RULE
    parts.append('<h2 id="freiermuth">The Freiermuth Rule</h2>')
    parts.append(gil(
        "The rule: do not leave the answer on your own bench. Nobody broke it this week. All five losers lost by more than their benches held. Billy Norton came closest: he left 2.30 behind and lost by 14.40. Aaron Jezioro left 23.50 and lost by 92.94. Bob Dorsch left 36.00, the most in the league, and won by 90.76."))
    parts.append(boomer(
        "The rule is about leaving the answer on your bench. Bob left a second answer on his bench after already turning in the best one on record. I do not have a rule for that. Nobody has ever needed one."))

    # ---- ON THE RECORD
    parts.append('<h2 id="calls">On The Record</h2>')
    parts.append(boomer(
        "Eleven calls came due. Five right, six wrong. Season record 58 and 62. I picked Rahul over Bob Dorsch in the week Bob Dorsch broke the league. Every call is below, in ink."))
    parts.append(graded_list([
        ("Napoleon's Army", "Michael Turner clears 80 in Week 12.", "WRONG",
         "59.20, with two starters at zero. I asked for 80 and said I would settle for nine men. He sent seven."),
        ("Kim Jong Un Pleasure Squad", "Aron Rogers beats Michael Turner.", "RIGHT",
         "By 74.72. Three straight in the series."),
        ("Dallas Dawgs", "Matt Davis beats Michael Smith.", "RIGHT",
         "By 44.10. That is eight straight over Smith."),
        ("Midget Grinders", "Dak Prescott clears 25 again for Michael Smith.", "RIGHT",
         "29.54. Three straight weeks over 25 and 119.86 in all. I should have picked Dak in September and gone home."),
        ("Pack Up", "Rahul Pahuja beats Bob Dorsch.", "WRONG",
         "Lost by 90.76 to the highest score on record. Sixteen seasons of weekly scores, and I bet on Rahul the one week that could not work."),
        ("WPB Steel City", "Bob Dorsch scores 100 or more in Week 12.", "RIGHT",
         "201.30. I asked for 100. He doubled it and kept going."),
        ("Colorado Narcoleptic Kestrels", "Josh Allen clears 20 for Eric Olson.", "WRONG",
         "3.54. Off by 16.46. Olson won anyway, which is more than I can say for me."),
        ("I Loved You Tom Brady", "Ladd McConkey starts for Billy Norton in Week 12.", "WRONG",
         "Benched, and he scored 4.80 there. DJ Moore started and scored 2.50. I lost the call and Billy lost 2.30 points. Nobody came out ahead."),
        ("| croup", "Brock Purdy clears 20 again for Aaron Jezioro.", "WRONG",
         "Purdy did not play and was not in the lineup."),
        ("Balls Deep", "Spencer Lentz leaves under ten on his bench in Week 12.", "RIGHT",
         "Zero. A perfect lineup, with three of the five men on his bench not playing. I will take it. I do not have to respect it."),
        ("Old Man Smashers", "Ryan Kelly clears 100 on his bye.", "WRONG",
         "96.30, with Blake Corum's 29.50 on the bench. Missed by 3.70 on a week that did not count."),
    ]))
    parts.append(gil(
        "Five right, six wrong. Eleven new ones for Week 13, one per team. Michael Turner has the bye. Four NFL teams are off: the Colts, Raiders, Jets and Ravens. The Chiefs and Rams play Thursday night, and the Cowboys and Seahawks play Monday night."))
    parts.append(calls_list([
        ("Napoleon's Army", "Jayden Daniels clears 20 for Michael Turner on the bye.",
         "7.10 this week on a projection of 26.19. Washington is at Tennessee. Nothing counts for Turner on Sunday, so I am not asking for a score. I am asking for one quarterback to have one good day for a man who has not won since Week 3."),
        ("Old Man Smashers", "Ryan Kelly beats Aaron Jezioro.",
         "Kelly leads the series 10 and 7, and Jezioro has won the last two, including 77.96 to 52.52 in Week 2. Both are eliminated. Blake Corum scored 29.50 on Kelly's bench this week, and the Rams host the Chiefs on Thursday night. I am betting Ryan puts him in."),
        ("| croup", "Rome Odunze starts for Aaron Jezioro in Week 13.",
         "24.70 on the bench this week behind a 2.00. Brock Bowers has been in that lineup at zero two weeks running and is on the bye now, so I am leaving tight end alone. Chicago is home to Jacksonville. I just want to see Odunze in the lineup, Jezioro."),
        ("Kim Jong Un Pleasure Squad", "Aron Rogers beats Billy Norton.",
         "Rogers leads the series 9 and 8 and has won the last four, including 125.20 to 93.18 in Week 2. He is 8 and 3 and a win keeps him level with Davis and Olson or better. Jared Goff and Amon-Ra St. Brown are at Atlanta. I am betting on the cleanest bench in the league."),
        ("I Loved You Tom Brady", "James Cook III clears 15 for Billy Norton.",
         "21.00 this week, and Buffalo is at New England. Billy has two running backs who scored 41.90 between them and seven other starters who scored 49.54. I am betting on the half that works."),
        ("Midget Grinders", "Michael Smith beats Spencer Lentz.",
         "Smith has won the last two meetings, including 122.66 to 103.76 in Week 2, and Spencer leads the series 12 and 11. Spencer has won eight straight. The record for consecutive wins in one season in this league is nine, and Michael Smith is one of the two men who hold it, from 2014. He gets to defend it in person. Jonathan Taylor is on the bye. I am betting on Smith anyway, because Dak has scored 119.86 in three weeks."),
        ("Balls Deep", "Patrick Mahomes clears 15 for Spencer Lentz.",
         "7.16 this week on a projection of 20.80. Kansas City is at the Rams on Thursday night. His tight end scored minus one and is listed as out. I am betting the quarterback, at least, shows up."),
        ("Pack Up", "Rahul Pahuja beats Eric Olson.",
         "Olson leads the series 5 and 3, and Rahul won 130.20 to 111.22 in Week 2. Rahul is 6 and 5 and has to win. Olson is 8 and 3 and won this week with his quarterback at 3.54. Rahul has more points on the season, 1,369.74 to 1,305.92. I picked him this week and he ran into a record. I am picking him again."),
        ("Colorado Narcoleptic Kestrels", "Trey McBride clears 12 for Eric Olson.",
         "15.70 this week, and Arizona is home to Philadelphia. Ashton Jeanty is on the bye and Antonio Williams is listed as doubtful, so Olson has two holes to fill before he gets to tight end. I am betting on the one spot he does not have to think about."),
        ("Dallas Dawgs", "Jahmyr Gibbs clears 20 for Matt Davis.",
         "49.70 this week, and Detroit is at Atlanta. Davis has set three straight perfect lineups. I am not betting against either one of them."),
        ("WPB Steel City", "Bob Dorsch beats Matt Davis.",
         "Davis leads the series 15 and 8, and Dorsch has won two of the last three. Bob is out of the playoffs and Davis is playing for first place. Zay Flowers is on the bye and Deshaun Watson is listed as out, but Jordan Love is on that bench. Bob scored 201 this week and it got him nothing. I am betting he takes it out on somebody."),
    ]))

    # ---- HARDWARE
    parts.append('<h2 id="hardware">The Hardware</h2>')
    parts.append(gil(
        "One piece of hardware per owner per week. Sit of the Week goes first to a benching that cost a game, then by size. When an owner already holds one, the next name in line takes it. Bye weeks never take a trophy."))
    parts.append(award(
        "good", "Owner of the Week", "Bob Dorsch · WPB Steel City",
        "201.30, the highest score in 2,728 team-weeks in this league since 2011 and the first to reach 200. He beat all nine other teams that played and won by 90.76. DeVonta Smith scored 45.50 on a projection of 12.06 and Rhamondre Stevenson 42.00 on a projection of 11.94. Matt Davis was second at 173.54 on a perfect lineup.",
        "First Owner of the Week of his season. He opened the year as Worst Owner in Week 1 and he closes out his playoff chances as Owner of the Week in Week 12 with the highest score on record. That is the full tour. He signed Jalen Coker, Deshaun Watson and the Commanders defense this week, those three scored 66.60 between them, and one of them never left the bench. Bob, it was magnificent, and it did not matter, and I would not change a thing."))
    parts.append(award(
        "bad", "Worst Owner of the Week", "Aaron Jezioro · | croup",
        "61.02, a loss by 92.94 and to eight of the nine other teams that played. He started Brock Bowers, who did not play, at tight end. Rome Odunze scored 24.70 on his bench behind Ja'Marr Chase's 2.00, and he left 23.50 behind in all. Michael Turner scored less, 59.20, but Turner's best lineup was 70.90 and Jezioro's was 84.52.",
        "Third Worst Owner of the year. Turner had the lower score and I am giving it to Jezioro anyway, because Turner had nothing to work with and Jezioro had 24.70 sitting behind a 2.00 and a tight end in the lineup who was not at the game. Two weeks ago this man scored 129. He has lost three straight, he is out, and he has left 175.78 on his bench this season. Jezioro, the season is over. You can stop saving them."))
    parts.append(award(
        "good", "Start of the Week", "Spencer Lentz · Chuba Hubbard, 44.00",
        "Projected for 16.58, so 27.42 over. Bob Dorsch's DeVonta Smith, 33.44 over, and Rhamondre Stevenson, 30.06 over, were first and second, and Dorsch holds Owner of the Week. Jahmyr Gibbs's 49.70 for Matt Davis was 24.66 over and the 17th-best start in this league since 2018, out of 11,306.",
        "He gets this one on a technicality, because Bob is already holding a trophy. Second Start of the Week this year. Chuba Hubbard scored 44 and Javonte Williams 33.80, and the quarterback, the tight end and a receiver combined for 7.36. Spencer Lentz is in first place with two running backs and a prayer, and Davis just passed him in points. Enjoy the hardware. Look behind you."))
    parts.append(award(
        "bad", "Sit of the Week", "Eric Olson · Emeka Egbuka, 16.90 on the bench",
        "Antonio Williams, signed this week, started in his place for 5.20, an 11.70 swing. No benching cost a game this week. Bob Dorsch's Jalen Coker, 27.20 on the bench with Saquon Barkley starting for 0.70, was 26.50 and first, and Dorsch holds Owner of the Week. Aaron Jezioro's Rome Odunze behind Ja'Marr Chase was 22.70, and Jezioro holds Worst Owner. Ryan Kelly's Blake Corum behind Cam Skattebo was 22.70 on the bye.",
        "Second Sit of the Week for Olson. He signed Antonio Williams, started him over Egbuka, lost 11.70 doing it, got 3.54 from Josh Allen, and won by 14.40. Eric Olson has an eight-win team that survives one bad idea a week. This week it survived two."))
    parts.append(award(
        "bad", "Waste of the Week", "Aron Rogers · 5.50 left behind, and he won",
        "The most left on a bench by a winner who does not already hold hardware. Jacory Croskey-Merritt scored 14.70 behind George Pickens's 9.20. Bob Dorsch left 36.00 and holds Owner of the Week, and Eric Olson left 11.70 and holds Sit of the Week. Spencer Lentz and Matt Davis left 0.00.",
        "Five and a half points. That is the award. Rogers left 5.50 on his bench, won by 74.72, and I have to hand him a trophy for waste because every other winner is either holding something or left nothing. Second Waste of the Week this year, for the cleanest bench in the league. It is a trophy for waste handed to the man who wastes the least."))

    # ---- LEDGER
    parts.append('<h2 id="ledger">The Bench Ledger</h2>')
    parts.append(boomer(
        "Eleven benches, twelve weeks. Spencer Lentz leads at 227.06 and added nothing. Aaron Jezioro added 23.50 and is back in second at 175.78. Bob Dorsch added 36.00 and jumped to third at 172.90, past Michael Turner at 169.32. Aron Rogers is still the cleanest at 73.48, and I just gave him a trophy for it by mistake."))
    parts.append(ledger(ledger_rows(FACTS, SEASON), 12, season_note=(
        "Season totals come from the season ledger through Week 12 and include bye weeks. Spencer Lentz leads at 227.06, Aaron Jezioro is second at 175.78, Bob Dorsch third at 172.90. Aron Rogers has left the fewest, 73.48.")))
    parts.append(gil(
        "No bench cost a game this week. Bob Dorsch left 36.00 and won by 90.76. Aaron Jezioro left 23.50 and lost by 92.94. Spencer Lentz and Matt Davis left 0.00, and Davis has left 0.00 three weeks in a row. Ryan Kelly left 30.00 on the bye."))
    parts.append(boomer(
        "Matt Davis has not left a point on his bench since Week 9. Bob Dorsch left 36 in one afternoon. They play each other on Sunday. One of them has not wasted a point in three weeks and the other wasted 36 while setting the highest score on record."))

    # ---- WIRE
    parts.append('<h2 id="wire">The Waiver Wire</h2>')
    parts.append(gil(
        "<strong>Best move that made a lineup:</strong> Eric Olson signing Chris Rodriguez Jr., who started and scored 21.80, for Caleb Douglas. Bob Dorsch's Commanders defense started for 20.00, and Deshaun Watson, whom he claimed this week, started for 19.40. Matt Davis signed T.J. Hockenson, who started for 15.80, after Dorsch released him."))
    parts.append(gil(
        "<strong>Worst move that made a lineup:</strong> Bob Dorsch releasing T.J. Hockenson, who scored 15.80 for Matt Davis, to claim Harold Fannin Jr., who started for 7.90. Spencer Lentz signed and released J.J. McCarthy, who scored 14.62, signed and released Brenton Strange, who scored 8.30, and ended the week with Brian Thomas Jr., who started for 1.20. Eric Olson's Antonio Williams started for 5.20."))
    parts.append(boomer(
        "Thirteen moves, and Bob Dorsch made four of them in the week he scored 201. Three of the four scored 19 or more. The fourth one handed a tight end to Matt Davis. And Spencer Lentz ran three players through one roster spot. McCarthy, 14.62, gone. Strange, 8.30, gone. Then Brian Thomas Jr., who he kept, and started, for 1.20. He had two better answers in his hand and put both of them back."))
    parts.append(gil(
        "Thirteen moves went through, two fewer than a week ago."))

    # ---- NEXT
    parts.append('<h2 id="next">Next Sunday</h2>')
    parts.append(gil(
        "Michael Smith at Spencer Lentz, Rahul Pahuja at Eric Olson, Bob Dorsch at Matt Davis, Billy Norton at Aron Rogers, and Aaron Jezioro at Ryan Kelly. Michael Turner has the bye. The Colts, Raiders, Jets and Ravens are off, the Chiefs and Rams play Thursday night, and two weeks remain in the regular season."))
    parts.append(boomer(
        "Pahuja at Olson is the game. Rahul has to win it, and Olson can just about lock up a spot with it. Smith gets the first-place team with a share of the league's winning-streak record to protect and Jonathan Taylor on the bye. Davis gets Bob Dorsch one week after Bob scored 201, and I picked Bob, which given my record means he scores 68. And Michael Turner has the week off."))
    return "".join(parts)


if __name__ == "__main__":
    doc = booth.page(
        "foh", 12, HEADLINE, DEK, build(), META, "foh-week-12.png", nav=NAV,
        published="2026-12-01T09:30:00-05:00",
    )
    booth.sweep(doc)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs", "foh", "week-12.html")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(doc)
    print("wrote", out, len(doc), "bytes")
