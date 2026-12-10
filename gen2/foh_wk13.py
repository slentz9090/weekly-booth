"""Friends of Herb, Week 13. Editorial.

Boomer runs FLAMING HOT this week (asked for 2026-12-09), on top of the standing SCORCHING. Gil is the
straight man. Nobody is safe, Spencer gets no alibis and never gloats, clean language on the page, roast
cap and Gil defenses apply. No new segment: THE RACE (through the playoff cut) after the Scoreboard. No
series line on the cards, no Owner Spotlight. Nothing on this page refers to any other league, and the
copy never says or implies who writes the Booth.

Outlier engine, Week 13, pools recomputed with every same-week game included (bye lineups excluded):
1,369 games since 2011; 5,465 bench player-weeks since 2018. HEADLINE: Aaron Jezioro lost by 10.10 with
Brock Purdy's 38.32 on his bench (29th-most by a benched player of 5,465) and Rome Odunze's 31.40 beside
it; either one in the lineup wins the game. PROMOTE: Michael Smith ended Spencer Lentz's eight-game
winning streak one short of the record Smith shares; Matt Davis left 24.40 and lost by 23.02 after three
straight perfect lineups; Billy Norton started a defense on its bye and lost by less than his bench held.

Verified against foh_wk13_facts.json, foh_season.json, foh_race_wk13.json and gen2/data/foh_games.json
and foh_playerweeks.json with Week 13 appended.
"""
import json
import os

import booth
import race
from booth import award, boomer, byecard, calls_list, gil, graded_list, jump, ledger, mcard
from compute import DATA, by_owner, ledger_rows, load

FACTS = load("foh_wk13_facts.json")
SEASON = load("foh_season.json")
T = by_owner(FACTS)
SCALE = max(t["score"] + t["left"] for t in FACTS["perTeam"])

OWNER_OF_WEEK = "Owner of the Week · Ryan Kelly, 136.96"
WORST_OWNER = "Worst Owner · Billy Norton, 74.38"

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

HEADLINE = "Aaron Jezioro Benched Brock Purdy, Who Scored 38.32, And Lost By 10.10."
DEK = (
    "Jezioro also benched Rome Odunze, who scored 31.40. Either one in the lineup wins the game. Ryan Kelly had the high score of the week at 3 and 8. Michael Smith ended Spencer Lentz's winning streak at eight, one short of the record Smith shares. Matt Davis followed three straight perfect lineups by leaving 24.40 on his bench and losing by 23.02. Billy Norton started a defense that was on its bye. Two playoff spots are left for four teams with one week to go. Boomer went 6 and 5."
)
META = (
    "Gil and Boomer call Week 13 of Friends of Herb: Aaron Jezioro benches Brock Purdy's 38.32 and loses by 10.10, Michael Smith ends Spencer Lentz's winning streak at eight, Matt Davis leaves the win on his bench, and four teams chase two playoff spots with one week left."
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
    p = os.path.join(DATA, "foh_race_wk13.json")
    if not os.path.exists(p):
        return ""
    import race_wk13_copy
    return race.render(json.load(open(p)), race_wk13_copy.FOH_COPY)


def build():
    parts = []
    teams = [(t["name"], SEASON["owners"][t["owner"]]["display"]) for t in FACTS["perTeam"]]
    parts.append(jump(teams))

    parts.append('<h2 id="board">The Scoreboard</h2>')

    # ---- 1. thirty-eight on the bench
    w, l = card_rows("Ryan Kelly", "Aaron Jezioro")
    parts.append(mcard(
        "m-kelly", "Kelly by 10.10, over a Jezioro bench that held Brock Purdy's 38.32 and Rome Odunze's 31.40", w, l,
        "Justin Jefferson 41.40 on a projection of 15.62, Caleb Williams 27.16 and Tyler Allgeier 23.30 for Ryan Kelly. Carnell Tate 32.70 and Ja'Marr Chase 25.20 for Aaron Jezioro, with Trevor Lawrence at 10.56, Konata Mumpfield at 4.80, and Brock Purdy's 38.32 and Rome Odunze's 31.40 on his bench.",
        SCALE, key=True))
    parts.append(gil(
        "Ryan Kelly wins 136.96 to 126.86, ends a three-game losing streak and is 3 and 8. It is the high score of the week. Aaron Jezioro is 4 and 8 and has lost four straight. He scored 126.86, the second-highest score of the week, and lost to the only team that beat it. Brock Purdy scored 38.32 on his bench behind Trevor Lawrence's 10.56, the 29th-most by a benched player in this league since 2018, out of 5,465. Rome Odunze scored 31.40 on his bench behind Konata Mumpfield's 4.80. Purdy alone wins the game by 17.66. Odunze alone wins it by 16.50. His best lineup was 181.22. Kelly leads the series 11 and 7 since 2011."))
    parts.append(boomer(
        "Aaron Jezioro had two different ways to win this game and they were sitting next to each other. Purdy, 38.32. Odunze, 31.40. That is 69.72 points of football on a five-man bench, Gil, and both of them watched a team that lost by ten. Last week I made a call. One call. Rome Odunze starts for Aaron Jezioro. I did not ask for a score. I asked the man to put him in the lineup. He scored 24.70 on that bench the week before, and Jezioro looked at that, and looked at my call, and sat him again, and he scored 31.40. I have had dogs that took direction better, and one of them was deaf."))
    parts.append(gil(
        "In fairness to Aaron Jezioro, Trevor Lawrence was projected for 20.60, and Jezioro had started a tight end who did not play in each of the last two weeks, so this week he signed Dalton Kincaid, started him, and got 12.10. Carnell Tate, in his flex, scored 32.70. He outscored eight of the nine other teams that played. In fairness to Ryan Kelly, he beat all nine."))
    parts.append(boomer(
        "So he fixed the tight end. I will give him that. He spent two weeks starting men who were not at the stadium, and this week everybody he started was at least in uniform. And the reward for finally fixing the tight end was losing at quarterback by 27.76. Jezioro plugs one hole in the boat and uses the plug from the other hole. Best lineup, 181.22. That would have been the top score in the league by 44. He has the bye next week, and after this one I think the bye should get a week off from him."))

    # ---- 2. the streak
    w, l = card_rows("Michael Smith", "Spencer Lentz")
    parts.append(mcard(
        "m-smith", "Smith by 11.42, ending an eight-game winning streak one short of the record he shares", w, l,
        "Khalil Shakir 20.50 and Aaron Jones Sr. 15.80 for Michael Smith, with Dak Prescott at 9.82, Travis Kelce at 4.90 and Keenan Allen's 19.40 on his bench. Kenneth Walker III 17.50 and Patrick Mahomes 14.20 for Spencer Lentz, with Nico Collins at 3.00 and Javonte Williams at 6.10.",
        SCALE))
    parts.append(gil(
        "Michael Smith wins 89.02 to 77.60 and is 8 and 4. Spencer Lentz is 9 and 3 and has clinched a playoff spot. His winning streak ends at eight. The record for consecutive wins in one season in this league is nine, and Smith is one of the two owners who hold it, from 2014. Smith's 89.02 beat two of the nine other teams that played. Lentz's 77.60 beat one. The series is 12 and 12 since 2011."))
    parts.append(boomer(
        "Michael Smith has held a share of that record for twelve years, and the first-place team showed up one win away from joining him, and Smith defended it with 89 points. Eighty-nine! Dak Prescott gave him 9.82. Travis Kelce gave him 4.90. He left Keenan Allen's 19.40 on the bench. That is not a title defense, that is a man holding a door shut with his foot. And 89 was plenty. Ask the 77.60. Nico Collins, three. Javonte Williams, six. Kicker, four. Defense, four. Spencer Lentz averaged 135 during that streak and brought 77 to the one game that had history on it."))
    parts.append(gil(
        "In fairness to Michael Smith, Jonathan Taylor did not play, and Khalil Shakir's 20.50 was 11.60 over his projection. He left 13.20 behind and won. Spencer Lentz left 1.00 behind, so his best lineup loses too. He is still level for first at 9 and 3 and leads Aron Rogers by 81.90 in season points."))
    parts.append(boomer(
        "I called this one. Smith beats Lentz, in ink, and it came in. I also called 15 for Patrick Mahomes and he gave me 14.20. Missed by eight tenths. The upset came in and the quarterback call missed by less than a point, and the quarterback is the reason the upset came in. Spencer's whole lineup had the same idea on the same day: do a little less than expected. Nine starters, and six of them finished under their projection. Six of nine. A lineup has to hold a meeting to do that."))

    # ---- 3. after the perfect lineups
    w, l = card_rows("Bob Dorsch", "Matt Davis")
    parts.append(mcard(
        "m-dorsch", "Dorsch by 23.02, over a Davis bench that held 24.40", w, l,
        "Jordan Love 30.76 and Saquon Barkley 25.30 for Bob Dorsch, who left 1.00 behind. Jahmyr Gibbs 21.00, Tetairoa McMillan 19.90 and Bucky Irving 19.30 for Matt Davis, with Joe Burrow at 11.24 on a projection of 23.29, Jameson Williams at 2.90, Kyren Williams at 2.00, and KC Concepcion's 18.90 on his bench.",
        SCALE))
    parts.append(gil(
        "Bob Dorsch wins 117.16 to 94.14 and is 6 and 6. He is eliminated. Matt Davis is 8 and 4 and still has the most points in the league, 1,585.50. Davis had set a perfect lineup three weeks in a row. This week he left 24.40 behind and lost by 23.02: KC Concepcion's 18.90 sat behind Jameson Williams's 2.90, Quinshon Judkins's 9.40 behind Kyren Williams's 2.00, and Matthew Stafford's 12.24 behind Joe Burrow's 11.24. His best lineup was 118.54, which wins by 1.38. Davis leads the series 15 and 9 since 2011."))
    parts.append(boomer(
        "Three straight weeks Matt Davis did not leave a single point on his bench. Not one. I was starting to think he had a guy. Then he walks into the second-to-last week of the season, needing a win to lock up a playoff spot, and leaves 24.40 behind in a game he lost by 23.02. He needed every swap. All three. The receiver, the running back and the quarterback, and the quarterback one was exactly one point, and he needed that too. Davis did not miss the win by a lot. He missed it by a little, three separate times."))
    parts.append(gil(
        "In fairness to Matt Davis, Joe Burrow was projected for 23.29 and scored 11.24, Kyren Williams was projected for 14.52, and no single change on his bench wins the game by itself. In fairness to Bob Dorsch, he left 1.00 behind, Saquon Barkley's 25.30 in the flex was 12.57 over his projection, and he has scored 318.46 over the last two weeks."))
    parts.append(boomer(
        "Bob Dorsch is the most dangerous man in this league and he has nothing to play for. 201.30 and then 117.16. He got eliminated and started playing like a man who read the manual. I picked him this week and he came in, so thank you, Bob, and where was this in Week 11, when you scored 69? Now you are out here ruining everybody else's December like it is a hobby."))

    # ---- 4. alive
    w, l = card_rows("Rahul Pahuja", "Eric Olson")
    parts.append(mcard(
        "m-pahuja", "Pahuja by 18.64 to stay alive, with Bryce Young's 24.20 on his bench", w, l,
        "Matthew Golden 24.60 and Christian McCaffrey 22.30 for Rahul Pahuja, with Jaxon Smith-Njigba at 4.20 on a projection of 21.99 and Bryce Young's 24.20 on his bench. Josh Allen 25.68 and Christian Watson 23.30 for Eric Olson, with Chris Rodriguez Jr. at 2.70 and Cam Little at 2.00.",
        SCALE))
    parts.append(gil(
        "Rahul Pahuja wins 115.92 to 97.28 and is 7 and 5, one game behind the three teams at 8 and 4. Eric Olson is one of them. Pahuja left 20.48 behind: Bryce Young scored 24.20 on his bench behind C.J. Stroud's 13.82, and the Bears defense 13.00 behind the Bills defense's 6.00. Jaxon Smith-Njigba scored 4.20 on a projection of 21.99. Olson leads the series 5 and 4."))
    parts.append(boomer(
        "Rahul had to win and Rahul won, and he did it the way Rahul does everything, which is with the correct answer on the bench. Bryce Young, 24.20, sitting. Bears defense, 13, sitting. His best receiver gave him 4.20. And he still won by 18.64, because he has more points than three of the five teams ahead of him and has spent three months proving that points are not the same thing as wins. Olson got 49 from two players and 48 from the other seven. His kicker scored two. His running back scored 2.70. I called 12 for Trey McBride and he gave me 11.90. One tenth, Gil. I lost a call by the width of a shoelace."))
    parts.append(gil(
        "In fairness to Eric Olson, Ashton Jeanty and Bhayshul Tuten did not play, he left only 5.40 behind, and he is 8 and 4 with the Davis game still to come. In fairness to Rahul Pahuja, C.J. Stroud was projected for 18.15 to Bryce Young's 17.48, and he has the third-most points in the league, 1,485.66."))

    # ---- 5. the defense on its bye
    w, l = card_rows("Aron Rogers", "Billy Norton")
    parts.append(mcard(
        "m-rogers", "Rogers by 24.24, over a Norton bench that held 28.30 and a defense on its bye", w, l,
        "CeeDee Lamb 21.40 and Jared Goff 17.32 for Aron Rogers, with George Pickens at 3.80 and D'Andre Swift at 3.50. Kirk Cousins 26.68 and Cameron Dicker 15.00 for Billy Norton, with the Jets defense at zero, Juwan Johnson at 0.80, and Ladd McConkey's 16.20 and RJ Harvey's 15.10 on his bench.",
        SCALE))
    parts.append(gil(
        "Aron Rogers wins 98.62 to 74.38, is 9 and 3 and has clinched a playoff spot. He has won his last three games. Billy Norton is 2 and 10. His 74.38 was the low score of the week and lost to all nine other teams that played. He left 28.30 behind and lost by 24.24: Ladd McConkey's 16.20 sat behind Malik Nabers's 3.70, RJ Harvey's 15.10 behind Omarion Hampton's 4.90, and DeMario Douglas's 10.10 behind Stefon Diggs's 4.50. His best lineup was 102.68, which wins by 4.06. The Jets were on their bye, and their defense was in his lineup. Rogers leads the series 10 and 8 since 2011."))
    parts.append(boomer(
        "Billy Norton started the New York Jets defense in a week the New York Jets did not play football. They were off. The whole team. It is printed on the schedule. He got zero from them, and I do not know what else he expected. And then, with a defense that was at home on the couch, he benched Ladd McConkey for the third straight week. Sixteen twenty. Last week I called for McConkey to start and Billy sat him. I am starting to think Billy reads this page just to find out who not to play. He had the win on his bench, Gil. 102.68. Against a 9 and 3 team that only scored 98."))
    parts.append(gil(
        "In fairness to Billy Norton, Kirk Cousins scored 26.68, and Cameron Dicker's 15.00 was the best game by a kicker in the league this week. In fairness to Aron Rogers, he won with George Pickens and D'Andre Swift at 7.30 between them on projections of 25.56, and he has left 90.18 on his bench all season, four hundredths of a point off the cleanest in the league."))
    parts.append(boomer(
        "Aron Rogers is 9 and 3 and just clinched with 98.62. Amon-Ra St. Brown, 9.10. Pickens, 3.80. Swift, 3.50. That lineup had three flat tires and still made it to the playoffs, because the other car did not have a defense. I called 15 for James Cook and he gave Billy 13.30. I missed by 1.70. Billy missed by a whole defense."))

    # ---- the bye
    o = T["Michael Turner"]
    parts.append(byecard(
        "m-bye", "Michael Turner on the bye: 74.30, with Jayden Daniels at 0.40",
        {"team": o["name"], "owner": "Michael Turner", "score": o["score"], "left": o["left"]},
        "Zach Charbonnet 27.50 and Drake London 18.80 for Michael Turner, with Jayden Daniels at 0.40 on a projection of 25.73, and Dallas Goedert and J.K. Dobbins in the lineup at zero. Bye-week scores never take a trophy and do not count in the standings.",
        SCALE))
    parts.append(gil(
        "Michael Turner had the bye and is 1 and 10. His lineup scored 74.30 and left nothing behind, because nobody on his bench played: Lamar Jackson, Garrett Wilson, Breece Hall, Aaron Rodgers and Tre Tucker all scored zero. Jayden Daniels scored 0.40 on a projection of 25.73."))
    parts.append(boomer(
        "Last week I told Michael Turner the bye was the best matchup he had seen since September. He scored 74.30 against nobody and I am not sure he won. I called 20 for Jayden Daniels on the week off. Daniels gave me 0.40. I missed by 19.60, on a bye, in a game that did not exist. Turner's bench had five players on it and zero points. That is technically a perfect lineup, Gil. There was nobody left to bench."))

    # ---- THE RACE
    parts.append(race_section())

    # ---- FREIERMUTH RULE
    parts.append('<h2 id="freiermuth">The Freiermuth Rule</h2>')
    parts.append(gil(
        "The rule: do not leave the answer on your own bench. Three of the five losers broke it this week. Aaron Jezioro left 54.36 and lost by 10.10. Billy Norton left 28.30 and lost by 24.24. Matt Davis left 24.40 and lost by 23.02. Spencer Lentz left 1.00 and lost by 11.42, and Eric Olson left 5.40 and lost by 18.64."))
    parts.append(boomer(
        "Three in one week. A man who is eliminated, a man who is 2 and 10, and a man fighting for a playoff spot, all holding the winning lineup and all turning in a different one. Jezioro broke the rule twice in the same game. Davis broke it for the first time in a month at the worst possible moment. And Billy broke it at three positions. Three losers left 107.06 on three benches, and every one of them was holding the winning lineup."))

    # ---- ON THE RECORD
    parts.append('<h2 id="calls">On The Record</h2>')
    parts.append(boomer(
        "Eleven calls came due. Six right, five wrong. Season record 64 and 67. I picked five games and hit all five. Then I picked six players and one of them came through. I missed one by a tenth of a point and one by eight tenths. Every call is below, in ink."))
    parts.append(graded_list([
        ("Napoleon's Army", "Jayden Daniels clears 20 for Michael Turner on the bye.", "WRONG",
         "0.40 on a projection of 25.73. I do not want to talk about it."),
        ("Old Man Smashers", "Ryan Kelly beats Aaron Jezioro.", "RIGHT",
         "By 10.10 with the high score of the week. Jezioro helped, from the bench, twice."),
        ("| croup", "Rome Odunze starts for Aaron Jezioro in Week 13.", "WRONG",
         "On the bench again, 31.40 this time. All I asked was for him to be in the lineup."),
        ("Kim Jong Un Pleasure Squad", "Aron Rogers beats Billy Norton.", "RIGHT",
         "By 24.24. Norton's best lineup wins it. Norton's actual lineup had a defense on its bye."),
        ("I Loved You Tom Brady", "James Cook III clears 15 for Billy Norton.", "WRONG",
         "13.30 on a projection of 18.60. Short by 1.70."),
        ("Midget Grinders", "Michael Smith beats Spencer Lentz.", "RIGHT",
         "By 11.42. The record holder kept his record, with 89 points and a straight face."),
        ("Balls Deep", "Patrick Mahomes clears 15 for Spencer Lentz.", "WRONG",
         "14.20. Short by 0.80, and that was only my second-closest miss of the week."),
        ("Pack Up", "Rahul Pahuja beats Eric Olson.", "RIGHT",
         "By 18.64, with 24.20 on the bench at quarterback. He is still alive."),
        ("Colorado Narcoleptic Kestrels", "Trey McBride clears 12 for Eric Olson.", "WRONG",
         "11.90. Short by 0.10. I said tight end was the one spot Olson did not have to think about. I should have thought about it."),
        ("Dallas Dawgs", "Jahmyr Gibbs clears 20 for Matt Davis.", "RIGHT",
         "21.00. Gibbs cleared it. Three other starters gave it back."),
        ("WPB Steel City", "Bob Dorsch beats Matt Davis.", "RIGHT",
         "By 23.02. Eliminated, and playing the best football of his season."),
    ]))
    parts.append(gil(
        "Six right, five wrong. Eleven new ones for Week 14, one per team. Aaron Jezioro has the bye. The Cardinals and Cowboys are off. The Vikings and Patriots play Thursday night, the Bills and Packers Sunday night, and the Steelers and Jaguars Monday night."))
    parts.append(calls_list([
        ("| croup", "Brock Purdy starts for Aaron Jezioro on the bye.",
         "38.32 on the bench this week. San Francisco is home to the Rams. The game does not count and I do not care. I want to see it. I asked for Odunze in the lineup and did not get him, so I am asking for the quarterback, on a week with nothing at stake, where the only thing Jezioro can lose is my call."),
        ("Old Man Smashers", "Justin Jefferson clears 15 for Ryan Kelly.",
         "41.40 this week. Minnesota is at New England on Thursday night, so this one is settled before anybody else sits down. Kelly had the high score of the week at 3 and 8. Right team, wrong month."),
        ("Midget Grinders", "Michael Smith beats Ryan Kelly.",
         "Kelly leads the series 14 and 10. Smith is 8 and 4 and needs it. Dak Prescott is on the bye, so Smith needs a quarterback from somewhere, and he just won a game with 9.82 at the position, so I am not sure he will notice the difference."),
        ("Kim Jong Un Pleasure Squad", "Aron Rogers beats Rahul Pahuja.",
         "Rogers leads the series 11 and 5. Rogers is in. Rahul has to win and then needs help. FantasyPros gives Rogers the best chance in the league to win the title, 31%. I am betting the team with something to prove loses to the team with nothing to prove, because that is how Rahul's whole year has gone."),
        ("Pack Up", "Jaxon Smith-Njigba clears 15 for Rahul Pahuja.",
         "4.20 this week on a projection of 21.99. Seattle is home to the Giants. A receiver projected for 22 does not give you four twice. Rahul needs a win and then needs help, and he gets neither with 4.20 from his best player."),
        ("Balls Deep", "Patrick Mahomes clears 15 for Spencer Lentz.",
         "Same call as last week, when he missed by 0.80. Kansas City is at Cincinnati. His last two games are 7.16 and 14.20. I am giving the quarterback one more chance to clear a number that Bryce Young cleared from Rahul Pahuja's bench."),
        ("WPB Steel City", "Bob Dorsch beats Spencer Lentz.",
         "Dorsch leads the series 19 and 8 since 2011. He has scored 201.30 and 117.16 the last two weeks. Spencer just scored 77.60. Zay Flowers is back from the bye for Bob. I am betting on the man with nothing to lose against a team that just proved it can."),
        ("Colorado Narcoleptic Kestrels", "Eric Olson beats Matt Davis.",
         "Olson leads the series 8 and 1. Both are 8 and 4, and the loser is 8 and 5 and watching the Smith score. Davis has the points. Olson has Davis's number, and has had it for nine games. Trey McBride is on the bye for Olson, so he does have to think about tight end this time."),
        ("Dallas Dawgs", "Joe Burrow clears 18 for Matt Davis.",
         "11.24 this week on a projection of 23.29. Cincinnati is home to Kansas City. Davis has the most points in the league and they came from somewhere, and a lot of it was Burrow. I picked against the team and for the quarterback. Both can be true. Ask Davis about this week."),
        ("Napoleon's Army", "Michael Turner beats Billy Norton.",
         "Turner leads the series 9 and 8. One of them is 1 and 10 and the other is 2 and 10. Somebody has to win. Turner's last six scores before the bye were all under 93. Norton just scored 74.38. I am taking Turner, and I want it understood that I am not happy about it."),
        ("I Loved You Tom Brady", "Ladd McConkey starts for Billy Norton in Week 14.",
         "16.20 on the bench this week. The Chargers are at Las Vegas. This is the second time I have made this call. Billy has benched him three weeks running. It is the last week of the season, Billy. Put the man in the lineup one time, for me, as a going-away present."),
    ]))

    # ---- HARDWARE
    parts.append('<h2 id="hardware">The Hardware</h2>')
    parts.append(gil(
        "One piece of hardware per owner per week. Sit of the Week goes first to a benching that cost a game, then by size. When an owner already holds one, the next name in line takes it. A bye-week lineup never takes a trophy."))
    parts.append(award(
        "good", "Owner of the Week", "Ryan Kelly · Old Man Smashers",
        "136.96, the high score of the week by 10.10, and a win over all nine other teams that played. Justin Jefferson scored 41.40, the best start anyone in the league made this week, Caleb Williams 27.16 and Tyler Allgeier 23.30. It ended a three-game losing streak.",
        "First Owner of the Week of his season, to go with three Worst Owners, so the count is three to one against him. Ryan Kelly is 3 and 8 and had the best team in the league this week by ten points. He had the best team because the second-best team left 54 on the bench, and the trophy is his anyway."))
    parts.append(award(
        "bad", "Worst Owner of the Week", "Billy Norton · I Loved You Tom Brady",
        "74.38, the low score of the week, and a loss to all nine other teams that played. He started the Jets defense on its bye for zero, got 0.80 from Juwan Johnson, and left 28.30 behind in a game he lost by 24.24. His best lineup, 102.68, wins.",
        "Second Worst Owner of his season. A defense on its bye, Gil. In Week 13. He has had since August to look at the calendar. Billy has won this league four times and I have now watched him lose a game to a lineup page. The answer was on his bench in three different positions and the one position where he had no answer, he started a team that was not at work."))
    parts.append(award(
        "good", "Start of the Week", "Bob Dorsch · Saquon Barkley, 25.30 in the flex",
        "Projected for 12.73, so 12.57 over. Justin Jefferson's 41.40 for Ryan Kelly was 25.78 over and first, and Kelly holds Owner of the Week. Carnell Tate's 32.70 for Aaron Jezioro was 22.06 over and second, and Jezioro holds Sit of the Week. Barkley was next.",
        "Third Start of the Week for Bob this season, and he got it by being third in line, which is the most Bob Dorsch way to win anything. He left one point on his bench all week. One. In back-to-back weeks he has scored 318 and left 37. If the season were three weeks longer I would be scared of him. It is not, so I am just annoyed."))
    parts.append(award(
        "bad", "Sit of the Week", "Aaron Jezioro · Brock Purdy, 38.32 on the bench",
        "Trevor Lawrence started for 10.56, a 27.76 swing in a game Jezioro lost by 10.10. It is the 29th-most points by a benched player in this league since 2018, out of 5,465. Rome Odunze's 31.40 behind Konata Mumpfield's 4.80 was a 26.60 swing on the same bench and also wins the game by itself.",
        "Second Sit of the Week of his season, and he is the first man I have ever seen finish first and second in it. The top two benchings in the league this week were the same owner in the same game, and either one wins it. He had 181 points on that roster. One eighty-one. And he is 4 and 8 and went home with a loss and a lecture."))
    parts.append(award(
        "bad", "Waste of the Week", "Rahul Pahuja · 20.48 left behind, and he won",
        "Bryce Young scored 24.20 on his bench behind C.J. Stroud's 13.82, and the Bears defense 13.00 behind the Bills defense's 6.00. His best lineup was 136.40. Bob Dorsch left 1.00 in his win, Michael Smith 13.20 and Aron Rogers 16.70.",
        "Second Waste of the Week of his season. His best lineup was 136.40, which would have been half a point off the high score of the week. Rahul is 7 and 5 with the third-most points in the league and he is the one on the outside looking in. The points are there every single week. They are just never all in the lineup at the same time."))

    # ---- LEDGER
    parts.append('<h2 id="ledger">The Bench Ledger</h2>')
    parts.append(boomer(
        "All eleven of you, every week, all season. We have a new leader. Aaron Jezioro added 54.36 in one week and passed Spencer Lentz, 230.14 to 228.06. Spencer led this ledger a week ago and lost the lead on a day he left one point behind. Bob Dorsch is third at 173.90. And at the clean end it is a photo: Michael Smith 90.14, Aron Rogers 90.18. Four hundredths of a point apart over thirteen weeks."))
    parts.append(ledger(ledger_rows(FACTS, SEASON), 13, season_note=(
        "Season totals come from the season ledger through Week 13 and include bye weeks. Aaron Jezioro leads at 230.14, Spencer Lentz is second at 228.06, Bob Dorsch third at 173.90. Michael Smith has left the fewest, 90.14.")))
    parts.append(gil(
        "Three benches cost a game this week: Aaron Jezioro left 54.36 and lost by 10.10, Billy Norton left 28.30 and lost by 24.24, and Matt Davis left 24.40 and lost by 23.02. Rahul Pahuja left 20.48 and won by 18.64. Michael Turner left 0.00 on the bye."))
    parts.append(boomer(
        "Davis kept that bench spotless for three weeks and then left the win on it like a coat."))

    # ---- WIRE
    parts.append('<h2 id="wire">The Waiver Wire</h2>')
    parts.append(gil(
        "<strong>Best move that made a lineup:</strong> Aron Rogers signing the Eagles defense, which started and scored 13.00, for Mike Washington Jr. Aaron Jezioro's Dalton Kincaid started for 12.10 and was next. Michael Smith's Packers defense and Bob Dorsch's Drew Stevens each started for 10.00, and Spencer Lentz's Caleb Douglas started for 9.00."))
    parts.append(gil(
        "<strong>Least from a move that made a lineup:</strong> Eric Olson's Bengals defense, signed this week, started for 4.00. Ryan Kelly's Ameer Abdullah started for 7.90 with Blake Corum's 14.00 on the bench."))
    parts.append(boomer(
        "I want to talk about a move that did not make a lineup. Spencer Lentz used a waiver claim on Tucker Kraft. A claim. He went to the back of the line for him. Then he released Tucker Kraft the same week and signed a receiver. Kraft scored 2.70 for nobody. First place used its turn on a tight end and let him go the same week. I have changed my mind that fast, but never from the back of the line."))
    parts.append(gil(
        "Thirteen moves went through."))

    # ---- NEXT
    parts.append('<h2 id="next">Next Sunday</h2>')
    parts.append(gil(
        "Eric Olson at Matt Davis, Ryan Kelly at Michael Smith, Aron Rogers at Rahul Pahuja, Spencer Lentz at Bob Dorsch, and Michael Turner at Billy Norton. Aaron Jezioro has the bye. It is the last week of the regular season. Spencer Lentz and Aron Rogers are in. Level at 10 and 3, the first seed goes to Lentz unless Rogers outscores him by more than 81.90. Davis, Olson and Smith are 8 and 4, Pahuja is 7 and 5, and two spots are left. The Cardinals and Cowboys are off, and the Vikings and Patriots play Thursday night."))
    parts.append(boomer(
        "Olson at Davis decides a playoff spot and one of them has won that matchup eight times out of nine. Smith gets a 3 and 8 team that just hung 136.96. Rahul has to beat a team that clinched and then go find a television. And the first-place team goes to Bob Dorsch's house, the one address in this league where nobody wants to be right now. Bob cannot make the playoffs. Bob can absolutely decide who gets the first seed, and he looks like a man who would enjoy that."))
    return "".join(parts)


if __name__ == "__main__":
    body = build()
    nav = NAV if 'id="race"' in body else NAV.replace('<li><a href="#race">The Race</a></li>', "")
    doc = booth.page(
        "foh", 13, HEADLINE, DEK, body, META, "foh-week-13.png", nav=nav,
        published="2026-12-10T01:00:00-05:00",
    )
    booth.sweep(doc)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs", "foh", "week-13.html")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(doc)
    print("wrote", out, len(doc), "bytes")
