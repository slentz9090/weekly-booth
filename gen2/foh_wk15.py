"""Friends of Herb, Week 15, the semifinals. Editorial.

PLAYOFF EDITION (Spencer, 2026-12-22: "It's the playoffs, so note the differences. Put the winners
bracket and consolation bracket into separate sections this week."). Playoff rounds in this league
are one week, so the semifinals are final: the Scoreboard is split into The Winner's Bracket and The
Consolation Bracket. Billy Norton had the Toilet Bowl bye.

Boomer runs SCORCHING (standing). Gil is the straight man. Nobody is safe, Spencer gets no alibis and
never gloats, clean language on the page. THE RACE ended with the playoff cut. No podium count for
Spencer on the page (seven or eight is an open question for him). The copy never says or implies who
writes the Booth. Nothing here repeats a joke from the Dewart Lake page.

Verified against foh_wk15_facts.json (tier on every matchup), foh_season.json through Week 15,
foh_history.json and gen2/data with Weeks 1 to 14 appended.
"""
import os

import booth
from booth import award, boomer, byecard, calls_list, esc, gil, graded_list, halftime_tiles, jump, ledger, mcard
from compute import by_owner, ledger_rows, load

FACTS = load("foh_wk15_facts.json")
SEASON = load("foh_season.json")
T = by_owner(FACTS)
SCALE = max(t["score"] + t["left"] for t in FACTS["perTeam"])

OWNER_OF_WEEK = "Owner of the Week · Eric Olson, 133.14"
WORST_OWNER = "Worst Owner · Aron Rogers, 83.90"

NAV = (
    '<nav class="nav" aria-label="Sections"><ul>'
    "<li><a href=\"#final\">The Final</a></li>"
    "<li><a href=\"#winners\">The Winner's Bracket</a></li>"
    "<li><a href=\"#hardware\">The Hardware</a></li>"
    "<li><a href=\"#toilet\">The Toilet Bowl</a></li>"
    "<li><a href=\"#freiermuth\">The Freiermuth Rule</a></li>"
    "<li><a href=\"#ledger\">The Bench Ledger</a></li>"
    "<li><a href=\"#wire\">The Waiver Wire</a></li>"
    '</ul></nav>'
)

HEADLINE = "Lentz Has Finished Second Four Times And Never Won. Olson Last Won In 2005. One Drought Ends Monday Night."
DEK = (
    "Spencer Lentz, the first seed, plays Eric Olson, the third seed, for the Friends of Herb title in Week 16. Lentz has eight top-three finishes and no titles. Olson won in 2005, lost the 2014 final and was away for eleven seasons. Lentz leads the series 4 and 3, and they have never played with the title on it. In the semifinals Olson beat second seed Aron Rogers by 49.24 and Lentz beat Michael Smith by 46.62. In the Toilet Bowl, for the second straight week, Matt Davis started a player who did not play. Boomer went 6 and 5."
)
META = (
    "Gil and Boomer set up the Friends of Herb final: Spencer Lentz, eight top-three finishes and no titles, against Eric Olson, the 2005 champion back after eleven seasons away. Tale of the tape, the semifinals, and the Toilet Bowl."
)


def tape(caption, head, rows, note=None):
    th = "".join(f'<th scope="col">{esc(h)}</th>' for h in head)
    trs = "".join(
        f'<tr><th scope="row">{esc(r[0])}</th>' + "".join(f"<td>{esc(c)}</td>" for c in r[1:]) + "</tr>"
        for r in rows)
    extra = f'<p class="mc-note">{note}</p>' if note else ""
    return (f'<table class="tape"><caption>{esc(caption)}</caption><thead><tr>{th}</tr></thead>'
            f"<tbody>{trs}</tbody></table>{extra}")


TAPE_CSS = (
    "<style>.tape{width:100%;border-collapse:collapse;margin:0 0 14px;font-size:15px}"
    ".tape caption{text-align:left;font-weight:700;padding:0 0 6px}"
    ".tape th,.tape td{padding:7px 8px 7px 0;border-bottom:1px solid var(--hair);text-align:left;vertical-align:top}"
    ".tape thead th{font-size:12px;text-transform:uppercase;letter-spacing:.04em}"
    ".tape td{width:34%}.tape tbody th{font-weight:600}"
    "@media (max-width:380px){.tape{font-size:13.5px}}</style>"
)


def card_rows(win_owner, lose_owner):
    w, l = T[win_owner], T[lose_owner]
    return (
        {"team": w["name"], "owner": SEASON["owners"][win_owner]["display"], "score": w["score"], "left": w["left"]},
        {"team": l["name"], "owner": SEASON["owners"][lose_owner]["display"], "score": l["score"], "left": l["left"]},
    )


def build():
    parts = []
    teams = [(t["name"], SEASON["owners"][t["owner"]]["display"]) for t in FACTS["perTeam"]]
    parts.append(jump(teams))

    parts.append('<h2 id="board">The Scoreboard</h2>')
    parts.append(gil(
        "This is the playoff edition. The four playoff teams are in The Winner's Bracket, where a loss ends the title run. The other seven are in The Toilet Bowl, which plays for fifth place down to eleventh, and they get their own section. Playoff games do not change anybody's regular season record."))
    parts.append(boomer(
        "Two games that mattered and three that were played out of politeness. I am covering all five. Some of the best scores of the week came from the politeness."))

    # ================= THE FINAL: TALE OF THE TAPE
    parts.append(TAPE_CSS)
    parts.append('<h2 id="final">The Final · Tale Of The Tape</h2>')
    parts.append(gil(
        "Spencer Lentz, the first seed at 10 and 3, plays Eric Olson, the third seed at 9 and 4, for the Friends of Herb title. It is one game, in Week 16, and it ends Monday night with the Giants at the Lions. A tie stands in this league."))
    parts.append(boomer(
        "One of these men has finished in the top three of this league eight times and has never won it. The other one won it in 2005, lost a final in 2014 with 79.40, and was not seen again for eleven seasons. One of those waits ends this weekend. The other man carries his into next year."))
    parts.append(halftime_tiles([
        ("0 for 8", "Lentz titles in eight top-three finishes"),
        ("2005", "Olson's one title, twenty-one years ago"),
        ("4 and 3", "Lentz leads the series since 2011"),
        ("26.32", "average margin of their six one-week games"),
    ]))
    parts.append(tape(
        "The record",
        ["", "Lentz", "Olson"],
        [
            ("Titles", "0", "1 (2005)"),
            ("Runner-up", "4 (2009, 2010, 2012, 2022)", "1 (2014)"),
            ("Third place", "4 (2006, 2011, 2013, 2023)", "None on record"),
            ("Winner's bracket since 2011", "7 and 11", "2 and 3"),
            ("Title games since 2011", "0 and 2", "0 and 1"),
            ("This season", "10 and 3, first seed", "9 and 4, third seed"),
            ("Regular season points", "1,681.28", "1,516.64"),
            ("Semifinal", "145.06, won by 46.62", "133.14, won by 49.24"),
        ],
        "Titles and finishes cover both eras of the league. Weekly scores begin in 2011, so playoff records start there. Third place is not on record for 2004 or 2010."))
    parts.append(gil(
        "Lentz was the runner-up in 2009, 2010, 2012 and 2022, and finished third in 2006, 2011, 2013 and 2023. He is 7 and 11 in the winner's bracket since 2011. He lost the 2012 final to Bob Dorsch by 9.56 and the 2022 final to Billy Norton, 114.62 to 56.40. Last year he lost a semifinal to Dorsch by 1.68."))
    parts.append(boomer(
        "Eight times on the podium and never on the top step. Four seconds. Four thirds. Seven and eleven in the playoffs. I looked up the two finals. He lost one by nine and a half. In the other one he scored 56.40. In a final. Billy Norton doubled him. And here is my favorite. His two lowest scores since 2011 are 50.60 and 56.40, and both of them came in Week 16. This final is in Week 16."))
    parts.append(gil(
        "Olson won the league in 2005 as the Blind Squirrels. Since 2011 he is 2 and 3 in the winner's bracket. He lost a two-week semifinal to Dorsch by 4.93 in 2011 and the 2014 final to Norton, 96.98 to 79.40. He has no season on record from 2015 through 2025. He came back this year, went 9 and 4, and beat the second seed by 49.24."))
    parts.append(boomer(
        "Twenty-one years since the trophy. He scored 79.40 in a final and nobody saw him for eleven seasons. I have had grudges shorter than that. Now he walks back in, takes the third seed, and is one win from doing it again. And the man across from him was here for every one of those eleven years and has nothing to show for them."))
    parts.append(gil(
        "They have played seven times since 2011 and Lentz leads 4 and 3. The regular season is 3 and 3. The seventh game was the 2011 third place game, played over two weeks, which Lentz won 279.11 to 199.57. They have never played with the title on it. Their six one-week games were decided by an average of 26.32. Lentz won in Week 4 this year, 144.50 to 87.02, the biggest margin of the six and Olson's lowest score of the season."))
    parts.append(boomer(
        "They have met in the playoffs once. For third place. Fifteen years ago. Two men who go back to the CBS days of this league and have never played each other for anything that mattered. And in Week 4 Lentz beat him by 57. Remember that number. I am about to ignore it."))
    parts.append(tape(
        "Position by position, from the lineups that won the semifinals",
        ["", "Lentz", "Olson"],
        [
            ("Quarterback", "Cam Ward 22.76", "Josh Allen 40.54"),
            ("Running backs", "Chuba Hubbard 26.50, Kenneth Walker III 26.30", "Ashton Jeanty 20.50, Bhayshul Tuten 13.40"),
            ("Receivers", "Tee Higgins 19.60, Nico Collins 6.20", "Christian Watson 14.60, Emeka Egbuka 3.10"),
            ("Tight end", "Harold Fannin Jr. 16.90", "Trey McBride 10.10"),
            ("Flex", "Javonte Williams 8.80", "Travis Etienne Jr. 12.90"),
            ("Kicker", "Ka'imi Fairbairn 6.00", "Cam Little 12.00"),
            ("Defense", "Commanders 12.00", "Chiefs 6.00"),
            ("Total", "145.06", "133.14"),
        ]))
    parts.append(gil(
        "From the lineups that won the semifinals, Lentz had the better of it at running back, 52.80 to 33.90, at receiver, 25.80 to 17.70, at tight end and on defense. Olson had it at quarterback, 40.54 to 22.76, in the flex and at kicker. Lentz has topped 140 in six of his fourteen games this season. Olson has done it three times. Aron Rogers plays Michael Smith for third place."))
    parts.append(boomer(
        "On paper it is Lentz. More points, the better record, four positions to three, and he already beat this man by 57. I am taking Olson. It is in ink, further down this page. Josh Allen has scored 83.68 in two weeks and he plays Friday in Denver. One player can win a one-game final, and Eric has that player. And I have seen what the other man does when there is a trophy in the room. 56.40."))

    # ================= THE WINNERS BRACKET
    parts.append("<h2 id=\"winners\">The Winner's Bracket</h2>")
    parts.append(gil(
        "Two semifinals, one week each. The winners play for the title in Week 16. The losers play for third."))

    # ---- 1. Olson over Rogers
    w, l = card_rows("Eric Olson", "Aron Rogers")
    parts.append(mcard(
        "m-olson", "Semifinal · Olson by 49.24 over the second seed, and into the final", w, l,
        "Josh Allen 40.54, Ashton Jeanty 20.50 and Christian Watson 14.60 for Eric Olson, with Emeka Egbuka at 3.10. Tony Pollard 18.80 and Anthony Richardson Sr. 16.40 for Aron Rogers, with Amon-Ra St. Brown at 4.90, CeeDee Lamb at 3.10 and Jacory Croskey-Merritt at 1.40, and Pat Bryant's 17.90 and George Pickens's 11.50 on his bench.",
        SCALE, key=True))
    parts.append(gil(
        "Eric Olson, the third seed, beats Aron Rogers, the second seed, 133.14 to 83.90. Olson is in the final. He won this league in 2005, last played in it in 2014, and came back this season. Josh Allen scored 40.54, his second straight game over 40. Aron Rogers's 83.90 was the lowest score in the league this week and was outscored by all nine other teams that played. He left 25.30 behind. Olson now leads the lifetime series 2 and 1."))
    parts.append(boomer(
        "The second seed. Nine and four. And in the one game the whole year was pointed at, Aron Rogers scored 83.90, which was lower than Michael Turner's 86.98, and Turner had two zeros in his lineup. Amon-Ra St. Brown and CeeDee Lamb, two of the best receivers alive, gave him eight points between them. His second running back gave him 1.40. Three starters, 9.40. Josh Allen scored more than four times that by himself, on the other side."))
    parts.append(gil(
        "In fairness to Aron Rogers, St. Brown and Lamb were projected for 32 between them, and his best possible lineup scored 109.20, which still loses by 23.94. He also signed Anthony Richardson this week and started him over Jared Goff, and Richardson outscored Goff 16.40 to 6.58."))
    parts.append(boomer(
        "The quarterback call was good and it got him ten points in a game he lost by 49. And Eric Olson. Eleven seasons away. Comes back, takes the third seed, draws the second, and wins by seven touchdowns because Josh Allen has scored 83.68 in two weeks. Eric has been telling people all season that his computer sets his lineup. Fine. The computer started Emeka Egbuka for 3.10. It is in the final anyway."))

    # ---- 2. Lentz over Smith
    w, l = card_rows("Spencer Lentz", "Michael Smith")
    parts.append(mcard(
        "m-lentz", "Semifinal · Lentz by 46.62 with the high score of the week, and into the final", w, l,
        "Chuba Hubbard 26.50, Kenneth Walker III 26.30, Cam Ward 22.76, Tee Higgins 19.60 and Harold Fannin Jr. 16.90 for Spencer Lentz, with Javonte Williams at 8.80, Nico Collins at 6.20 and Sean Tucker's 21.30 on his bench. Dak Prescott 28.04 and Mike Evans 15.10 for Michael Smith, with Jonathan Taylor at 7.10 and Deebo Samuel Sr. at 7.50, and Fernando Mendoza's 31.96 and Khalil Shakir's 24.50 on his bench.",
        SCALE))
    parts.append(gil(
        "Spencer Lentz, the first seed, beats Michael Smith, the fourth seed, 145.06 to 98.44. It was the high score of the week and outscored all nine other teams that played. Lentz left 12.50 behind. Smith left 20.92 behind, and his best possible lineup, 119.36, loses by 25.70. It was their first meeting in the Winner's Bracket. Lentz leads the lifetime series 13 and 12, and Smith had won both regular season meetings this year."))
    parts.append(boomer(
        "I picked Michael Smith. I said he beat this team twice already and a third time was just manners. He lost by 46. So let me find something else to say about the first seed. He signed Sean Tucker this week. Tucker scored 21.30. On the bench. Behind Javonte Williams, who scored 8.80. He went out, found the right running back, brought him home, and sat him down in front of the television. He is second on the bench ledger and first in the standings, and I have stopped trying to explain it."))
    parts.append(gil(
        "In fairness to Michael Smith, he came into the playoffs seventh in the league in points and got there by wasting less than anyone. This week he left Khalil Shakir's 24.50 behind Deebo Samuel's 7.50 and Fernando Mendoza's 31.96 behind Dak Prescott's 28.04."))
    parts.append(boomer(
        "The cleanest bench in the league all year. That was the whole case for Michael Smith. He does not have many points, he uses every one. And in the semifinal he left 20.92 on the bench, with a quarterback at 31.96 watching. It would not have saved him. But the one thing he was better at than everybody, he stopped doing on the one day it was his only chance."))

    GRADED = ([
        ("Midget Grinders", "Michael Smith beats Spencer Lentz.", "WRONG",
         "Lost by 46.62. I said a third time was just manners. He left his manners on the bench with Khalil Shakir."),
        ("Balls Deep", "Chuba Hubbard clears 18 for Spencer Lentz.", "RIGHT",
         "26.50. The safest call on the board."),
        ("Kim Jong Un Pleasure Squad", "Aron Rogers beats Eric Olson.", "WRONG",
         "Lost by 49.24 with the lowest score in the league. I picked the second seed in a semifinal and it was the worst call I made all year."),
        ("Colorado Narcoleptic Kestrels", "Josh Allen clears 22 for Eric Olson.", "RIGHT",
         "40.54. I asked for 22. He has cleared 40 twice in a row."),
        ("Dallas Dawgs", "Matt Davis beats Rahul Pahuja.", "WRONG",
         "Lost by 8.12 with 8.50 on his bench and a zero in his lineup. He had it and he handed it back."),
        ("Pack Up", "Bryce Young starts for Rahul Pahuja in Week 15.", "RIGHT",
         "Started, 39.50. C.J. Stroud scored 10.90 on the bench. Rahul has the quarterback figured out one month too late."),
        ("WPB Steel City", "Bob Dorsch beats Aaron Jezioro.", "RIGHT",
         "By 10.12 with a perfect lineup. The champion still knows how to fill out a card."),
        ("| croup", "Brock Purdy clears 18 for Aaron Jezioro.", "RIGHT",
         "29.58. The quarterback was fine. It was the three men behind the three men he started."),
        ("Napoleon's Army", "Michael Turner beats Ryan Kelly.", "WRONG",
         "Lost by 37.56 with two zeros in the lineup. I do not know why I made this call and I have read it back four times."),
        ("Old Man Smashers", "Ryan Kelly scores 90 or more in Week 15.", "RIGHT",
         "124.54. I asked for 90 and he cleared it by 34.54. Caleb Williams scored 35.04. He beat my number with one man."),
        ("I Loved You Tom Brady", "Ladd McConkey starts for Billy Norton on the bye.", "WRONG",
         "Benched, 2.80. Billy had it right."),
    ])
    CALLS = ([
        ("Colorado Narcoleptic Kestrels", "Eric Olson beats Spencer Lentz for the title.",
         "I picked against the first seed last week and lost by 46. I am doing it again. Josh Allen has scored 83.68 in two weeks and Buffalo plays Friday in Denver. One player can win a one-week final, and Eric has the one."),
        ("Balls Deep", "Kenneth Walker III clears 18 for Spencer Lentz.",
         "26.30 this week. Kansas City is home to San Francisco. If I am wrong about the final, he is why."),
        ("Kim Jong Un Pleasure Squad", "Aron Rogers beats Michael Smith for third place.",
         "He leads the series 11 and 7 and won 110.14 to 89.10 in Week 8. Amon-Ra St. Brown and CeeDee Lamb are not scoring eight between them twice."),
        ("Midget Grinders", "Khalil Shakir starts for Michael Smith in Week 16.",
         "24.50 on the bench in a semifinal. Buffalo is in Denver on Friday. Michael, you made the playoffs by using everything you had. Go back to that."),
        ("Pack Up", "Rahul Pahuja beats Bob Dorsch.",
         "147.56 and 143.00 the last two weeks. The hottest team in the league is in the Toilet Bowl and I am riding it to fifth place."),
        ("WPB Steel City", "Bob Dorsch leaves under 10 on his bench in Week 16.",
         "Zero this week. He is the defending champion, he is playing for fifth, and he still set a perfect lineup. I am betting he does it again."),
        ("Dallas Dawgs", "Matt Davis beats Ryan Kelly.",
         "134.88 with a zero in the lineup. All I am asking is nine men who are playing football that day. He has not managed it in two weeks."),
        ("Old Man Smashers", "Caleb Williams clears 20 for Ryan Kelly.",
         "35.04 this week and 20 or more in four straight. Chicago is home to Green Bay on Christmas. The one thing a 3 and 9 team got right is the quarterback."),
        ("| croup", "Brock Bowers starts for Aaron Jezioro in Week 16.",
         "17.50 on the bench behind 1.10. The Raiders are home to Tennessee. This is the easiest call on the board and I have lost easier."),
        ("I Loved You Tom Brady", "Billy Norton beats Aaron Jezioro.",
         "121.98 on the bye and he out-thought me doing it. Billy gets my last pick of his season."),
        ("Napoleon's Army", "Michael Turner scores 90 or more on the bye.",
         "86.98 with two zeros in the lineup. He has the last bye of the year. All I want is a lineup of players who are playing."),
    ])
    WB = {"Balls Deep", "Midget Grinders", "Kim Jong Un Pleasure Squad", "Colorado Narcoleptic Kestrels"}
    WBO = {"Spencer Lentz", "Michael Smith", "Aron Rogers", "Eric Olson"}
    # ---- WINNER'S BRACKET: ON THE RECORD
    parts.append('<h2 id="calls">Winner\'s Bracket · On The Record</h2>')
    parts.append(boomer(
        "Eleven calls came due across the league. Six right, five wrong. Season record 76 and 77. Four were on the playoff teams and I split them, two and two. I picked both semifinals and lost both, by a combined 95.86. In ink."))
    parts.append(graded_list([g for g in GRADED if g[0] in WB]))
    parts.append(gil(
        "Four new ones for Week 16, the last week of the season. The Texans and Eagles play Thursday night. Friday is Christmas, with the Packers at the Bears, the Bills at the Broncos, and the Rams at the Seahawks. The Bengals and Colts and the Commanders and Vikings play Saturday, and the Giants and Lions finish it Monday night."))
    parts.append(calls_list([c for c in CALLS if c[0] in WB]))

    # ---- HARDWARE
    parts.append('<h2 id="hardware">The Hardware</h2>')
    parts.append(gil(
        "One piece of hardware per owner per week. Sit of the Week goes first to a benching that cost a game, then by size. When an owner already holds one, the next name in line takes it."))
    parts.append(award(
        "good", "Owner of the Week", "Eric Olson · Colorado Narcoleptic Kestrels",
        "133.14 and a 49.24 win over the second seed in a semifinal, with 5.80 left behind. He is in the final in his first season in this league since 2014.",
        "Second Owner of the Week of his season. He was gone for eleven seasons. He came back and is now one game from a title, twenty-one years after his last one, and for most of that time he was not even in the league. I have been making fun of his computer all season. The computer is in the final. I am in a booth."))
    parts.append(award(
        "bad", "Worst Owner of the Week", "Aron Rogers · Kim Jong Un Pleasure Squad",
        "83.90, the lowest score in the league this week, in a semifinal, as the second seed. He left 25.30 behind, with Pat Bryant's 17.90 on his bench behind CeeDee Lamb's 3.10.",
        "First Worst Owner of his season, in the one week that could end it. Three Owner of the Week trophies this year. One of the cleanest benches in the league. Fourteen weeks of being the sharpest operator in this group, and then the semifinal comes and he scores 83. Aron, this is not the worst lineup anybody set this week. It is just the one that will be remembered."))
    parts.append(award(
        "good", "Start of the Week", "Matt Davis · Tetairoa McMillan, 36.60",
        "Projected for 12.84, so 23.76 over, the biggest gap of the week. Bryce Young's 39.50 for Rahul Pahuja was 18.79 over, and Josh Allen's 40.54 for Eric Olson was 15.64 over.",
        "Second Start of the Week of his season. Matt Davis made the best start in the league and the worst start in the league in the same lineup, two spots apart. McMillan at 36.60. Judkins at zero. He is the only man who could win this trophy and deserve the one next to it."))
    parts.append(award(
        "bad", "Sit of the Week", "Aaron Jezioro · Brock Bowers, 17.50 on the bench",
        "Dalton Kincaid started for 1.10, a swing of 16.40 in a game he lost by 10.12. Michael Smith's Khalil Shakir behind Deebo Samuel Sr. was 17.00, and Smith's best lineup still loses.",
        "Third Sit of the Week of his season. He sat Brock Bowers for a tight end who scored 1.10. I could stop there. I will not. This is the same roster that left 54.36 behind in Week 13 with Brock Purdy on the bench. Aaron keeps finding a new Brock to sit down. If he drafts a third one I am filing a complaint."))
    parts.append(award(
        "bad", "Waste of the Week", "Michael Smith · 20.92 left behind",
        "Khalil Shakir 24.50 behind Deebo Samuel Sr.'s 7.50 and Fernando Mendoza 31.96 behind Dak Prescott's 28.04, in a semifinal. Aaron Jezioro left 41.90 and Aron Rogers 25.30, and each already holds a trophy this week.",
        "Third Waste of the Week of his season. The man with the cleanest bench in the league went into a semifinal and left 20.92 on it. He had a quarterback score 31.96 and it was his backup. It did not lose him the game. It took away the only compliment I had for him."))

    # ================= THE CONSOLATION BRACKET
    parts.append('<h2 id="toilet">The Toilet Bowl</h2>')
    parts.append(gil(
        "Seven teams, three games and a bye. Officially it is the consolation bracket. Around here it is the Toilet Bowl. Nobody in it can win the title. The winners keep playing for fifth place."))
    parts.append(boomer(
        "The second and third highest scores of the week are in this section. They played each other. That is how good the wrong side of this league was this week."))

    # ---- 3. Pahuja over Davis
    w, l = card_rows("Rahul Pahuja", "Matt Davis")
    parts.append(mcard(
        "m-pahuja", "Toilet Bowl · Pahuja by 8.12 in the best game of the week, over a lineup with a zero in it", w, l,
        "Bryce Young 39.50, Christian McCaffrey 29.70 and Luther Burden III 18.20 for Rahul Pahuja, with Isaiah Likely at 3.00. Tetairoa McMillan 36.60, Jahmyr Gibbs 30.70 and Joe Burrow 20.18 for Matt Davis, with Quinshon Judkins at zero in the flex and Tyler Warren's 8.50 on his bench.",
        SCALE))
    parts.append(gil(
        "Rahul Pahuja beats Matt Davis 143.00 to 134.88. They were the second and third highest scores of the week, and Davis's 134.88 is one of the 25 highest losing scores in more than 1,300 games in this league since 2011. Quinshon Judkins did not play and was in Davis's flex spot for zero. Tyler Warren scored 8.50 on his bench. Davis lost by 8.12. His best possible lineup, 143.38, wins by 0.38. Pahuja has won three straight. Davis leads the lifetime series 13 and 9."))
    parts.append(boomer(
        "Last week Matt Davis started two players who did not play, scored 96.88, and missed the playoffs with the most points in the league. One of them was Quinshon Judkins. So this week he started Quinshon Judkins. Who did not play. Zero. And he lost by 8.12 with a tight end at 8.50 sitting right there, eligible for that exact spot. Thirty-eight hundredths of a point, Matt. The answer was on your bench and it was not even a hard question."))
    parts.append(gil(
        "In fairness to Matt Davis, Tetairoa McMillan's 36.60 was the best start anyone made this week, and he outscored both teams that lost in the semifinals."))
    parts.append(boomer(
        "Rahul Pahuja has scored 147.56 and 143.00 the last two weeks. Bryce Young gave him 39.50. 143.00 this week beats three of the four teams that played a semifinal. He is 8 and 5 and playing for fifth, and nobody left in the title game is playing better."))

    # ---- 4. Dorsch over Jezioro
    w, l = card_rows("Bob Dorsch", "Aaron Jezioro")
    parts.append(mcard(
        "m-dorsch", "Toilet Bowl · Dorsch by 10.12 with a perfect lineup, over 41.90 left on a bench", w, l,
        "Jordan Love 31.30 and DeVonta Smith 20.90 for Bob Dorsch, with Bijan Robinson at 10.00 and Spencer Shrader at 2.00. Brock Purdy 29.58 and Ja'Marr Chase 24.60 for Aaron Jezioro, with Jaylen Warren at 3.90, Carnell Tate at 3.60 and Dalton Kincaid at 1.10, and Braelon Allen's 19.10, Brock Bowers's 17.50 and Konata Mumpfield's 13.90 on his bench.",
        SCALE))
    parts.append(gil(
        "Bob Dorsch beats Aaron Jezioro 109.70 to 99.58. Dorsch left nothing behind. His lineup was the best one his roster could make. Jezioro left 41.90 behind, the most in the league this week, and lost by 10.12. His best possible lineup was 141.48. Dorsch leads the lifetime series 16 and 6."))
    parts.append(boomer(
        "Three. Aaron Jezioro had three different ways to win this game and every one of them was on his bench. Brock Bowers for Dalton Kincaid is 16.40. That wins it. Braelon Allen for Jaylen Warren is 15.20. That wins it. Konata Mumpfield for Carnell Tate is 10.30. That wins it, by eighteen hundredths. He needed one. Any one. He went zero for three and lost to the defending champion. And Bob Dorsch, out of the title race, playing for fifth, turned in the only perfect lineup in the league this week. Some men cannot leave a job half done. Last week on the bye Aaron set the cleanest lineup I had seen from him in a month. I told him to tape it to something. He did not tape it to anything."))
    parts.append(gil(
        "In fairness to Aaron Jezioro, Kincaid, Warren and Tate were projected for 36 between them and scored 8.60. In fairness to Bob Dorsch, a perfect lineup is the hardest thing to do in this game and he did it with Bijan Robinson at 10."))

    # ---- 5. Kelly over Turner
    w, l = card_rows("Ryan Kelly", "Michael Turner")
    parts.append(mcard(
        "m-kelly", "Toilet Bowl · Kelly by 37.56 over a lineup with two zeros in it", w, l,
        "Caleb Williams 35.04, Blake Corum 24.40, Cam Skattebo 20.70 and the Lions defense 17.00 for Ryan Kelly, with Rashee Rice at 1.70 and Kyle Pitts Sr.'s 14.70 on his bench. Chris Olave 22.90, Jayden Daniels 17.78 and Josh Jacobs 17.00 for Michael Turner, with Drake London and Dallas Goedert at zero and Garrett Wilson's 15.70 on his bench.",
        SCALE))
    parts.append(gil(
        "Ryan Kelly beats Michael Turner 124.54 to 86.98. Kelly's score outscored five of the nine other teams that played. Turner started Dallas Goedert, who did not play, and Drake London, who was projected for 13 and scored zero. He left 18.10 behind. Kelly leads the lifetime series 17 and 10."))
    parts.append(boomer(
        "Ryan Kelly went 3 and 9 and just scored 124.54 in the Toilet Bowl. Caleb Williams, 35. A defense that scored 17. And Michael Turner started a tight end who was not playing while Garrett Wilson scored 15.70 on his bench. He also has Lamar Jackson and Aaron Rodgers on that bench, and they scored zero between them, and I am not sure either one has been informed he is on the team."))

    # ---- 6. Norton, consolation bye
    o = T["Billy Norton"]
    parts.append(byecard(
        "m-bye", "Toilet Bowl bye · Billy Norton, 121.98 with nobody across from him",
        {"team": o["name"], "owner": "Billy Norton", "score": o["score"], "left": o["left"]},
        "DJ Moore 28.30, Kirk Cousins 24.78 and Malik Nabers 18.40 for Billy Norton, with Cameron Dicker at 1.00 and Ladd McConkey's 2.80 on his bench. Bye-week scores never take a trophy.",
        SCALE))
    parts.append(gil(
        "Billy Norton had the Toilet Bowl bye. His lineup scored 121.98 and left 2.10 behind. He finished the regular season 2 and 11."))
    parts.append(boomer(
        "121.98, his best score of the season, against nobody. And I called Ladd McConkey to start for him. Billy benched McConkey, McConkey scored 2.80, and Billy was right. Two and eleven and he beat me clean on the one week nothing was at stake for either of us."))

    # ---- TOILET BOWL: ON THE RECORD
    parts.append('<h2 id="toilet-calls">Toilet Bowl · On The Record</h2>')
    parts.append(boomer(
        "Seven of my eleven calls were down here. Four right, three wrong. It is the only bracket where I had a winning record this week."))
    parts.append(graded_list([g for g in GRADED if g[0] not in WB]))
    parts.append(gil(
        "Seven new ones for Week 16, one per team."))
    parts.append(calls_list([c for c in CALLS if c[0] not in WB]))

    # ---- TOILET BOWL: WEEK 16
    parts.append('<h2 id="toilet-next">Toilet Bowl · Week 16</h2>')
    parts.append(gil(
        "Rahul Pahuja plays Bob Dorsch, Matt Davis plays Ryan Kelly, Aaron Jezioro plays Billy Norton, and Michael Turner has the bye."))
    parts.append(boomer(
        "Rahul Pahuja against the defending champion is the best game left in this league that does not have a trophy on it. See you at the final."))

    # ---- FREIERMUTH RULE
    parts.append('<h2 id="freiermuth">The Freiermuth Rule</h2>')
    parts.append(gil(
        "The rule: do not leave the answer on your own bench. Two owners broke it this week, both in the Toilet Bowl. Aaron Jezioro left 41.90 and lost by 10.12. Matt Davis left 8.50 and lost by 8.12. In the Winner's Bracket nobody did: Aron Rogers's best lineup loses by 23.94 and Michael Smith's by 25.70."))
    parts.append(boomer(
        "Jezioro broke it three times in one game. Davis broke it by 0.38 with a player who was not in uniform. And the two men who lost semifinals can sleep fine, because there was no lineup on either roster that wins. That is the cruel part of this rule. It only ever catches the people who had a chance."))

    # ---- LEDGER
    parts.append('<h2 id="ledger">The Bench Ledger</h2>')
    parts.append(boomer(
        "All eleven of you, every week, and the playoffs count. New leader. Aaron Jezioro added 41.90 and passed the first seed. He is at 273.24. Spencer Lentz is second at 249.18, and he added 12.50 by signing a running back and not playing him. Bob Dorsch is third at 202.90 and Rahul Pahuja is 0.06 behind him. Michael Smith still has the cleanest bench in the league at 119.96, even after this week."))
    _rows = ledger_rows(FACTS, SEASON)
    parts.append(gil("The Winner's Bracket."))
    parts.append(ledger([r for r in _rows if r[0] in WBO], 15))
    parts.append(gil("The Toilet Bowl."))
    parts.append(ledger([r for r in _rows if r[0] not in WBO], 15, season_note=(
        "Season totals come from the season ledger through Week 15 and include bye weeks. Aaron Jezioro leads at 273.24, Spencer Lentz is second at 249.18, Bob Dorsch third at 202.90. Michael Smith has left the fewest, 119.96.")))
    parts.append(gil(
        "Two benches cost a game this week. Aaron Jezioro left 41.90 and lost by 10.12. Matt Davis left 8.50 and lost by 8.12. Bob Dorsch left nothing and won."))
    parts.append(boomer(
        "The two finalists are second and ninth on the season. One of them throws points away every week and one of them hardly does, and they both got here. I have had fifteen weeks to find the lesson in this table and I am starting to think there is not one."))

    # ---- WIRE
    parts.append('<h2 id="wire">The Waiver Wire</h2>')
    parts.append(gil(
        "<strong>Best move that made a lineup, by points in minus points out:</strong> Spencer Lentz signing the Commanders defense, which started and scored 12.00, for Emmett Johnson, who scored 1.90."))
    parts.append(gil(
        "<strong>A move that went backwards:</strong> Eric Olson released the Jaguars defense, which scored 11.00, and started the Chiefs defense, which scored 6.00. Aron Rogers released Audric Estime, who scored 20.30, to make room for Richardson."))
    parts.append(boomer(
        "The best pickup of the week was Sean Tucker, 21.30, and it does not count as the best move because the man who signed him did not play him. So the trophy goes to a defense. And Aron Rogers cut a running back who scored 20.30 in the same week his second running back gave him 1.40. That is the semifinal in one transaction."))
    parts.append(gil(
        "Seven moves went through, four fewer than last week."))
    _wb = sum(1 for m in FACTS["moves"] if m["owner"] in WBO)
    parts.append(gil(
        f"By bracket: the four Winner's Bracket teams made {_wb} of the {len(FACTS['moves'])} moves and the seven Toilet Bowl teams made {len(FACTS['moves']) - _wb}."))

    return "".join(parts)


if __name__ == "__main__":
    body = build()
    doc = booth.page(
        "foh", 15, HEADLINE, DEK, body, META, "foh-week-15.png", nav=NAV,
        published="2026-12-22T12:00:00-05:00",
    )
    booth.sweep(doc)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs", "foh", "week-15.html")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(doc)
    print("wrote", out, len(doc), "bytes")
