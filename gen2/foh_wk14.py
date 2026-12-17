"""Friends of Herb, Week 14, the last week of the regular season. Editorial.

Boomer runs SCORCHING (standing). Gil is the straight man. Nobody is safe, Spencer gets no alibis and
never gloats, clean language on the page, roast cap and Gil defenses apply. No new segment: THE RACE
(final edition, the playoff cut) after the Scoreboard. No series line on the cards, no Owner Spotlight.
The copy never says or implies who writes the Booth. Nothing here refers to any other league.

Outlier engine, Week 14. HEADLINE: Matt Davis led the league in points, 1,682.38, and missed the
playoffs after losing to Eric Olson, who now leads the series 9 and 1. PROMOTE: Rahul Pahuja left Bryce
Young's 37.18 on his bench, won with the high score, and is out. Verified against foh_wk14_facts.json,
foh_season.json, foh_race_wk14.json and gen2/data with Week 14 appended.
"""
import json
import os

import booth
import race
import custer_wk14
from booth import award, boomer, byecard, calls_list, gil, graded_list, jump, ledger, mcard
from compute import DATA, by_owner, ledger_rows, load

FACTS = load("foh_wk14_facts.json")
SEASON = load("foh_season.json")
T = by_owner(FACTS)
SCALE = max(t["score"] + t["left"] for t in FACTS["perTeam"])

OWNER_OF_WEEK = "Owner of the Week · Rahul Pahuja, 147.56"
WORST_OWNER = "Worst Owner · Matt Davis, 96.88"

NAV = (
    '<nav class="nav" aria-label="Sections"><ul>'
    '<li><a href="#custer" style="background:#d4a640;color:#1a1408;border-color:#d4a640;font-weight:600">The Custer Awards &#8595;</a></li>'
    '<li><a href="#board">The Scoreboard</a></li>'
    '<li><a href="#race">The Race</a></li>'
    '<li><a href="#freiermuth">The Freiermuth Rule</a></li>'
    '<li><a href="#calls">On The Record</a></li>'
    '<li><a href="#hardware">The Hardware</a></li>'
    '<li><a href="#ledger">The Bench Ledger</a></li>'
    '<li><a href="#wire">The Waiver Wire</a></li>'
    '<li><a href="#next">The Playoffs</a></li>'
    '</ul></nav>'
)

HEADLINE = "Matt Davis Scored More Points Than Anyone In The League This Season. He Missed The Playoffs."
DEK = (
    "Davis needed a win or a Michael Smith loss. He lost to Eric Olson for the ninth time in ten meetings, with two players in his lineup who did not play, and Smith won with 96.24. Rahul Pahuja had the high score of the week with 37.18 on his bench at quarterback, and is out too. Michael Smith is the fourth seed with the seventh-most points in the league. The semifinals are Spencer Lentz against Smith and Aron Rogers against Olson. Boomer went 6 and 5."
)
META = (
    "Gil and Boomer call Week 14 of Friends of Herb: Matt Davis leads the league in points and misses the playoffs, Eric Olson beats him for the ninth time in ten, Rahul Pahuja wins with the high score and is out, and the four-team bracket is set."
)


def card_rows(win_owner, lose_owner):
    w, l = T[win_owner], T[lose_owner]
    return (
        {"team": w["name"], "owner": SEASON["owners"][win_owner]["display"], "score": w["score"], "left": w["left"]},
        {"team": l["name"], "owner": SEASON["owners"][lose_owner]["display"], "score": l["score"], "left": l["left"]},
    )


def race_section():
    p = os.path.join(DATA, "foh_race_wk14.json")
    if not os.path.exists(p):
        return ""
    import race_wk14_copy
    return race.render(json.load(open(p)), race_wk14_copy.FOH_COPY)


def build():
    parts = []
    teams = [(t["name"], SEASON["owners"][t["owner"]]["display"]) for t in FACTS["perTeam"]]
    parts.append(jump(teams))

    parts.append('<h2 id="board">The Scoreboard</h2>')

    # ---- 1. nine and one
    w, l = card_rows("Eric Olson", "Matt Davis")
    parts.append(mcard(
        "m-olson", "Olson by 16.56, his ninth win in ten meetings with Davis, and it ends Davis's season", w, l,
        "Josh Allen 43.14 on a projection of 22.09 for Eric Olson, with Christian Watson at 13.80 and AJ Barner at 1.50. Jameson Williams 30.50 and Jason Sanders 19.00 for Matt Davis, with Joe Burrow at 14.68 on a projection of 22.55, Jahmyr Gibbs and Quinshon Judkins in the lineup at zero, and KC Concepcion's 12.40 on his bench.",
        SCALE, key=True))
    parts.append(gil(
        "Eric Olson wins 113.44 to 96.88, finishes 9 and 4 and is the third seed. He leads the series 9 and 1 since 2011 and has won the last four. Matt Davis finishes 8 and 5 and misses the playoffs. A win would have made him the second seed, and a Michael Smith loss would also have put him in. He led the league in points this season with 1,682.38, which is 1.10 more than the first seed. No team in this league has led the regular season in points and missed the playoffs in any season on record since 2011. Jahmyr Gibbs and Quinshon Judkins were both in his lineup and did not play."))
    parts.append(boomer(
        "First in points. Fifth in the standings. Home. Matt Davis scored 173.54 two weeks ago. He was the best team in this league for three months and all he had to do in the last week was beat one man, or have a 3 and 8 team beat Michael Smith. The 3 and 8 team lost, and the one man was Eric Olson, who has now beaten him nine times out of ten. Nine and one, Gil. Davis has a better record against the flu. And he showed up to the game he had to win with two players in his lineup that ESPN projected for zero. Not a low number. Zero. Gibbs was out. Judkins was out. They were listed, they were projected, it was right there on the screen, and he sent them out anyway. He played a win-and-in game seven on nine."))
    parts.append(gil(
        "In fairness to Matt Davis, his bench could not have saved him. With KC Concepcion and Kyren Williams in for the two zeros, his best lineup scores 112.78 and still loses by 0.66. Joe Burrow came in 7.87 under his projection. In fairness to Eric Olson, Josh Allen's 43.14 was 21.05 over his projection, and Trey McBride was on the bye."))
    parts.append(boomer(
        "Sixty-six hundredths, and that is the generous version, where he remembers he has a bench. Here is the season, Matt. You lost five games. Two of them were to Olson, by 0.76 in September and by 16.56 now. One was to Billy Norton, who won two games all year and one of them was you. That is three losses a team with the most points in the league does not get to have. Olson's tight end scored 1.50 and it did not matter. Olson could have started me at tight end. It is Davis. He was always going to win."))

    # ---- 2. high score, wrong week
    w, l = card_rows("Rahul Pahuja", "Aron Rogers")
    parts.append(mcard(
        "m-pahuja", "Pahuja by 24.32 with the high score of the week, 37.18 on his bench, and no playoff spot", w, l,
        "Jaxon Smith-Njigba 43.60, Matthew Golden 23.40 and Isaiah Likely 16.10 for Rahul Pahuja, with C.J. Stroud at 15.26 and Bryce Young's 37.18 and Luther Burden III's 16.10 on his bench. Jared Goff 29.84, Tony Pollard 22.30 and Amon-Ra St. Brown 20.20 for Aron Rogers, with Josh Downs at 2.70, Audric Estime at 0.80 and Pat Bryant's 15.90 on his bench.",
        SCALE))
    parts.append(gil(
        "Rahul Pahuja wins 147.56 to 123.24 and finishes 8 and 5. It was the high score of the week and beat all nine other teams that played. He needed a win, a Michael Smith loss and a Matt Davis win, and got only the first. Pahuja finishes with 1,633.22 points, the third-most in the league. Bryce Young scored 37.18 on his bench behind C.J. Stroud's 15.26, one of the 40 biggest games left on a bench in this league since 2018. His best lineup was 175.18. Aron Rogers finishes 9 and 4 and is the second seed. His 123.24 was the third-best score of the week. Rogers leads the series 11 and 6."))
    parts.append(boomer(
        "Rahul did his part. High score in the league. Beat a playoff team by 24. And he did it with a quarterback on his bench who outscored the one he started by 21.92, because apparently 147 was plenty and he did not want to show off. Then he needed two other games to break his way and neither one did. Michael Smith scored 96.24 and beat the worst score of the week. Rahul scored 51 more points than Smith in the same week and Smith is in and Rahul is out. I called this one wrong. I had Rogers. Rahul, I apologize, and it does you no good at all."))
    parts.append(gil(
        "In fairness to Aron Rogers, CeeDee Lamb, George Pickens and D'Andre Swift did not play, and he still scored 123.24. Evan McPherson kicked 16.00 for him. In fairness to Rahul Pahuja, Stroud was projected for 23.28 and Young for 21.68."))
    parts.append(boomer(
        "Aron Rogers signed Pat Bryant this week and Audric Estime this week. He started the one who scored 0.80 and benched the one who scored 15.90. He is the second seed. He has a home semifinal, in a league with no home field, against a man coming off a 43-point game from his quarterback. Rogers, you have one week. Start the good ones."))

    # ---- 3. the four seed
    w, l = card_rows("Michael Smith", "Ryan Kelly")
    parts.append(mcard(
        "m-smith", "Smith by 10.96 for the last playoff spot, on a score that beat two teams", w, l,
        "Jonathan Taylor 23.50, Travis Kelce 21.50 and Khalil Shakir 16.80 for Michael Smith, with Fernando Mendoza at 10.34 on a projection of 21.74, Mike Evans at 2.30 and Deebo Samuel Sr.'s 11.20 on his bench. Caleb Williams 20.88 and Jakobi Meyers 19.30 for Ryan Kelly, with Rashee Rice at 4.00 and Ameer Abdullah at zero.",
        SCALE))
    parts.append(gil(
        "Michael Smith wins 96.24 to 85.28, finishes 9 and 4 and is the fourth seed. Dak Prescott was on the bye, and Fernando Mendoza, signed this week, started at quarterback for 10.34. Smith's 96.24 beat two of the nine other teams that played. He finishes with 1,431.72 points, seventh in the league. Ryan Kelly finishes 3 and 9. His 85.28 was the low score of the week. Kelly leads the series 14 and 11."))
    parts.append(boomer(
        "Michael Smith has now won two straight games with scores that beat two teams. Last week, 89.02, beat two. This week, 96.24, beat two. Both times one of the two was standing directly across from him. That is not a hot streak, that is a man walking through a car wash and coming out dry. His quarterback scored 10.34. His flex scored 2.30. He left Deebo Samuel on the bench. And he is in the playoffs over the team with the most points in the league."))
    parts.append(gil(
        "In fairness to Michael Smith, he has left 99.04 on his bench all season, the fewest in the league, and he won nine games. In fairness to Ryan Kelly, Justin Jefferson was 5.37 under his projection, and Kelly had the high score of the week last week."))
    parts.append(boomer(
        "Ryan Kelly had the best score in the league last week and the worst one this week. He started Ameer Abdullah, who scored zero. He won this league in 2024. He finishes 3 and 9 and his last act of the season was to lose to 96.24, which put Michael Smith in the bracket and Matt Davis out of it. Kelly did more for Smith this week than Smith's own quarterback."))

    # ---- 4. first seed
    w, l = card_rows("Spencer Lentz", "Bob Dorsch")
    parts.append(mcard(
        "m-lentz", "Lentz by 29.84 for the first seed, with a quarterback on his bench at 25.54", w, l,
        "Chuba Hubbard 40.50, Patrick Mahomes 17.92 and Ka'imi Fairbairn 15.00 for Spencer Lentz, with Kenneth Walker III at 9.00, Tee Higgins at 6.10, Sione Vaki at 5.40 and Cam Ward's 25.54 on his bench. Jordan Love 35.28 and Zay Flowers 19.80 for Bob Dorsch, with DeVonta Smith at zero on a projection of 15.71 and the Seahawks defense's 15.00 on his bench.",
        SCALE))
    parts.append(gil(
        "Spencer Lentz wins 129.22 to 99.38, finishes 10 and 3 and is the first seed. It was the second-best score of the week. Chuba Hubbard scored 40.50. Bob Dorsch, the defending champion, finishes 6 and 7. He left 29.00 behind and lost by 29.84, so his best lineup, 128.38, loses by 0.84. Dorsch leads the series 19 and 9 since 2011."))
    parts.append(boomer(
        "The first seed signed Sione Vaki this week and put him straight in the flex. Vaki was projected for 15.91. He scored 5.40. To make room, Spencer released Caleb Douglas, who scored 10.90 for nobody. So that is a 5.50 downgrade he went out and got on purpose. Cam Ward scored 25.54 on his bench while Patrick Mahomes started for 17.92. He had the right quarterback and the right receiver. One was on his bench and the other was on waivers. The first seed won by 29.84 and still got two decisions wrong on a roster of fourteen."))
    parts.append(gil(
        "In fairness to Spencer Lentz, he left 8.62 behind and won by 29.84. In fairness to Bob Dorsch, DeVonta Smith's zero came on a projection of 15.71, and Jordan Love's 35.28 was the fourth-best score by a starter in the league this week."))
    parts.append(boomer(
        "Bob put in a waiver claim on the Seahawks defense. Went to the back of the line for it. It scored 15. On his bench. The Steelers defense started and scored four. And remember the trade. Bob got Derrick Henry from this very opponent before Week 13. Henry scored 8.60 in the flex. The tight end Spencer got back, Harold Fannin Jr., scored 13.50. Bob has beaten this man 19 times, and this week he lost the trade, the game and the defense in one week. I picked Bob. I get what I deserve."))

    # ---- 5. the bottom
    w, l = card_rows("Michael Turner", "Billy Norton")
    parts.append(mcard(
        "m-turner", "Turner by 18.02, his second win of the season and his second over Norton", w, l,
        "Chris Olave 26.10, Drake London 24.60 and Jayden Daniels 16.66 for Michael Turner, with Dallas Goedert in the lineup at zero. James Cook III 25.20 and DJ Moore 16.50 for Billy Norton, with Kirk Cousins at 4.54 on a projection of 19.48 and Ladd McConkey's 15.00 on his bench.",
        SCALE))
    parts.append(gil(
        "Michael Turner wins 113.56 to 95.54 and finishes 2 and 10. Both of his wins this season came against Billy Norton. Turner had lost nine straight. Norton finishes 2 and 11, in last place. Ladd McConkey scored 15.00 on his bench for the fourth week in a row behind a starter who scored less. Turner has won the last three meetings and leads the series 10 and 8."))
    parts.append(boomer(
        "Michael Turner went 2 and 0 against Billy Norton and 0 and 10 against the rest of the league. He should petition to play Billy every week. He started Dallas Goedert at tight end, who did not play, for the second week in a row, and he won by 18 anyway, because Billy started Kirk Cousins, who was projected for 19.48 and scored 4.54. Billy Norton has won this league four times. He finishes last. Ladd McConkey has now outscored the man starting ahead of him four weeks running and Billy has not looked at the bench once. I called for McConkey to start. I do not know why I thought this week was different."))
    parts.append(gil(
        "In fairness to Billy Norton, he left 9.70 behind in a game he lost by 18.02, so his best lineup loses too. In fairness to Michael Turner, his 113.56 beat six of the nine other teams that played, his best finish since Week 3."))

    # ---- the bye
    o = T["Aaron Jezioro"]
    parts.append(byecard(
        "m-bye", "Aaron Jezioro on the bye: 116.18, with Brock Purdy in the lineup this time",
        {"team": o["name"], "owner": "Aaron Jezioro", "score": o["score"], "left": o["left"]},
        "Brock Purdy 23.48, Carnell Tate 22.20 and Chase Brown 19.00 for Aaron Jezioro, with Brock Bowers's 7.00 on his bench. Bye-week scores never take a trophy and do not count in the standings.",
        SCALE))
    parts.append(gil(
        "Aaron Jezioro had the bye and finishes 4 and 8. His lineup scored 116.18 and left 1.20 behind, one week after leaving 54.36 behind with Brock Purdy on his bench. Purdy started this week and scored 23.48."))
    parts.append(boomer(
        "I called it. Purdy starts on the bye. He did. Aaron Jezioro set the cleanest lineup I have seen from him in a month, 116.18 with 1.20 left behind, in the one week it counted toward nothing. That score beats seven of the ten teams that played this week. He saved his best work for an empty building. Jezioro, that is the lineup. Write it down. Tape it to something."))

    # ---- THE RACE
    parts.append(race_section())

    # ---- FREIERMUTH RULE
    parts.append('<h2 id="freiermuth">The Freiermuth Rule</h2>')
    parts.append(gil(
        "The rule: do not leave the answer on your own bench. Nobody broke it this week. All five losers would have lost with their best lineups. Two came within a point: Matt Davis's best lineup loses by 0.66 and Bob Dorsch's by 0.84. Aron Rogers left 15.40 and lost by 24.32, Billy Norton left 9.70 and lost by 18.02, and Ryan Kelly left 8.40 and lost by 10.96."))
    parts.append(boomer(
        "A clean week. Nobody lost a game on the bench, and two men missed by less than a point of being able to blame themselves. That may be worse. Bob Dorsch can go through that lineup all winter and the best he can do is lose by 0.84. Matt Davis can fix both zeros and lose by 0.66. There was no right answer on either roster. Last week I had three men in this section. Now that the season is over, everybody has figured it out."))

    # ---- ON THE RECORD
    parts.append('<h2 id="calls">On The Record</h2>')
    parts.append(boomer(
        "Eleven calls came due. Six right, five wrong. Season record 70 and 72. Two games under with the playoffs left, and I got the bye-week call right, which I did not think was possible. Every call is below, in ink."))
    parts.append(graded_list([
        ("| croup", "Brock Purdy starts for Aaron Jezioro on the bye.", "RIGHT",
         "Started and scored 23.48. One week late, with nothing on the line, but he started."),
        ("Napoleon's Army", "Michael Turner beats Billy Norton.", "RIGHT",
         "By 18.02. I said I was not happy about taking him. I am a little happier."),
        ("I Loved You Tom Brady", "Ladd McConkey starts for Billy Norton in Week 14.", "WRONG",
         "Benched again, 15.00. Four weeks in a row. I do not know what McConkey did to Billy."),
        ("Old Man Smashers", "Justin Jefferson clears 15 for Ryan Kelly.", "WRONG",
         "11.80. He was 41.40 last week. I showed up one game late."),
        ("Midget Grinders", "Michael Smith beats Ryan Kelly.", "RIGHT",
         "By 10.96, with 10.34 at quarterback. I said he would not notice the difference. He did not."),
        ("Kim Jong Un Pleasure Squad", "Aron Rogers beats Rahul Pahuja.", "WRONG",
         "Lost by 24.32. Third-best score of the week and he drew the best one. Smith had the eighth-best and drew the worst."),
        ("Pack Up", "Jaxon Smith-Njigba clears 15 for Rahul Pahuja.", "RIGHT",
         "43.60. I asked for 15. He cleared it with 28.60 to spare."),
        ("Balls Deep", "Patrick Mahomes clears 15 for Spencer Lentz.", "RIGHT",
         "17.92. Right on the call. The man on the bench behind him scored 25.54, but nobody asked me about him."),
        ("WPB Steel City", "Bob Dorsch beats Spencer Lentz.", "WRONG",
         "Lost by 29.84. I bet on the man with nothing to lose, and he found something."),
        ("Colorado Narcoleptic Kestrels", "Eric Olson beats Matt Davis.", "RIGHT",
         "By 16.56. Nine and one. I will bet on that until one of them leaves the league."),
        ("Dallas Dawgs", "Joe Burrow clears 18 for Matt Davis.", "WRONG",
         "14.68, which is 7.87 under his projection, and still 14.68 more than Gibbs and Judkins gave him put together."),
    ]))
    parts.append(gil(
        "Six right, five wrong. Eleven new ones for Week 15, one per team. The semifinals are one week. Billy Norton has the bye. The 49ers and Chargers play Thursday night. The Seahawks and Eagles and the Bears and Bills play Saturday. The Lions and Vikings play Sunday night and the Patriots and Chiefs Monday night."))
    parts.append(calls_list([
        ("Midget Grinders", "Michael Smith beats Spencer Lentz.",
         "The series is 12 and 12, and Smith has won both meetings this season, 122.66 to 103.76 in Week 2 and 89.02 to 77.60 in Week 13. Dak Prescott is back from the bye. Smith keeps winning games he has no business winning, and the first seed has never won this league. I am taking the man the numbers hate."),
        ("Balls Deep", "Chuba Hubbard clears 18 for Spencer Lentz.",
         "44.00, 11.20 and 40.50 the last three weeks. Carolina is home to Cincinnati. I picked against the first seed in the game, so this is me being fair. If Hubbard does not show up, I have seen what the other eight look like."),
        ("Kim Jong Un Pleasure Squad", "Aron Rogers beats Eric Olson.",
         "They have met twice on record since 2011 and split them. Rogers won 163.62 to 102.14 in Week 10. He has 76.76 more points than Olson this season. With CeeDee Lamb and George Pickens back from the bye, this is the best lineup left in the bracket."),
        ("Colorado Narcoleptic Kestrels", "Josh Allen clears 22 for Eric Olson.",
         "43.14 this week. Buffalo is home to Chicago on Saturday night, and Trey McBride is back from the bye. I picked against Olson in the game. If he wins anyway it will be because of this man."),
        ("Dallas Dawgs", "Matt Davis beats Rahul Pahuja.",
         "Davis leads the series 13 and 8 and won 152.68 to 104.32 in Week 7. First in points against third in points, in the consolation game. It is the best matchup of the week and it is for fifth place. Matt, check who is playing before you set it."),
        ("Pack Up", "Bryce Young starts for Rahul Pahuja in Week 15.",
         "37.18 on the bench. Carolina is home to Cincinnati. Rahul, you won with him sitting. Imagine the other thing."),
        ("WPB Steel City", "Bob Dorsch beats Aaron Jezioro.",
         "Dorsch leads the series 15 and 6, and Jezioro won 132.36 to 92.44 in Week 5. The defending champion against a man who just set a nearly perfect bye week. Somebody start the Seahawks defense."),
        ("| croup", "Brock Purdy clears 18 for Aaron Jezioro.",
         "38.32 and 23.48 the last two weeks. San Francisco plays Thursday night at the Chargers, so Jezioro has to set it early. He has started Purdy once in a row. I would like to see two."),
        ("Napoleon's Army", "Michael Turner beats Ryan Kelly.",
         "Turner just scored 113.56. Kelly just scored 85.28. Turner has not beaten anyone in this league this season who is not Billy Norton, and I say Kelly is the second."),
        ("Old Man Smashers", "Ryan Kelly scores 90 or more in Week 15.",
         "136.96 and 85.28 the last two weeks. Yes, I picked against him. He can score 90 and lose. Justin Jefferson is home to Detroit on Sunday night."),
        ("I Loved You Tom Brady", "Ladd McConkey starts for Billy Norton on the bye.",
         "Four straight weeks on the bench, outscoring a starter every time. There is no opponent this week, Billy. Nobody can beat you. Put him in."),
    ]))

    # ---- HARDWARE
    parts.append('<h2 id="hardware">The Hardware</h2>')
    parts.append(gil(
        "One piece of hardware per owner per week. Sit of the Week goes first to a benching that cost a game, then by size. When an owner already holds one, the next name in line takes it. A bye-week lineup never takes a trophy."))
    parts.append(award(
        "good", "Owner of the Week", "Rahul Pahuja · Pack Up",
        "147.56, the high score of the week, and a win over all nine other teams that played. He beat the second seed by 24.32. Jaxon Smith-Njigba's 43.60 was 26.13 over his projection, the best start in the league this week. Spencer Lentz was second at 129.22.",
        "Third Owner of the Week of his season, and it sends him to the consolation bracket. Rahul had the best week in the league and it got him sixth place. He had 37.18 at quarterback on his bench and it did not matter, because he won anyway, and it would not have mattered if he had started him, because Smith won and Davis lost. Nothing Rahul did this week mattered, and he did all of it well."))
    parts.append(award(
        "bad", "Worst Owner of the Week", "Matt Davis · Dallas Dawgs",
        "96.88 in a game that decided his season, with Jahmyr Gibbs and Quinshon Judkins in the lineup at zero. Neither played. He beat three of the nine other teams. Ryan Kelly's 85.28 was the low score of the week, and Kelly was 3 and 8 with nothing to play for.",
        "Second Worst Owner of his season. The low score belonged to Ryan Kelly, and I do not care. Kelly had nothing to play for. Davis was playing for the two seed with the most points in the league in his back pocket, and he turned in a lineup with two empty chairs. He would have lost anyway, by 0.66, and I do not care about that either. Start nine players who are playing and lose by 0.66. Then we can talk."))
    parts.append(award(
        "good", "Start of the Week", "Eric Olson · Josh Allen, 43.14",
        "Projected for 22.09, so 21.05 over. Rahul Pahuja's Jaxon Smith-Njigba was 26.13 over and the biggest of the week, and Pahuja holds Owner of the Week. Chuba Hubbard's 40.50 for Spencer Lentz was 18.46 over and next.",
        "Second Start of the Week of his season. Olson won by 16.56 and Allen beat his projection by 21.05, so the quarterback is the whole margin and then some. The other eight men in that lineup scored 70.30. His tight end scored 1.50. Eric Olson is in the semifinals because one player had the game of the month in the right week, against the one opponent he almost never loses to. Some men are lucky. Eric has it scheduled."))
    parts.append(award(
        "bad", "Sit of the Week", "Aron Rogers · Pat Bryant, 15.90 on the bench",
        "No benching cost a game this week, so it goes by size. Josh Downs started for 2.70, a 13.20 swing in a game Rogers lost by 24.32. Rahul Pahuja's Bryce Young behind C.J. Stroud was 21.92 and the biggest of the week, and Pahuja holds Owner of the Week.",
        "Second Sit of the Week of his season. Rogers signed Pat Bryant this week. Did the work. Found the player. And then left him on the bench for 15.90 while Josh Downs gave him 2.70. He also started Audric Estime for 0.80. It decided nothing this week. Next week is a one-week semifinal, and the same mistake ends his season."))
    parts.append(award(
        "bad", "Waste of the Week", "Bob Dorsch · 29.00 left behind",
        "The most left on a bench in the league this week. The Seahawks defense scored 15.00 behind the Steelers defense's 4.00, Jalen Coker 13.00 behind DeVonta Smith's zero, and Jordan Mason 10.50 behind Rhamondre Stevenson's 5.50. Rahul Pahuja left 27.62 and was next.",
        "First Waste of the Week of his season. The defending champion finishes 6 and 7 and goes out leaving 29.00 on the bench in a game he lost by 29.84. He needed 29.85. Bob came up 85 hundredths short of a perfect excuse. Two weeks ago this man scored 201.30. He closes the year in the consolation bracket with a waiver-claim defense he forgot to start."))

    # ---- LEDGER
    parts.append('<h2 id="ledger">The Bench Ledger</h2>')
    parts.append(boomer(
        "All eleven of you, every week, the whole regular season. And look who finishes on top. The first seed. Spencer Lentz left 236.68 on his bench this year, more than anybody in the league, and added 8.62 to it on the way out. Aaron Jezioro is second at 231.34, and he had a week off to catch up and left 1.20. Bob Dorsch is third at 202.90. Michael Smith has the cleanest bench in the league at 99.04, which explains how a man gets to the playoffs seventh in points. He does not have many. He uses every one."))
    parts.append(ledger(ledger_rows(FACTS, SEASON), 14, season_note=(
        "Season totals come from the season ledger through Week 14 and include bye weeks. Spencer Lentz leads at 236.68, Aaron Jezioro is second at 231.34, Bob Dorsch third at 202.90. Michael Smith has left the fewest, 99.04.")))
    parts.append(gil(
        "No bench cost a game this week. Bob Dorsch left 29.00 and lost by 29.84. Rahul Pahuja left 27.62 and won by 24.32. Matt Davis left 15.90 and lost by 16.56. Aaron Jezioro left 1.20 on the bye."))
    parts.append(boomer(
        "The team with the most wasted points in the league is the first seed and the team with the fewest is the fourth, and they play each other in the semifinal. One of them throws away more than anyone and wins anyway. The other throws away nothing and wins anyway. I do not know what the lesson is and I have had fourteen weeks to find one."))

    # ---- WIRE
    parts.append('<h2 id="wire">The Waiver Wire</h2>')
    parts.append(gil(
        "<strong>Best move that made a lineup:</strong> Matt Davis signing Jason Sanders, who started and scored 19.00, the best game by a kicker in the league this week. Michael Smith's Fernando Mendoza started for 10.34, Eric Olson's Jaguars defense for 8.00, and Aron Rogers's Browns defense for 6.00."))
    parts.append(gil(
        "<strong>Least from a move that made a lineup:</strong> Aron Rogers's Audric Estime, who started for 0.80. Eric Olson's AJ Barner, claimed on waivers, started for 1.50. Olson also released the Bengals defense, which scored 14.00, to sign the Jaguars defense, which scored 8.00."))
    parts.append(boomer(
        "Matt Davis worked the wire this week. He found a kicker and the kicker scored 19. Best move in the league. So he can do it. He can open the page, look at who is available, and pick a good one. He did it at kicker. He just did not do it at the two spots where his starters were not playing. And two of the best pickups of the week never left the bench: Cam Ward, 25.54 for Spencer Lentz, and Pat Bryant, 15.90 for Aron Rogers. Both of those men are in the playoffs. Start your pickups."))
    parts.append(gil(
        "Eleven moves went through, two fewer than last week."))

    # ---- NEXT
    parts.append('<h2 id="next">The Playoffs</h2>')
    parts.append(gil(
        "The semifinals are one week, Week 15. Spencer Lentz, the first seed, plays Michael Smith, the fourth. The series is 12 and 12, and Smith won both meetings this season. Aron Rogers, the second seed, plays Eric Olson, the third. Rogers won their only meeting this season, 163.62 to 102.14 in Week 10. The final is Week 16. In the consolation games, Matt Davis plays Rahul Pahuja, Bob Dorsch plays Aaron Jezioro, and Ryan Kelly plays Michael Turner. Billy Norton has the bye. The 49ers and Chargers start it Thursday night."))
    parts.append(boomer(
        "One week. No second chances, no averaging it out. Spencer Lentz gets the one man in this league who beat him twice this year, and Smith did it with 89 points the last time. Rogers gets Olson, who just watched his quarterback score 43 and now has to ask for it again. And over in the other bracket, the two best teams that did not make it play each other for fifth place. Davis against Pahuja. Three thousand three hundred points between them and nothing to win. I picked Smith. Every number on this page says I am wrong. I have read them."))
    parts.append(custer_wk14.foh())
    return "".join(parts)


if __name__ == "__main__":
    body = build()
    nav = NAV if 'id="race"' in body else NAV.replace('<li><a href="#race">The Race</a></li>', "")
    doc = booth.page(
        "foh", 14, HEADLINE, DEK, body, META, "foh-week-14.png", nav=nav,
        published="2026-12-17T00:30:00-05:00",
    )
    booth.sweep(doc)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs", "foh", "week-14.html")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(doc)
    print("wrote", out, len(doc), "bytes")
