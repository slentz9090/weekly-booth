"""Dewart Lake FFL, Week 15, the first half of the two-week playoff rounds. Editorial.

PLAYOFF EDITION (Spencer, 2026-12-22: "It's the playoffs, so note the differences. Put the winners
bracket and consolation bracket into separate sections this week."). Every matchup in this league
is two weeks long now (Weeks 15 and 16 added together), so NOTHING was won or lost this week: every
card says "leads", never "beat", the Bench Ledger says the round is open, and no call is graded on a
matchup result. The Scoreboard is split into The Winner's Bracket and The Toilet Bowl.

Boomer runs SCORCHING (standing). Gil is the straight man. Nobody is safe, Spencer gets no alibis and
never gloats, clean language on the page, roast cap and Gil defenses apply. Mama Beth and DA, never
"Mother" or "Dad". Mama Beth is never the headline, Worst Owner or Boomer's jab target. THE RACE ended
with the playoff cut. The copy never says or implies who writes the Booth.

Verified against dlffl_wk15_facts.json (playoff mode: tier, decided, leaderId on every matchup),
dlffl_season.json through Week 15 and gen2/data with Weeks 1 to 14 appended.
"""
import os

import booth
from booth import award, boomer, calls_list, gil, graded_list, jump, ledger, mcard
from compute import by_owner, load

FACTS = load("dlffl_wk15_facts.json")
SEASON = load("dlffl_season.json")
T = by_owner(FACTS)
SCALE = max(t["score"] + t["left"] for t in FACTS["perTeam"])

OWNER_OF_WEEK = "Owner of the Week · Kent Frenger, 171.54"
WORST_OWNER = "Worst Owner · Doug Fields, 79.18"

NAV = (
    '<nav class="nav" aria-label="Sections"><ul>'
    "<li><a href=\"#winners\">The Winner's Bracket</a></li>"
    "<li><a href=\"#hardware\">The Hardware</a></li>"
    "<li><a href=\"#toilet\">The Toilet Bowl</a></li>"
    "<li><a href=\"#ledger\">The Bench Ledger</a></li>"
    "<li><a href=\"#wire\">The Waiver Wire</a></li>"
    '</ul></nav>'
)

HEADLINE = "DA Outscored Three Of The Four Playoff Teams This Week. He Is Playing For Fifth Place."
DEK = (
    "DA scored 151.14 in the Toilet Bowl and leads Doug Fields by 71.96. The playoff rounds in this league are two weeks long, so nobody won and nobody lost: everybody leads or trails, and Week 16 finishes it. In the semifinals, Kent Frenger scored 171.54 and leads Geoff Cavender by 59.24, and Spencer Lentz leads Scott Reisert by 19.04. Adam Hershberger started a quarterback who did not play, had no other quarterback, and trails by 6.36. Boomer went 6 and 6."
)
META = (
    "Gil and Boomer call Week 15 of the Dewart Lake FFL, the first half of the two-week playoff rounds: DA outscores three of the four playoff teams from the Toilet Bowl, Kent Frenger opens the semifinals with 171.54 and a 59.24 lead, and Spencer Lentz leads Scott Reisert by 19.04."
)


def card_rows(lead_owner, trail_owner):
    w, l = T[lead_owner], T[trail_owner]
    return (
        {"team": w["name"], "owner": SEASON["owners"][lead_owner]["display"], "score": w["score"], "left": w["left"]},
        {"team": l["name"], "owner": SEASON["owners"][trail_owner]["display"], "score": l["score"], "left": l["left"]},
    )


def ledger_rows_open():
    """Two-week round: no bench has cost anybody a game yet, so the verdict column says so."""
    rows = []
    for t in sorted(FACTS["perTeam"], key=lambda x: -x["left"]):
        o = SEASON["owners"][t["owner"]]
        lead = next(m["leaderId"] for m in FACTS["matchups"] if t["owner"] in (m["homeOwner"], m["awayOwner"])) == t["teamId"]
        rows.append((o["display"], t["left"], "Open, leads" if lead else "Open, trails", "", round(o["totals"]["benchPoints"], 2)))
    return rows


def build():
    parts = []
    teams = [(t["name"], SEASON["owners"][t["owner"]]["display"]) for t in FACTS["perTeam"]]
    parts.append(jump(teams))

    parts.append('<h2 id="board">The Scoreboard</h2>')
    parts.append(gil(
        "This is the playoff edition, and the scoreboard works differently. Every matchup in this league now runs two weeks, Weeks 15 and 16 added together. Nobody won this week and nobody lost. Every card below shows who leads and by how much, with one week to play. The four playoff teams are in The Winner's Bracket. The other eight are in The Toilet Bowl, and they get their own section."))
    parts.append(boomer(
        "Halftime, Gil. Twelve teams, six games, and every one of them is at halftime. Nobody gets a W this week. Nobody gets an L. I have to wait seven days to tell half this league I told them so, and I want it on the record that I do not care for it."))

    # ================= THE WINNERS BRACKET
    parts.append("<h2 id=\"winners\">The Winner's Bracket</h2>")
    parts.append(gil(
        "Two semifinals, two weeks each. The team with the higher two-week total in each semifinal goes to a two-week final in Weeks 17 and 18."))

    # ---- 1. Frenger leads Cavender
    w, l = card_rows("Kent Frenger", "Geoff Cavender")
    parts.append(mcard(
        "m-frenger", "Semifinal · Frenger leads by 59.24 with one week to play", w, l,
        "Caleb Williams 35.04, DJ Moore 29.30, Kenneth Walker III 27.30, Ja'Marr Chase 25.60 and Tony Pollard 19.80 for Kent Frenger. Jordan Love 27.30, Ashton Jeanty 20.50 and Josh Jacobs 17.00 for Geoff Cavender, with Amon-Ra St. Brown at 4.90 and Carnell Tate at 3.60, and Mike Evans's 16.10 and Hunter Henry's 12.50 on his bench.",
        SCALE, key=True))
    parts.append(gil(
        "Kent Frenger, the third seed, leads Geoff Cavender, the second seed, 171.54 to 112.30. It was the high score of the week by 20.40 and outscored all eleven other teams. It is one of the best weeks of Frenger's career in this league, which goes back to 2009. Five of his starters scored 19 or more. Cavender's 112.30 outscored five teams. He left 20.10 behind. Frenger has won all three of their meetings, and this is Cavender's first game in the Winner's Bracket."))
    parts.append(boomer(
        "Last week I said Kent Frenger had a bench for a six-team league and a lineup that only lets him start nine. This week the nine were the right nine. A quarterback at 35. Two receivers at 29 and 25. Two running backs at 27 and 19. The defending champion spent fourteen weeks finishing third and then showed up to the semifinal like he had been saving it. Geoff Cavender is the second seed. He has the seventh-most points in the league, and he needs to win Week 16 by sixty."))
    parts.append(gil(
        "In fairness to Geoff Cavender, Amon-Ra St. Brown was projected for 15 and Carnell Tate for 15, and they scored 8.50 between them. In fairness again, he started the Jets defense for 10.00 with the Bears defense at 1.00 on his bench, after starting the wrong one of his two defenses in each of the last two weeks."))
    parts.append(boomer(
        "He got the defense right. I want to say that clearly, because I rode him for two weeks about it. He also had Mike Evans at 16.10 and Hunter Henry at 12.50 on the bench while Carnell Tate and Amon-Ra St. Brown started for 8.50 between them. Twenty points sitting down in a playoff game. Kent is still 39 ahead of Geoff's best lineup. But Geoff, you are down 59 and you have a week. Play the men who score. That is the entire plan."))

    # ---- 2. Lentz leads Reisert
    w, l = card_rows("Spencer Lentz", "Scott Reisert")
    parts.append(mcard(
        "m-lentz", "Semifinal · Lentz leads by 19.04 with one week to play", w, l,
        "Chuba Hubbard 27.50, Tee Higgins 18.60, Brock Bowers 18.50 and Matthew Stafford 15.00 for Spencer Lentz, with Bijan Robinson at 10.00 and Parker Washington at 5.80. Jahmyr Gibbs 32.70, Sean Tucker 21.30 and Cam Ward 18.76 for Scott Reisert, with Javonte Williams at 8.80, KC Concepcion at 4.60, Trey Smack at 4.00 and Ted Hurst III at 2.40.",
        SCALE))
    parts.append(gil(
        "Spencer Lentz, the first seed, leads Scott Reisert, the fourth seed, 132.40 to 113.36. Lentz's score was the third-best of the week and outscored nine teams. He left 4.30 behind. Reisert's 113.36 outscored six teams, and he left 2.40 behind, the least in the league this week. He has left 110.78 on his bench all season, the fewest of anyone. Reisert leads the lifetime series 5 and 4. They have never met in the Winner's Bracket."))
    parts.append(boomer(
        "Nineteen points. That is a lead. It is also one Jahmyr Gibbs touchdown and a field goal. The first seed signed Matthew Stafford this week and started him over C.J. Stroud, and Stafford gave him 15, and that was the right call, and I lost my own bet on Stroud because he never left the bench. Fine. But look at the rest. Bijan Robinson, ten. Parker Washington, 5.80. This team is carrying three quarterbacks into a semifinal and the best of the three scored fifteen. First place has the lead. First place does not have this game."))
    parts.append(gil(
        "In fairness to Scott Reisert, he got 21.30 from Sean Tucker, a running back he signed this week and put straight into his lineup, one week after Raheim Sanders did the same thing for him. His best possible lineup was 115.76. He scored 113.36 of it."))
    parts.append(boomer(
        "Scotty Reisert does this every week now. He finds a running back nobody had, starts him the same week, and gets twenty. And he squeezes that roster dry. 2.40 left behind. The man does not waste a point. What he does not have is receivers. KC Concepcion and Ted Hurst gave him seven points between them, and his kicker gave him four. He is nineteen back with Jahmyr Gibbs still to play another week. I picked against Spencer Lentz four weeks running before this one and was right once. I am going back to it. You will find it down the page."))

    GRADED = ([
        ("Balls Deep", "C.J. Stroud clears 15 for Spencer Lentz.", "WRONG",
         "He did not start. Lentz signed Matthew Stafford and played him instead, and Stafford scored 15.00 to Stroud's 8.90. I lost this one to a man who was not on the roster when I made it."),
        ("Simba St. Gibbs Lion Kings", "Scott Reisert scores 100 or more in Week 15.", "RIGHT",
         "113.36. Gibbs came back and scored 32.70. This is a different team than the one that got in by 0.84."),
        ("Hawk Tua Tagovailoa", "Jordan Love clears 18 for Geoff Cavender.", "RIGHT",
         "27.30, and Geoff started him. Three straight weeks over 27. "),
        ("Berlin Blitz", "Kent Frenger scores 115 or more in Week 15.", "RIGHT",
         "171.54. I asked for a big first week out of the champion. I should have asked for less. I think he heard me."),
        ("The Scranton Strangler", "Scott Howard scores 100 or more in Week 15.", "WRONG",
         "88.34. I bet on angry. I got tired."),
        ("An alBum Cover", "Brock Purdy starts for Adam Calvelage in Week 15.", "RIGHT",
         "Started, 26.58. Jayden Daniels scored 13.78 on the bench. Two weeks in a row he has had the right quarterback."),
        ("DA The Badenov's", "Josh Allen clears 20 for DA.", "RIGHT",
         "32.54. I said DA wanted the points title among the teams with no title to play for. He is running away with it."),
        ("Cosby Copperheads", "Doug Fields leaves under 20 on his bench in Week 15.", "WRONG",
         "29.90, the most in the league. I told him to pick the quarterback who was about to be good. He picked the other one again."),
        ("Holy Rollers", "Jameson Williams starts for Adam Hershberger in Week 15.", "WRONG",
         "On the bench, 10.80. Adam had bigger problems at quarterback."),
        ("One Under akaThe Mulligan", "Baker Mayfield starts for Casey Couture in Week 15.", "WRONG",
         "On the bench, 3.88. Fernando Mendoza started and scored 28.96. Casey was right and I was wrong, and I do not enjoy saying it."),
        ("BearDown", "Bryce Young clears 15 for Ryan Reed.", "RIGHT",
         "34.50, and Ryan started him. That is three straight weeks over 20, and I have been right on this man twice in a row."),
        ("Momma's Boys", "Mama Beth scores 90 or more in Week 15.", "WRONG",
         "85.96. Four points short with a quarterback who scored six. I had the right owner and the wrong Sunday for Patrick Mahomes."),
    ])
    CALLS = ([
        ("Simba St. Gibbs Lion Kings", "Scott Reisert outscores Spencer Lentz in Week 16.",
         "Not the round. The week. Scotty needs 19.05 more than first place to go through and I am not calling that. I am calling that he wins the back half, which makes five of the last six weeks I have bet against Spencer Lentz."),
        ("Balls Deep", "Chuba Hubbard clears 18 for Spencer Lentz.",
         "41.50 and 27.50 the last two weeks. Carolina is at Pittsburgh. If first place holds a nineteen point lead, this is the man holding it."),
        ("Berlin Blitz", "Kent Frenger scores 125 or more in Week 16.",
         "171.54 this week. All he needs is a full lineup. I think he scores 125 anyway, because the lineup that showed up this week is not a one-week lineup."),
        ("Hawk Tua Tagovailoa", "Jordan Love clears 20 for Geoff Cavender.",
         "27.76, 29.28 and 27.30 the last three. Green Bay is at Chicago on Christmas. Geoff is not coming back from 59. He can still have the best quarterback in the game."),
        ("DA The Badenov's", "DA scores 130 or more in Week 16.",
         "128.54 and 151.14 the last two weeks. Buffalo is at Denver on Friday. The best team in the wrong bracket has no reason to stop."),
        ("Cosby Copperheads", "Doug Fields scores 90 or more in Week 16.",
         "89.34 and 79.18 the last two weeks, last in the league both times. I am asking for 90. Start a quarterback, Doug. Either one. I no longer have a preference."),
        ("An alBum Cover", "CeeDee Lamb clears 12 for Adam Calvelage.",
         "3.10 this week on a projection of 18. Dallas is home to Jacksonville on Sunday night. A 31 point lead built on one receiver needs the other one."),
        ("The Scranton Strangler", "Scott Howard outscores Adam Calvelage in Week 16.",
         "He is 31 back for the round. One more good week is all I want out of a man who won six straight and got nothing for it."),
        ("One Under akaThe Mulligan", "Jordan Addison starts for Casey Couture in Week 16.",
         "20.10 on the bench this week. Minnesota is home to Washington on Saturday night. Casey, I got your quarterback wrong. Do not make me wrong about this one too."),
        ("Holy Rollers", "Adam Hershberger outscores Casey Couture in Week 16.",
         "He trails by 6.36 and he gave away a whole quarterback. Put anybody under center and this is a different game. I am betting he finds one."),
        ("BearDown", "Bryce Young clears 18 for Ryan Reed.",
         "20.20, 32.18 and 34.50. Carolina is at Pittsburgh. I raised the number this week because he walked right past the last one."),
        ("Momma's Boys", "Mama Beth scores 90 or more in Week 16.",
         "85.96 this week with 6.46 from her quarterback. I am on her side of the table again and I am not moving."),
    ])
    WB = {"Balls Deep", "Simba St. Gibbs Lion Kings", "Hawk Tua Tagovailoa", "Berlin Blitz"}
    WBO = {"Spencer Lentz", "Scott Reisert", "Geoff Cavender", "Kent Frenger"}
    # ---- WINNER'S BRACKET: ON THE RECORD
    parts.append('<h2 id="calls">Winner\'s Bracket · On The Record</h2>')
    parts.append(boomer(
        "Twelve calls came due across the league. Six right, six wrong. Season record 74 and 94. Four of them were on the playoff teams and I went three and one. None of them was on a matchup, because there was no matchup to win. In ink."))
    parts.append(graded_list([g for g in GRADED if g[0] in WB]))
    parts.append(gil(
        "Four new ones for Week 16, one per playoff team. The rounds finish this week, so calls on who outscores whom are back."))
    parts.append(calls_list([c for c in CALLS if c[0] in WB]))

    # ---- WINNER'S BRACKET: WEEK 16
    parts.append('<h2 id="next">Winner\'s Bracket · Week 16</h2>')
    parts.append(gil(
        "Week 16 finishes both semifinals. Kent Frenger takes a 59.24 lead over Geoff Cavender and Spencer Lentz takes a 19.04 lead over Scott Reisert. The two that come through play the final over Weeks 17 and 18. If a two-week matchup finishes tied, bench points decide it. The Texans and Eagles play Thursday night. Friday is Christmas, with the Packers at the Bears, the Bills at the Broncos, and the Rams at the Seahawks. The Bengals and Colts and the Commanders and Vikings play Saturday, and the Giants and Lions finish it Monday night."))
    parts.append(boomer(
        "One of these games is not close. Kent Frenger is going to the final unless he forgets to set a lineup. The other one is nineteen points with Jahmyr Gibbs on the wrong side of it, and Gibbs plays Monday night, so first place may have to sit and watch the last game of the week with its hands folded. Good. That is what a playoff is supposed to feel like."))

    # ---- HARDWARE
    parts.append('<h2 id="hardware">The Hardware</h2>')
    parts.append(gil(
        "One piece of hardware per owner per week. The trophies are for the week, so they go out even though the rounds are still open. Sit of the Week goes first to a benching that cost a game, and since no game is over, it goes by size this week. When an owner already holds one, the next name in line takes it."))
    parts.append(award(
        "good", "Owner of the Week", "Kent Frenger · Berlin Blitz",
        "171.54, the high score of the week by 20.40 and one of the best weeks of his career. He left 6.60 behind. Five starters scored 19 or more. He leads his semifinal by 59.24.",
        "Third Owner of the Week of his season and the first one I did not have to think about. Kent Frenger scored 120 and 116 the two weeks before this and I had him down as a man with too much bench. Then the playoffs started and he put 171 on the second seed. The champion does not get nervous in December. He gets his quarterback to score 35."))
    parts.append(award(
        "bad", "Worst Owner of the Week", "Doug Fields · Cosby Copperheads",
        "79.18, the low score of the week, outscored by all eleven teams for the second week in a row. He left 29.90 behind, the most in the league. Audric Estime's 20.30 sat behind Ladd McConkey's 2.80 and Kirk Cousins's 18.78 sat behind Joe Burrow's 16.18. He trails DA by 71.96.",
        "Third Worst Owner of his season and his second in a row. In Week 13 this man was Owner of the Week. Since then he has finished dead last in the league twice and started the wrong quarterback three straight times. He won this league two years ago. The trophy is real. I have started to wonder who was holding the phone."))
    parts.append(award(
        "good", "Start of the Week", "Adam Calvelage · Tetairoa McMillan, 35.60",
        "Projected for 13.04, so 22.56 over, the biggest gap of the week. DJ Moore's 29.30 for Kent Frenger was 17.73 over and Caleb Williams's 35.04 for Frenger was 17.31 over, and Frenger holds Owner of the Week.",
        "Second Start of the Week of his season. Adam Calvelage went 8 and 6, missed the playoffs by 90 points, and then got 35.60 out of a receiver in a Toilet Bowl game. That is this league's sense of humor. McMillan was 30% of his score, by points. Without him Adam is trailing Scott Howard, and nobody should be trailing Scott Howard this week."))
    parts.append(award(
        "bad", "Sit of the Week", "Casey Couture · Jordan Addison, 20.10 on the bench",
        "Emeka Egbuka started for 3.10, a swing of 17.00, in a game Casey leads by 6.36. Doug Fields's Audric Estime behind Ladd McConkey was 17.50 and the biggest of the week, and Fields holds Worst Owner.",
        "First Sit of the Week of his season, to go with three Worst Owners and a Waste. Casey should be up 23 on a man who did not play a quarterback. He is up six. Jordan Addison scored 20 on the bench one week after Baker Mayfield scored 31 there. The best spot on Casey's roster is the one that does not count."))
    parts.append(award(
        "bad", "Waste of the Week", "Geoff Cavender · 20.10 left behind",
        "Mike Evans 16.10 and Hunter Henry 12.50 on his bench while Carnell Tate and Amon-Ra St. Brown started for 8.50 between them, in the first week of a semifinal. Doug Fields left 29.90, Casey Couture 25.30 and Adam Calvelage 22.40, and each of them already holds a trophy this week.",
        "Second Waste of the Week of his season, and he saved it for his first playoff game. Geoff's best lineup scores 132.40. He is still down 39 with it. So I cannot say it changed anything. I can say that when you are the second seed, and the champion is across from you scoring 171, you would like to at least have used your whole team."))

    # ================= THE CONSOLATION BRACKET
    parts.append('<h2 id="toilet">The Toilet Bowl</h2>')
    parts.append(gil(
        "Eight teams, four games, two weeks each, same as the playoffs. Officially it is the consolation bracket. Around here it is the Toilet Bowl. It sorts out fifth place through twelfth."))
    parts.append(boomer(
        "This is where they put the third-best team in the league by points. He is in here with seven teams that did not make it. Nobody in this section can win anything. Three of them scored more than a team in the real bracket anyway."))

    # ---- 3. DA leads Fields
    w, l = card_rows("dennis couture", "Doug Fields")
    parts.append(mcard(
        "m-da", "Toilet Bowl · DA leads by 71.96, the biggest lead on the board", w, l,
        "Josh Allen 32.54, Christian McCaffrey 28.70, Khalil Shakir 25.50 and the Lions defense 19.00 for DA, with Kyle Pitts Sr.'s 14.70 on his bench behind Dalton Kincaid's 1.10. DeVonta Smith 18.90 and Joe Burrow 16.18 for Doug Fields, with Drake London at zero and Ladd McConkey at 2.80, and Audric Estime's 20.30 and Kirk Cousins's 18.78 on his bench.",
        SCALE))
    parts.append(gil(
        "DA leads Doug Fields 151.14 to 79.18. DA's score was the second-best of the week and outscored ten teams, including three of the four in the Winner's Bracket. He finished the regular season 7 and 7 with the third-most points in the league. Doug Fields had the low score of the week for the second week in a row and was outscored by all eleven teams both times. He left 29.90 behind, the most in the league this week. DA leads the lifetime series 8 and 4."))
    parts.append(boomer(
        "151.14. In the Toilet Bowl. Third in the league in points, 7 and 7. He picked up the Lions defense and it gave him 19. He has Josh Allen at 32 and Christian McCaffrey at 28. He outscored the first seed, the second seed and the fourth seed this week, and all it moved him toward is fifth place. DA, I have looked at this from every side. You built a semifinal team and parked it in the wrong lot."))
    parts.append(gil(
        "In fairness to Doug Fields, Drake London was projected for 13 and scored zero, and he started the Browns defense for 5.00 with the Bengals defense at minus 8.00 on his bench. That one he got right."))
    parts.append(boomer(
        "Now the quarterbacks. Doug has two, Joe Burrow and Kirk Cousins. In Week 13 he started Burrow, and Cousins outscored him from the bench, 25.68 to 13.24. In Week 14 he switched to Cousins. Burrow outscored him from the bench, 14.68 to 4.54. This week he went back to Burrow. Cousins outscored him from the bench, 18.78 to 16.18. Three weeks, two quarterbacks, wrong every time. He missed by 12.44, then 10.14, then 2.60. The misses are getting smaller, Gil. That is the only progress I can report. Doug, next week, pick one, and then start the other one."))

    # ---- 4. Calvelage leads Howard
    w, l = card_rows("Adam Calvelage", "Scott Howard")
    parts.append(mcard(
        "m-calvelage", "Toilet Bowl · Calvelage leads by 30.94 behind a receiver who scored 35.60", w, l,
        "Tetairoa McMillan 35.60, Brock Purdy 26.58 and Jonah Coleman 16.20 for Adam Calvelage, with CeeDee Lamb at 3.10, Spencer Shrader at 2.00 and Jacory Croskey-Merritt at 1.40. Dak Prescott 28.04 and James Cook III 14.50 for Scott Howard, with Jordan Mason at 3.30 and Jalen Coker at 3.30, and Braelon Allen's 19.10 on his bench.",
        SCALE))
    parts.append(gil(
        "Adam Calvelage leads Scott Howard 119.28 to 88.34. These are the two 8 and 6 teams that missed the playoffs on season points. Tetairoa McMillan scored 35.60 on a projection of 13.04, the best start anyone made this week. Calvelage left 22.40 behind. Howard's 88.34 outscored three teams, and he left 15.80 behind after leaving nothing a week ago. The lifetime series is 3 and 3."))
    parts.append(boomer(
        "Last week these two were fighting for the last playoff spot and neither one got it. Now they are playing each other in the Toilet Bowl, which is the league's way of making them look at it. Calvelage got 35.60 from Tetairoa McMillan and three other starters gave him 6.50 combined. CeeDee Lamb, 3.10. A kicker at two with Brandon Aubrey sitting behind him at six. He leads by 31 and it is the least convincing 31 on the page."))
    parts.append(gil(
        "In fairness to Scott Howard, Dak Prescott gave him 28.04 and his six-game winning streak cannot end this week, because nothing ends this week."))
    parts.append(boomer(
        "Last week Scott Howard set a perfect lineup. Nothing left behind. I gave him a trophy for it. This week he started Jordan Mason for 3.30 with Braelon Allen scoring 19.10 on the bench. One week. The perfect lineup lasted one week. I bet he would be too angry to let up and he scored 88. Scott, I was wrong about you. You are not angry. You are tired, and I do not blame you."))

    # ---- 5. Reed leads Mama Beth
    w, l = card_rows("Ryan Reed", "Beth Couture")
    parts.append(mcard(
        "m-reed", "Toilet Bowl · Reed leads by 28.54 with Bryce Young at 34.50", w, l,
        "Bryce Young 34.50, Cam Skattebo 21.70 and Harold Fannin Jr. 17.90 for Ryan Reed, with Breece Hall at 5.40 and Jaylen Warren at 3.90, and Bo Nix's 24.04 on his bench. Luther Burden III 18.20, Justin Jefferson 15.40 and Tommy Tremble 14.00 for Mama Beth, with Patrick Mahomes at 6.46.",
        SCALE))
    parts.append(gil(
        "Ryan Reed leads Mama Beth 114.50 to 85.96. Reed's score was the fifth-best of the week and outscored seven teams. Bryce Young has scored 20.20, 32.18 and 34.50 in his last three games. Mama Beth left 4.10 behind, the second-cleanest lineup in the league this week. She signed Tommy Tremble and he started and scored 14.00. Patrick Mahomes was projected for 19 and scored 6.46. The lifetime series is 2 and 2."))
    parts.append(boomer(
        "Ryan Reed lost his last six games of the regular season and then put up 114.50 the minute it stopped counting. He has two quarterbacks and they scored 58.54 between them this week. He can only play one. Bo Nix scored 24 on the bench and it was still the right call, which is a sentence I have not been able to say about Ryan Reed since September. And Mama Beth did everything right again. Found a tight end, started him, got 14. Left four points behind. Her quarterback scored six. That one is not on her."))

    # ---- 6. Casey leads Hershberger
    w, l = card_rows("Casey Couture", "Adam Hershberger")
    parts.append(mcard(
        "m-casey", "Toilet Bowl · Casey leads by 6.36 over a lineup with no quarterback in it", w, l,
        "Fernando Mendoza 28.96, Chris Olave 21.90 and D'Andre Swift 14.50 for Casey Couture, with Jonathan Taylor at 7.10, Emeka Egbuka at 3.10 and Jordan Addison's 20.10 on his bench. Blake Corum 25.40 and Malik Nabers 18.40 for Adam Hershberger, with Trevor Lawrence at zero, and Rome Odunze's 15.70 and Jameson Williams's 10.80 on his bench.",
        SCALE))
    parts.append(gil(
        "Casey Couture leads Adam Hershberger 93.86 to 87.50, the closest game on the board. Trevor Lawrence did not play and was in Hershberger's lineup at quarterback for zero. Hershberger had no other quarterback on his roster. Casey left 25.30 behind and Hershberger 16.40. Casey leads the lifetime series 7 and 5."))
    parts.append(boomer(
        "Adam Hershberger played a playoff week, Toilet Bowl or not, with nobody at quarterback. Trevor Lawrence was projected for zero. Zero, Gil. The projection knew. And there was not a second quarterback anywhere on that roster. He had three tight ends. He had five receivers. He trails by 6.36. Nearly any quarterback who played this week puts him in front. And he left Rome Odunze's 15.70 on the bench behind Matthew Golden's 6.40 while he was at it."))
    parts.append(gil(
        "In fairness to Adam Hershberger, Blake Corum gave him 25.40 and Malik Nabers 18.40, and he has a week to make up 6.36. In fairness to Casey Couture, he started Fernando Mendoza over Baker Mayfield this week, the reverse of what Boomer called for, and Mendoza scored 28.96 to Mayfield's 3.88."))
    parts.append(boomer(
        "Casey got the quarterback right and I got it wrong. Last week Mayfield scored 31 on his bench and I told him to play the man. He ignored me and it was a 25 point swing. Then he started Emeka Egbuka for 3.10 with Jordan Addison scoring 20.10 one seat over, because Casey cannot have a whole good week. He leads a man with no quarterback by six. That is the most Casey Couture lead there has ever been."))

    # ---- TOILET BOWL: ON THE RECORD
    parts.append('<h2 id="toilet-calls">Toilet Bowl · On The Record</h2>')
    parts.append(boomer(
        "Eight of my twelve calls were down here. Three right, five wrong. The Toilet Bowl is where my record goes to die too."))
    parts.append(graded_list([g for g in GRADED if g[0] not in WB]))
    parts.append(gil(
        "Eight new ones for Week 16, one per team."))
    parts.append(calls_list([c for c in CALLS if c[0] not in WB]))

    # ---- TOILET BOWL: WEEK 16
    parts.append('<h2 id="toilet-next">Toilet Bowl · Week 16</h2>')
    parts.append(gil(
        "One week to play in all four. DA leads Doug Fields by 71.96, Adam Calvelage leads Scott Howard by 30.94, Ryan Reed leads Mama Beth by 28.54, and Casey Couture leads Adam Hershberger by 6.36."))
    parts.append(boomer(
        "Three of these are not close. The fourth is a man with no quarterback down six, and that is the one I will be watching. See you at the final whistle."))

    # ---- LEDGER
    parts.append('<h2 id="ledger">The Bench Ledger</h2>')
    parts.append(boomer(
        "All twelve of you, every week, and now the playoffs count too. Adam Hershberger added 16.40 and is the first man in the league over 300, at 302.50. Scott Howard is second at 298.70, 3.80 behind. They are in separate Toilet Bowl games and I am more interested in this race than either of those. Ryan Reed is third at 229.36. Scott Reisert has the cleanest bench in the league at 110.78 and DA is next at 125.00."))
    _rows = ledger_rows_open()
    parts.append(gil("The Winner's Bracket."))
    parts.append(ledger([r for r in _rows if r[0] in WBO], 15))
    parts.append(gil("The Toilet Bowl."))
    parts.append(ledger([r for r in _rows if r[0] not in WBO], 15, season_note=(
        "Season totals come from the season ledger through Week 15. No bench has cost anybody a game this week, because the rounds are two weeks long and still open. Adam Hershberger leads at 302.50, Scott Howard is second at 298.70, Ryan Reed third at 229.36. Scott Reisert has left the fewest, 110.78.")))
    parts.append(gil(
        "Two benches are bigger than the margin in their game. Adam Hershberger left 16.40 and trails by 6.36. Casey Couture left 25.30 and leads by 6.36. Doug Fields left the most, 29.90, and trails by 71.96."))
    parts.append(boomer(
        "Hershberger and Casey are playing each other, they left 41.70 on their benches between them, and the game is 6.36 apart. If that one finishes inside what either of them left sitting this week, I will read both benches out loud."))

    # ---- WIRE
    parts.append('<h2 id="wire">The Waiver Wire</h2>')
    parts.append(gil(
        "<strong>Best move that made a lineup:</strong> Scott Reisert signing Sean Tucker, who started and scored 21.30. DA's Lions defense started for 19.00, Spencer Lentz's Matthew Stafford started for 15.00, Mama Beth's Tommy Tremble started for 14.00, and Adam Calvelage's Packers defense started for 10.00."))
    parts.append(gil(
        "<strong>A move that went backwards:</strong> Kent Frenger released Justice Hill, who scored 10.00, for Emmett Johnson, who scored 1.90 on his bench. Geoff Cavender released the Jaguars defense, which scored 13.00, and started the Jets defense, which scored 10.00."))
    parts.append(boomer(
        "Mama Beth made four moves this week at 2 and 12. Four. She signed a tight end and a kicker and a running back and all three of them scored, and the tight end and the kicker started. There are men in the Winner's Bracket who did less. And Kent Frenger made the worst move of the week and scored 171. When you are scoring 171 you can release whoever you like."))
    parts.append(gil(
        "Eighteen moves went through, three more than last week."))
    _wb = sum(1 for m in FACTS["moves"] if m["owner"] in WBO)
    parts.append(gil(
        f"By bracket: the four Winner's Bracket teams made {_wb} of the {len(FACTS['moves'])} moves and the eight Toilet Bowl teams made {len(FACTS['moves']) - _wb}."))

    return "".join(parts)


if __name__ == "__main__":
    body = build()
    doc = booth.page(
        "dlffl", 15, HEADLINE, DEK, body, META, "dlffl-week-15.png", nav=NAV,
        published="2026-12-22T12:00:00-05:00",
    )
    booth.sweep(doc)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs", "dlffl", "week-15.html")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(doc)
    print("wrote", out, len(doc), "bytes")
