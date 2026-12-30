"""Dewart Lake FFL, Week 16: the two-week semifinals and the Toilet Bowl first round are decided
(Weeks 15 and 16 added together), and the final is set. Editorial.

PLAYOFF EDITION, second issue. Every card shows the TWO-WEEK total (the round), with the Week 16
score in the note. Calls made last week were on the Week 16 score only and are graded on it. The
final is Spencer Lentz against Kent Frenger over Weeks 17 and 18, so it gets the Tale Of The Tape
at the top of the page (the feature Spencer approved for the Friends of Herb final, reused here
because he asked for the final to be the story: "Kent and I enter a 2 week final").

Boomer runs SCORCHING (standing). Gil is the straight man. Nobody is safe, Spencer gets no alibis
and never gloats, clean language on the page. Mama Beth and DA, never "Mother" or "Dad". Mama Beth
is never the headline, Worst Owner or Boomer's jab target. The copy never says or implies who
writes the Booth, and never mentions any other league.

Verified against dlffl_wk16_facts.json (playoff mode in espn_facts.js: round totals on every
matchup), dlffl_wk15_facts.json, dlffl_season.json through Week 16, dlffl_history.json and
gen2/hist_dlffl_games.json.
"""
import os

import booth
from booth import award, boomer, calls_list, gil, graded_list, halftime_tiles, jump, ledger, mcard, tape, TAPE_CSS
from compute import by_owner, load

FACTS = load("dlffl_wk16_facts.json")
SEASON = load("dlffl_season.json")
T = by_owner(FACTS)


def _wk(owner, week):
    return next(w for w in SEASON["owners"][owner]["weeks"] if w["week"] == week)


def round_row(owner):
    """Two-week row for a card: the round total, and the points left behind across both weeks."""
    t = T[owner]
    return {"team": t["name"], "owner": SEASON["owners"][owner]["display"],
            "score": round(_wk(owner, 15)["score"] + _wk(owner, 16)["score"], 2),
            "left": round(_wk(owner, 15)["benchPoints"] + _wk(owner, 16)["benchPoints"], 2)}


SCALE = max(round_row(t["owner"])["score"] + round_row(t["owner"])["left"] for t in FACTS["perTeam"])

OWNER_OF_WEEK = "Owner of the Week · Spencer Lentz, 120.86"
WORST_OWNER = "Worst Owner · Ryan Reed, 71.78"

NAV = (
    '<nav class="nav" aria-label="Sections"><ul>'
    "<li><a href=\"#final\">The Final</a></li>"
    "<li><a href=\"#winners\">The Winner's Bracket</a></li>"
    "<li><a href=\"#hardware\">The Hardware</a></li>"
    "<li><a href=\"#toilet\">The Toilet Bowl</a></li>"
    "<li><a href=\"#ledger\">The Bench Ledger</a></li>"
    "<li><a href=\"#wire\">The Waiver Wire</a></li>"
    '</ul></nav>'
)

HEADLINE = "Kent Frenger Lost Week 16 By 35.80 And Made The Final Anyway. He Plays Spencer Lentz For The Title Over The Next Two Weeks."
DEK = (
    "The semifinals are finished. Kent Frenger, the defending champion, beat Geoff Cavender 262.24 to 238.80 over two weeks, and Spencer Lentz beat Scott Reisert 253.26 to 202.46. Cavender had the best score in the league in Week 16 and left Samaje Perine's 33.10 on his bench in a round he lost by 23.44. Lentz has four titles and Frenger has one. They have played one final against each other, in 2013. This one runs through Weeks 17 and 18. In the Toilet Bowl, Ryan Reed had the lowest score in the league and advanced. Boomer went 1 and 11."
)
META = (
    "Gil and Boomer call Week 16 of the Dewart Lake FFL: the two-week semifinals are settled and the final is Spencer Lentz against defending champion Kent Frenger over Weeks 17 and 18. Tale of the tape, Geoff Cavender's 33.10 on the bench, and the Toilet Bowl."
)


def ledger_rows_round():
    """A decided two-week round. The verdict asks one thing: was the Week 16 bench alone bigger than
    the two-week margin he lost by. Styling keys off that verdict, never the rank."""
    rows = []
    for t in sorted(FACTS["perTeam"], key=lambda x: -x["left"]):
        o = SEASON["owners"][t["owner"]]
        m = next(m for m in FACTS["matchups"] if t["owner"] in (m["homeOwner"], m["awayOwner"]))
        won = m["winnerId"] == t["teamId"]
        margin = m["round"]["totalMargin"]
        if won:
            verdict, cls = "No, won", ""
        elif t["left"] > margin:
            verdict, cls = f"Yes, by {margin:.2f}", "yes"
        else:
            verdict, cls = "No, lost", ""
        rows.append((o["display"], t["left"], verdict, cls, round(o["totals"]["benchPoints"], 2)))
    return rows


def build():
    parts = []
    teams = [(t["name"], SEASON["owners"][t["owner"]]["display"]) for t in FACTS["perTeam"]]
    parts.append(jump(teams))

    parts.append('<h2 id="board">The Scoreboard</h2>')
    parts.append(gil(
        "The first round of the playoffs is finished. Every matchup in this league ran two weeks, Weeks 15 and 16 added together, and the higher total goes on. Every card below shows the two-week total, with the Week 16 score in the note underneath. The final is set and it comes first. Then the two semifinals, The Hardware, and The Toilet Bowl."))
    parts.append(boomer(
        "Last week I had to wait. Nobody had won, nobody had lost, and I sat on my hands for seven days. Now six games are over and I can say it. Two teams are playing for the title. One of them lost his week by 35.80 and is in the final anyway. The man he beat scored 126 and left 33 more on his bench. I waited a week for that. It was a good wait."))

    # ================= THE FINAL: TALE OF THE TAPE
    parts.append(TAPE_CSS)
    parts.append('<h2 id="final">The Final · Tale Of The Tape</h2>')
    parts.append(gil(
        "Spencer Lentz, the first seed at 11 and 3, plays Kent Frenger, the third seed at 8 and 6 and the defending champion, for the Dewart Lake title. It is one matchup over two weeks, Weeks 17 and 18 added together. It starts Thursday night with the Ravens at the Bengals. If the two-week totals finish tied, bench points decide it."))
    parts.append(boomer(
        "Lentz has four titles and none since 2019. Frenger needed 17 seasons to win his first and is one matchup from two in a row. They have played 28 times and for the title once. This is the second, and one of them thinks about it all winter."))
    parts.append(halftime_tiles([
        ("17 and 11", "Lentz leads the series since 2009"),
        ("2013", "their one final, Lentz 118.00 to 81.78"),
        ("4 and 3", "Lentz in finals. Frenger is 1 and 3"),
        ("262.24", "Frenger's semifinal total, the highest of the four"),
    ]))
    parts.append(tape(
        "The record",
        ["", "Lentz", "Frenger"],
        [
            ("Titles", "4 (2010, 2013, 2016, 2019)", "1 (2025)"),
            ("Finals", "4 and 3", "1 and 3"),
            ("Last final", "2022, lost 233.56 to 198.52", "2025, won 238.02 to 156.82"),
            ("Head to head", "17 wins", "11 wins"),
            ("Head to head in the Winner's Bracket", "2 wins (2013, 2014)", "1 win (2018, two weeks)"),
            ("This season", "11 and 3, first seed", "8 and 6, third seed"),
            ("Regular season points", "1,921.88", "1,694.60"),
            ("Semifinal", "253.26, won by 50.80", "262.24, won by 23.44"),
            ("Week 16 alone", "120.86", "90.70"),
        ],
        "Records go back to 2009, the first season on record. A two-week playoff round counts as one game."))
    parts.append(gil(
        "Lentz won the league in 2010, 2013, 2016 and 2019. A fifth title would tie Casey Couture for the most in league history. He is 4 and 3 in finals. His last title, in 2019, was won by 0.82 over two weeks. His last final was 2022, and Mama Beth beat him 233.56 to 198.52. He had the most points in the league this regular season by 227.28."))
    parts.append(boomer(
        "Four titles. I will say it because it is true. I will also say the last one was seven seasons ago and he won it by 0.82. Eighty-two hundredths of a point, over two weeks. The last time he got this far, he lost by 35. And look at how he got here this time. He started Parker Washington in the flex for 0.90. He started Brian Robinson Jr. for 4.20. Emanuel Wilson scored 15.90 on his bench. The first seed got 5.10 out of two starting spots in the deciding week of a semifinal and won it by fifty. Nobody should feel good about that, on either side."))
    parts.append(gil(
        "Frenger won his first title last season, in his 17th year in the league, beating Casey Couture 238.02 to 156.82. He is 1 and 3 in finals. He lost them in 2013, 2015 and 2018, and the first of those was to Lentz. Only Casey Couture, in 2020 and 2021, has won this league two years in a row. Frenger scored 171.54 in Week 15 and 90.70 in Week 16."))
    parts.append(boomer(
        "The defending champion scored 90.70 with a trip to the final on the table. His quarterback scored 7.40. His tight end scored 3.20. Pat Bryant scored 25.10 on his bench and Anthony Richardson Sr. scored 16.42 next to him. He lost the week by 35.80. He is in the final because of one week, and that week was the week before this one. Kent built a 59 point lead and then spent seven days trying to hand it back. He had 23.44 of it left when the clock ran out."))
    parts.append(gil(
        "In fairness to Kent Frenger, his 171.54 in Week 15 is the best score any team has put up in these playoffs, and his 262.24 is the highest two-week total in the league."))
    parts.append(gil(
        "Lentz leads the series 17 and 11. Frenger won four straight from 2023 through last season. Lentz won both meetings this year, 134.26 to 118.70 in Week 3 and 147.26 to 115.58 in Week 14. In the Winner's Bracket, Lentz won the 2013 final and a 2014 playoff game, 182.76 to 124.74. Frenger won their only two-week game in this bracket, a 2018 semifinal, 268.98 to 221.96."))
    parts.append(tape(
        "Position by position, from the Week 16 lineups",
        ["", "Lentz", "Frenger"],
        [
            ("Quarterback", "C.J. Stroud 14.06", "Caleb Williams 7.40"),
            ("Running backs", "Chuba Hubbard 19.70, Brian Robinson Jr. 4.20", "Tony Pollard 18.00, Kenneth Walker III 15.60"),
            ("Receivers", "Jaxon Smith-Njigba 25.70, Tee Higgins 6.80", "DJ Moore 12.50, Ja'Marr Chase 11.50"),
            ("Tight end", "Brock Bowers 14.50", "Trey McBride 3.20"),
            ("Flex", "Parker Washington 0.90", "Bhayshul Tuten 11.50"),
            ("Kicker", "Cam Little 18.00", "Ka'imi Fairbairn 4.00"),
            ("Defense", "Panthers 17.00", "Broncos 7.00"),
            ("Total", "120.86", "90.70"),
        ]))
    parts.append(gil(
        "From the Week 16 lineups, Lentz had the better of it at quarterback, receiver, tight end, kicker and defense. Frenger had it at running back, 33.60 to 23.90, and in the flex. A week earlier Frenger's lineup scored 171.54, with Caleb Williams at 35.04 and five starters at 19 or more."))
    parts.append(boomer(
        "Everything in that table says Lentz. I have picked against Spencer Lentz in five of the last six weeks and been right once. A smarter man would stop. I am taking Frenger. The only time these two played a two-week game in this bracket, Kent won it by 47.02. The lineup that scored 171 is still on that roster. And somebody on this page has to believe in the champion, because the champion did not look like he did this week. In ink, down the page."))

    # ================= THE WINNERS BRACKET
    parts.append("<h2 id=\"winners\">The Winner's Bracket</h2>")
    parts.append(gil(
        "Two semifinals, two weeks each. The winners play the final over Weeks 17 and 18. The two that lost play each other for third place over the same two weeks."))

    # ---- 1. Frenger over Cavender
    w, l = round_row("Kent Frenger"), round_row("Geoff Cavender")
    parts.append(mcard(
        "m-frenger", "Semifinal · Frenger by 23.44 over two weeks, after losing Week 16 by 35.80", w, l,
        "Week 16: Cavender 126.50, Frenger 90.70. George Pickens 26.30, Ashton Jeanty 25.70 and Tyler Warren 17.80 for Geoff Cavender, with Josh Jacobs at 4.60, Carnell Tate at zero, and Samaje Perine's 33.10 on his bench. Tony Pollard 18.00 and Kenneth Walker III 15.60 for Kent Frenger, with Caleb Williams at 7.40 and Trey McBride at 3.20, and Pat Bryant's 25.10 on his bench. Week 15: Frenger 171.54, Cavender 112.30.",
        SCALE, key=True))
    parts.append(gil(
        "Kent Frenger, the third seed, beats Geoff Cavender, the second seed, 262.24 to 238.80. Frenger led by 59.24 after Week 15. Cavender won Week 16 by 35.80 with the high score in the league, 126.50, and outscored all eleven other teams. It was not enough. He lost the round by 23.44. Samaje Perine scored 33.10 on his bench. Carnell Tate was in his lineup at receiver and did not play, and Josh Jacobs started at running back for 4.60. Perine in place of either one wins Cavender the semifinal."))
    parts.append(boomer(
        "Geoff. Last week I told you the entire plan. Play the men who score. You had a running back score 33.10 and he was on your bench. You had a receiver in your lineup who was projected for zero, and the projection was right. Put Perine in for Tate and you win this semifinal by 9.66. Put him in for Jacobs and you win it by 5.06. You took 35.80 off a 59 point lead in one week. You scored more than everybody in this league. And you are playing for third because of one man who was already on your team."))
    parts.append(gil(
        "In fairness to Geoff Cavender, Josh Jacobs was projected for 15.12 and Samaje Perine for 14.94, so that choice was close on paper. He got 26.30 from George Pickens in the flex on a projection of 12.62, and he started the Jets defense for 15.00 with the Bears defense at 8.00 on his bench. His 238.80 was 36.34 more than Scott Reisert scored in the other semifinal."))
    parts.append(boomer(
        "And then there is the man who won. Kent Frenger's best lineup this week was 116.52 and he turned in 90.70. Pat Bryant, 25.10, sitting down. A quarterback at 7.40 one week after the same quarterback scored 35.04. Frenger is 4 and 0 against Geoff Cavender for his career and this is the first one of the four he should send a thank-you note for."))

    # ---- 2. Lentz over Reisert
    w, l = round_row("Spencer Lentz"), round_row("Scott Reisert")
    parts.append(mcard(
        "m-lentz", "Semifinal · Lentz by 50.80 over two weeks, and into the final", w, l,
        "Week 16: Lentz 120.86, Reisert 89.10. Jaxon Smith-Njigba 25.70, Chuba Hubbard 19.70, Cam Little 18.00 and the Panthers defense 17.00 for Spencer Lentz, with Brian Robinson Jr. at 4.20 and Parker Washington at 0.90, and Emanuel Wilson's 15.90 on his bench. Sean Tucker 23.40 and Jahmyr Gibbs 22.40 for Scott Reisert, with Cam Ward at 8.50, Javonte Williams at 5.40, KC Concepcion at 4.00 and George Kittle at 3.70. Week 15: Lentz 132.40, Reisert 113.36.",
        SCALE))
    parts.append(gil(
        "Spencer Lentz, the first seed, beats Scott Reisert, the fourth seed, 253.26 to 202.46. Lentz led by 19.04 after Week 15 and won Week 16 by 31.76. His 120.86 was the second-best score of the week and outscored ten teams. He left 17.80 behind. Reisert's 89.10 outscored three teams, and he left 20.70 behind after leaving 2.40 a week ago. The lifetime series is now 5 and 5."))
    parts.append(boomer(
        "I called this one for Scotty Reisert. Not the round, the week. I said he wins the back half. He lost the back half by 31.76. His quarterback scored 8.50 with Jared Goff at 13 behind him. Javonte Williams, 5.40. George Kittle, 3.70. KC Concepcion, 4.00, with Keenan Allen scoring 11.40 on the bench. Two running backs gave him 45.80 and the other seven men in that lineup gave him 43.30. Last week I said Scotty does not waste a point. This week he left 20.70 on the bench in a semifinal. He picked the one week it could hurt him."))
    parts.append(gil(
        "In fairness to Scott Reisert, he made the playoffs by 0.84 points and took the first seed into the second week of a semifinal. Sean Tucker, whom he signed a week ago, scored 23.40. Cam Ward was projected for 21.80."))
    parts.append(boomer(
        "And the first seed. Jaxon Smith-Njigba gave him 25.70. A kicker gave him 18. A defense he signed this week gave him 17. That is 35 points from the two spots nobody drafts on purpose. Then look at the middle of that lineup. Tee Higgins, 6.80. Brian Robinson Jr., 4.20. Parker Washington in the flex for 0.90 with 15.90 sitting behind him. He won by fifty and I would not show that lineup to anyone I respected."))

    GRADED = ([
        ("Simba St. Gibbs Lion Kings", "Scott Reisert outscores Spencer Lentz in Week 16.", "WRONG",
         "89.10 to 120.86. I said he wins the back half. He lost it by 31.76. That is one right in the last six times I have picked against first place."),
        ("Balls Deep", "Chuba Hubbard clears 18 for Spencer Lentz.", "RIGHT",
         "19.70. The only call I got right in the whole league this week."),
        ("Berlin Blitz", "Kent Frenger scores 125 or more in Week 16.", "WRONG",
         "90.70. I said the lineup that scored 171 was not a one-week lineup. It was a one-week lineup."),
        ("Hawk Tua Tagovailoa", "Jordan Love clears 20 for Geoff Cavender.", "WRONG",
         "15.20. Short by 4.80. It was also nowhere near the top of Geoff's problems."),
        ("DA The Badenov's", "DA scores 130 or more in Week 16.", "WRONG",
         "108.10. He left 2.00 on his bench, so that was nearly all there was. Christian McCaffrey scored 7.20."),
        ("Cosby Copperheads", "Doug Fields scores 90 or more in Week 16.", "WRONG",
         "83.98. Six short. Derrick Henry scored 0.40. He did start the right quarterback, and I gave him that."),
        ("An alBum Cover", "CeeDee Lamb clears 12 for Adam Calvelage.", "WRONG",
         "9.20. Two weeks, 12.30 points, on projections that added up to 35. Adam won the round without him."),
        ("The Scranton Strangler", "Scott Howard outscores Adam Calvelage in Week 16.", "WRONG",
         "106.58 to 114.04. He was 7.46 short for the week and 38.40 short for the round."),
        ("One Under akaThe Mulligan", "Jordan Addison starts for Casey Couture in Week 16.", "WRONG",
         "On the bench, 4.70. Emeka Egbuka started and scored 18.90. Casey ignored me for the second week in a row and was right for the second week in a row."),
        ("Holy Rollers", "Adam Hershberger outscores Casey Couture in Week 16.", "WRONG",
         "88.02 to 98.74. I said he would find a quarterback, and he did, and Justin Herbert scored 19.92. Then he started a running back who did not play."),
        ("BearDown", "Bryce Young clears 18 for Ryan Reed.", "WRONG",
         "13.28. I raised the number because he kept walking past it. He stopped walking."),
        ("Momma's Boys", "Mama Beth scores 90 or more in Week 16.", "WRONG",
         "89.62. Short by 0.38. Her tight end scored minus 0.10. I was on her side and I lost by less than half a point, and that one is mine, not hers."),
    ])
    CALLS = ([
        ("Berlin Blitz", "Kent Frenger outscores Spencer Lentz in Week 17.",
         "This is a call on Week 17 alone. The title is my pick too, and I will answer for it in two weeks. Caleb Williams scored 35.04 and then 7.40, and I am calling that the 35 shows up against Detroit on Sunday."),
        ("Balls Deep", "Jaxon Smith-Njigba clears 18 for Spencer Lentz.",
         "25.70 this week. Seattle is at Carolina on Sunday. If first place takes a lead into Week 18, this is the man who built it."),
        ("Hawk Tua Tagovailoa", "Samaje Perine starts for Geoff Cavender in Week 17.",
         "33.10 on the bench in a semifinal lost by 23.44. Geoff, I am not asking for points this time. I am asking for a lineup with the man in it."),
        ("Simba St. Gibbs Lion Kings", "Scott Reisert scores 100 or more in Week 17.",
         "89.10 this week. He cleared 100 in ten of his fourteen regular season games. Third place is still a place, and Jahmyr Gibbs still plays for him."),
        ("DA The Badenov's", "DA outscores Adam Calvelage in Week 17.",
         "151.14 and 108.10 in this bracket, with 2.00 left behind this week. He is playing for fifth with the second-best two-week total in the whole league."),
        ("An alBum Cover", "Garrett Wilson clears 12 for Adam Calvelage.",
         "25.10 in the flex this week on a projection of 10.96. Adam keeps finding a receiver who scores 25. I am asking this one for half."),
        ("The Scranton Strangler", "Scott Howard outscores Casey Couture in Week 17.",
         "106.58 this week, the fifth-best score in the league. Casey won his week with two starters at zero. I am taking the man who plays nine."),
        ("One Under akaThe Mulligan", "Casey Couture leaves under 15 on his bench in Week 17.",
         "14.54 this week and 25.30 the week before. He has told me no twice in a row on lineup calls and been right twice, so this time I am calling that he gets it right."),
        ("Cosby Copperheads", "Doug Fields scores 90 or more in Week 17.",
         "83.98 this week with Derrick Henry at 0.40 and Audric Estime's 22.20 on the bench. Start the back who scores and 90 is there."),
        ("BearDown", "Bo Nix starts for Ryan Reed in Week 17.",
         "21.44 on the bench this week behind Bryce Young's 13.28. Denver is at New England on Sunday night. Ryan has two quarterbacks and it is time to use the other one."),
        ("Holy Rollers", "Justin Herbert clears 18 for Adam Hershberger.",
         "19.92 in his first week on the roster. Adam went a week with a quarterback who was not playing and then found a good one. I am asking the good one to do it again."),
        ("Momma's Boys", "Mama Beth outscores Adam Hershberger in Week 17.",
         "She won Week 16 by 17.84 and started a quarterback she signed that week for 24.52. I was on her side last week and missed by 0.38. I am staying right where I was."),
    ])
    WB = {"Balls Deep", "Simba St. Gibbs Lion Kings", "Hawk Tua Tagovailoa", "Berlin Blitz"}
    WBO = {"Spencer Lentz", "Scott Reisert", "Geoff Cavender", "Kent Frenger"}

    # ---- WINNER'S BRACKET: ON THE RECORD
    parts.append('<h2 id="calls">Winner\'s Bracket · On The Record</h2>')
    parts.append(boomer(
        "Twelve calls came due across the league. One right. Eleven wrong. One and eleven, Gil. Season record 75 and 105. I picked a number or a name for every owner in this league and exactly one of them did what I said. Four of the twelve were on the playoff teams and I went one and three. In ink, all of it."))
    parts.append(graded_list([g for g in GRADED if g[0] in WB]))
    parts.append(gil(
        "Four new ones for Week 17, one per team in this bracket. The final and the third place game are two weeks long, so these are calls on Week 17 alone."))
    parts.append(calls_list([c for c in CALLS if c[0] in WB]))

    # ---- WINNER'S BRACKET: WEEKS 17 AND 18
    parts.append('<h2 id="next">Winner\'s Bracket · Weeks 17 And 18</h2>')
    parts.append(gil(
        "The final is Spencer Lentz against Kent Frenger. Geoff Cavender and Scott Reisert play for third. Both run through Weeks 17 and 18, and nothing is settled until the second week ends. The Ravens and Bengals play Thursday night, New Year's Eve, with Tee Higgins on one side of the final and Ja'Marr Chase on the other. The Commanders and Jaguars and the Chiefs and Chargers play Saturday. The Texans and Packers finish Week 17 on Monday night."))
    parts.append(boomer(
        "Two weeks for the title. The first seed against the defending champion. Higgins and Chase in the same game on Thursday before anybody else has taken a snap. So the final opens with both men watching one game and pulling against each other in it. The last game of the week is Monday night in Green Bay, and nobody gets to stop watching until then."))

    # ---- HARDWARE
    parts.append('<h2 id="hardware">The Hardware</h2>')
    parts.append(gil(
        "One piece of hardware per owner per week, for the whole league. The trophies are for Week 16 alone, not the two-week round. Sit of the Week goes first to a benching that cost somebody a result. When an owner already holds one, the next name in line takes it."))
    parts.append(award(
        "good", "Owner of the Week", "Spencer Lentz · Balls Deep",
        "120.86, the best score of the week by a team that advanced. He won Week 16 by 31.76 and the semifinal by 50.80. Geoff Cavender's 126.50 was the high score, and he lost his round and holds Sit of the Week.",
        "Fourth Owner of the Week of his season, and the first one he got with a flex player who scored 0.90. He takes it because the only man who outscored him did not advance. A kicker and a defense gave Spencer 35. I am handing this over the way you hand a man his coat."))
    parts.append(award(
        "bad", "Worst Owner of the Week", "Ryan Reed · BearDown",
        "71.78, the low score of the week, outscored by all eleven teams. His kicker, Chase McLaughlin, was his top scorer at 16.00. Bo Nix scored 21.44 on his bench behind Bryce Young's 13.28. He lost Week 16 by 17.84 and still won his round by 10.70.",
        "Third Worst Owner of his season. Ryan Reed scored fewer points than anyone in this league, lost the week by 18, and advanced. His best player was the kicker. Nico Collins gave him 2.80. Cam Skattebo, 3.30. Jaylen Warren, 3.60. He is going on in the Toilet Bowl on the strength of last week's Bryce Young, and this week's Bryce Young was the wrong quarterback. In fairness, Gil would want me to say he led by 28.54 after Week 15, and that lead is the whole reason he advances."))
    parts.append(award(
        "good", "Start of the Week", "Adam Calvelage · Garrett Wilson, 25.10",
        "Projected for 10.96, so 14.14 over, the biggest gap of the week. His Jacory Croskey-Merritt was second at 14.05 over, with 23.70 on a projection of 9.65. Mama Beth started Spencer Rattler, whom she signed this week, for 24.52 with Patrick Mahomes at 13.84 on her bench.",
        "Third Start of the Week of his season and his second in a row. Last week it was Tetairoa McMillan. This week Adam had the two biggest surprises in the league in the same lineup, Garrett Wilson and Jacory Croskey-Merritt, 48.80 between them on projections of about 20. His quarterback scored 2.64. Adam Calvelage is winning Toilet Bowl games with whoever was not supposed to score, and I mean that with respect."))
    parts.append(award(
        "bad", "Sit of the Week", "Geoff Cavender · Samaje Perine, 33.10 on the bench",
        "Carnell Tate started at receiver and did not play. Perine's 33.10 was the full 33.10 Cavender left behind, the most in the league this week, and he lost the semifinal by 23.44. It is the only benching in the Winner's Bracket that changed who advanced.",
        "Second Sit of the Week of his season, to go with last week's Waste of the Week. Two playoff weeks, two trophies for the bench. Geoff, you were the second seed. You had the best week in the league. You are the reason I will be talking about Samaje Perine at a title game he is not in."))
    parts.append(award(
        "bad", "Waste of the Week", "Doug Fields · 27.00 left behind",
        "Audric Estime scored 22.20 on his bench while Derrick Henry started for 0.40. Drake London started and did not play. Geoff Cavender left more, 33.10, and holds Sit of the Week. Fields lost the round to DA by 96.08.",
        "Third Waste of the Week of his season, and his third week in a row with a trophy he did not want. Worst Owner, Worst Owner, and now this. Audric Estime has scored 20.30 and 22.20 on that bench the last two weeks. Doug finally started the right quarterback and I was ready to say something nice. Then I saw Derrick Henry. 0.40. With Estime right there."))

    # ================= THE TOILET BOWL
    parts.append('<h2 id="toilet">The Toilet Bowl</h2>')
    parts.append(gil(
        "Eight teams, four games, two weeks each, all of them now finished. Officially it is the consolation bracket. Around here it is the Toilet Bowl. The four winners move up and the four that lost move down, and the next round is two more weeks."))
    parts.append(boomer(
        "Nobody down here can win the league. One of them scored more over two weeks than the first seed did. One of them had the worst week of anybody and advanced. I do not make the bracket. I just read it out loud."))

    # ---- 3. DA over Fields
    w, l = round_row("dennis couture"), round_row("Doug Fields")
    parts.append(mcard(
        "m-da", "Toilet Bowl · DA by 96.08, the biggest margin on the board", w, l,
        "Week 16: DA 108.10, Fields 83.98. Josh Allen 26.14, Khalil Shakir 22.80 and Dalton Kincaid 14.60 for DA, with Christian McCaffrey at 7.20. Joe Burrow 21.48, Isaiah Likely 19.10 and the Browns defense 17.00 for Doug Fields, with Derrick Henry at 0.40 and Drake London at zero, and Audric Estime's 22.20 on his bench. Week 15: DA 151.14, Fields 79.18.",
        SCALE))
    parts.append(gil(
        "DA beats Doug Fields 259.24 to 163.16. DA's two-week total is the second-highest in the league, behind Kent Frenger's 262.24 and ahead of Spencer Lentz's 253.26. He left 2.00 behind in Week 16, the cleanest lineup in the league, and he now has the cleanest bench of the season at 127.00. Fields left 27.00 behind. DA leads the lifetime series 9 and 4."))
    parts.append(boomer(
        "259.24. That wins one of the two semifinals outright and loses the other one by three points. DA put it up in the Toilet Bowl against a man who scored 163. He left two points on his bench. Two. Josh Allen and Khalil Shakir gave him 48.94 between them. I said it last week and nothing has changed. Two points left behind, against a man who scored 163. Nobody has ever been that careful in a game that needed it less."))
    parts.append(gil(
        "In fairness to Doug Fields, he started Joe Burrow, who scored 21.48, over Kirk Cousins, who scored 13.34 on his bench. He had started the lower-scoring of those two quarterbacks three weeks in a row. He also started the Browns defense for 17.00 with the Bengals defense at 10.00 behind it."))
    parts.append(boomer(
        "Doug got the quarterback right. Three weeks I rode him. Burrow, then Cousins, then Burrow, wrong every time. This week, Burrow, right by 8.14. I said pick one and then start the other one, and for all I know that is what he did. And it did not matter, because Derrick Henry scored 0.40, Drake London did not play, and Audric Estime scored 22.20 on the bench, the second week running he has put up 20 or more back there. He fixed the one thing I yelled about and broke two things I had not gotten to yet."))

    # ---- 4. Calvelage over Howard
    w, l = round_row("Adam Calvelage"), round_row("Scott Howard")
    parts.append(mcard(
        "m-calvelage", "Toilet Bowl · Calvelage by 38.40 with a quarterback who scored 2.64", w, l,
        "Week 16: Calvelage 114.04, Howard 106.58. Garrett Wilson 25.10, Jacory Croskey-Merritt 23.70 and Tetairoa McMillan 19.70 for Adam Calvelage, with CeeDee Lamb at 9.20 and Brock Purdy at 2.64, and Jayden Daniels's 13.42 on his bench. Braelon Allen 22.50, Dak Prescott 19.88 and Rashee Rice 15.60 for Scott Howard, with Sam LaPorta at 4.00 and Reggie Virgil at 3.50. Week 15: Calvelage 119.28, Howard 88.34.",
        SCALE))
    parts.append(gil(
        "Adam Calvelage beats Scott Howard 233.32 to 194.92. Calvelage's 114.04 was the third-best score of the week and outscored nine teams. Brock Purdy scored 2.64 on a projection of 20.43, with Jayden Daniels at 13.42 on the bench. Howard's 106.58 was fifth-best, and he left 11.60 behind. Calvelage now leads the lifetime series 4 and 3."))
    parts.append(boomer(
        "Adam Calvelage got 2.64 from his quarterback and won the week. I had to read that twice. Last week I gave him credit for having the right quarterback two weeks in a row. This week the right one scored 13.42 on the bench and the one he started could not get to three. It did not matter. Garrett Wilson, 25. Jacory Croskey-Merritt, 23. Adam is moving up in the Toilet Bowl with the position switched off."))
    parts.append(gil(
        "In fairness to Scott Howard, Braelon Allen started this week and scored 22.50, one week after scoring 19.10 on his bench. His 106.58 would have won the week in two of the other five games."))
    parts.append(boomer(
        "Scott Howard put Braelon Allen in the lineup. Good. I asked. Then he released Shedeur Sanders, who scored 14.68, and signed Reggie Virgil, and started Reggie Virgil, and Reggie Virgil scored 3.50, with Jalen Coker at 12.30 on the bench behind him. Scott has now left 310.30 on his bench this season. Three hundred and ten. He won six straight to end the regular season and missed the playoffs, and he has a second team back there that never got a game."))

    # ---- 5. Reed over Mama Beth
    w, l = round_row("Ryan Reed"), round_row("Beth Couture")
    parts.append(mcard(
        "m-reed", "Toilet Bowl · Reed by 10.70 over two weeks, after losing Week 16 by 17.84", w, l,
        "Week 16: Mama Beth 89.62, Reed 71.78. Spencer Rattler 24.52, Tyler Allgeier 14.50 and Tank Bigsby 12.70 for Mama Beth, with Luther Burden III at 3.70 and Justice Hill's 19.80 on her bench. Chase McLaughlin 16.00 and Bryce Young 13.28 for Ryan Reed, with Jaylen Warren at 3.60, Cam Skattebo at 3.30 and Nico Collins at 2.80, and Bo Nix's 21.44 on his bench. Week 15: Reed 114.50, Mama Beth 85.96.",
        SCALE))
    parts.append(gil(
        "Ryan Reed beats Mama Beth 186.28 to 175.58, the closest round on the board. Reed led by 28.54 after Week 15. Mama Beth won Week 16 by 17.84 and came up 10.70 short over the two weeks. She signed Spencer Rattler this week and started him over Patrick Mahomes, and Rattler scored 24.52 to Mahomes's 13.84. Reed's 71.78 was the lowest score in the league. Reed now leads the lifetime series 3 and 2."))
    parts.append(boomer(
        "Mama Beth benched Patrick Mahomes for a quarterback she had signed that same week, and she was right by 10.68. She signed Tank Bigsby and started him for 12.70. She made the best lineup call in this league this week and she made it at quarterback, where half these men cannot pick between two names they have had since the draft. She won the week by 17.84. Ryan Reed advances on last week's lead. That is how the bracket works, and she did everything a lineup can do."))

    # ---- 6. Casey over Hershberger
    w, l = round_row("Casey Couture"), round_row("Adam Hershberger")
    parts.append(mcard(
        "m-casey", "Toilet Bowl · Casey by 17.08, with two starters who did not score", w, l,
        "Week 16: Casey 98.74, Hershberger 88.02. D'Andre Swift 21.00, Emeka Egbuka 18.90 and Chris Olave 15.40 for Casey Couture, with Pat Freiermuth and Drew Stevens at zero. Justin Herbert 19.92, Matthew Golden 14.50 and Blake Corum 14.00 for Adam Hershberger, with Malik Nabers at 5.10 and Zach Charbonnet at zero, and Denzel Boston's 16.40 and Jameson Williams's 13.00 on his bench. Week 15: Casey 93.86, Hershberger 87.50.",
        SCALE))
    parts.append(gil(
        "Casey Couture beats Adam Hershberger 192.60 to 175.52. Casey started a tight end, Pat Freiermuth, and a kicker, Drew Stevens, who did not score, and won the week by 10.72. Hershberger started Zach Charbonnet, who did not play, and left 24.30 behind, which is more than the 17.08 he lost the round by. In Week 15 his quarterback did not play and he had no other on the roster. Casey leads the lifetime series 8 and 5."))
    parts.append(boomer(
        "Casey Couture played seven men and won. A tight end at zero. A kicker at zero. He won the week by ten and the round by seventeen, because the man across from him spent two weeks doing the same thing one position at a time. Week 15, a quarterback who did not play. Week 16, he finds a quarterback, Justin Herbert gives him 19.92, and he starts a running back who did not play. Adam Hershberger left 24.30 on his bench in a round he lost by 17.08. Any one week of a full lineup and he is the one moving up."))
    parts.append(gil(
        "In fairness to Adam Hershberger, Justin Herbert was the right quarterback, with Trevor Lawrence at 13.64 on his bench, and he started the Ravens defense for 10.00. In fairness to Casey Couture, he started Emeka Egbuka over Jordan Addison, the reverse of what Boomer called for, and Egbuka scored 18.90 to Addison's 4.70."))
    parts.append(boomer(
        "That is two weeks in a row Casey has done the opposite of what I told him and been right by fourteen or more. Mendoza over Mayfield last week. Egbuka over Addison this week. I am beginning to think he reads this page and does the other thing on purpose. Casey, if that is the system, keep it. It is the only part of your lineup that is working. The tight end and the kicker are not."))

    # ---- TOILET BOWL: ON THE RECORD
    parts.append('<h2 id="toilet-calls">Toilet Bowl · On The Record</h2>')
    parts.append(boomer(
        "Eight of my twelve calls were down here. None right. Eight wrong. Zero and eight. The closest I came all week was 0.38, on Mama Beth's number, and that miss is mine."))
    parts.append(graded_list([g for g in GRADED if g[0] not in WB]))
    parts.append(gil(
        "Eight new ones for Week 17, one per team."))
    parts.append(calls_list([c for c in CALLS if c[0] not in WB]))

    # ---- TOILET BOWL: WEEKS 17 AND 18
    parts.append('<h2 id="toilet-next">Toilet Bowl · Weeks 17 And 18</h2>')
    parts.append(gil(
        "The next round is two weeks again, Weeks 17 and 18. The bracket is a ladder, so a team that won can draw a team that lost. Adam Calvelage plays DA. Scott Howard plays Casey Couture. Doug Fields plays Ryan Reed. Adam Hershberger plays Mama Beth."))
    parts.append(boomer(
        "DA against Adam Calvelage is the best game in this section and it is between a man who left two points on his bench and a man whose quarterback scored 2.64. One of them wastes nothing and the other one does not need a quarterback. See you when Week 17 is in the books, with six games at halftime again."))

    # ---- LEDGER
    parts.append('<h2 id="ledger">The Bench Ledger</h2>')
    parts.append(boomer(
        "All twelve of you, every week. Adam Hershberger added 24.30 and leads the league at 326.80. Scott Howard is second at 310.30, 16.50 behind. Doug Fields moved into third at 252.08 and Geoff Cavender is fourth at 248.26, DA has the cleanest bench in the league now at 127.00. He passed Scott Reisert, who is at 131.48 and picked the semifinal to leave 20.70."))
    _rows = ledger_rows_round()
    parts.append(gil("The Winner's Bracket."))
    parts.append(ledger([r for r in _rows if r[0] in WBO], 16))
    parts.append(gil("The Toilet Bowl."))
    parts.append(ledger([r for r in _rows if r[0] not in WBO], 16, season_note=(
        "Benched is Week 16 only. The Cost column asks whether the points left behind in Week 16 were more than the two-week margin the owner lost by. Season totals come from the season ledger through Week 16. Adam Hershberger leads at 326.80, Scott Howard is second at 310.30, Doug Fields third at 252.08. DA has left the fewest, 127.00.")))
    parts.append(gil(
        "Three owners left more behind in Week 16 than they lost their round by. Geoff Cavender left 33.10 and lost by 23.44. Adam Hershberger left 24.30 and lost by 17.08. Mama Beth left 22.60 and lost by 10.70, in a week she won by 17.84. Kent Frenger left 25.82, the third-most in the league, and won."))
    parts.append(boomer(
        "Last week I said if the Hershberger and Casey game finished inside what either of them left sitting, I would read both benches out loud. It finished 17.08 apart, and Casey left 25.30 in Week 15 by himself. So. Casey, this week: Ollie Gordon II 14.30, Baker Mayfield 14.08, J.K. Dobbins 9.40. Hershberger, this week: Denzel Boston 16.40, Trevor Lawrence 13.64, Jameson Williams 13.00, Rome Odunze 8.60. One of you started a tight end and a kicker at zero. The other one started a running back who did not play. That is me keeping my word, and it is the only thing I got right down here."))

    # ---- WIRE
    parts.append('<h2 id="wire">The Waiver Wire</h2>')
    parts.append(gil(
        "<strong>Best move that made a lineup:</strong> Mama Beth signing Spencer Rattler, who started and scored 24.52. Adam Hershberger's Justin Herbert started for 19.92, Spencer Lentz's Panthers defense started for 17.00, Adam Calvelage's Saints defense started for 13.00, and Mama Beth's Tank Bigsby started for 12.70."))
    parts.append(gil(
        "<strong>A move that went backwards:</strong> Scott Howard released Shedeur Sanders, who scored 14.68, for Reggie Virgil, who started and scored 3.50. Adam Hershberger released the Chiefs defense, which scored 14.00, and started the Ravens defense, which scored 10.00."))
    parts.append(boomer(
        "The best pickup of the week was a starting quarterback, and Mama Beth is the one who found him. And Adam Hershberger signed Tommy DeVito, released Tommy DeVito, and signed Justin Herbert, all inside one week. That is a man who went a full week with a quarterback who was not playing and decided it was never going to happen to him again. I respect it. I would have respected it more in Week 15."))
    parts.append(gil(
        "Fourteen moves went through, four fewer than last week."))
    _wb = sum(1 for m in FACTS["moves"] if m["owner"] in WBO)
    parts.append(gil(
        f"By bracket: the four Winner's Bracket teams made {_wb} of the {len(FACTS['moves'])} moves and the eight Toilet Bowl teams made {len(FACTS['moves']) - _wb}."))

    return "".join(parts)


if __name__ == "__main__":
    body = build()
    doc = booth.page(
        "dlffl", 16, HEADLINE, DEK, body, META, "dlffl-week-16.png", nav=NAV,
        published="2026-12-30T12:00:00-05:00",
    )
    booth.sweep(doc)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs", "dlffl", "week-16.html")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(doc)
    print("wrote", out, len(doc), "bytes")
