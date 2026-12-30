"""Friends of Herb, Week 16: the final, the third place game and the end of the season. Editorial.

Eric Olson beat Spencer Lentz 119.50 to 100.30 for the title. Spencer's instruction for this issue:
"I lost in the championship (once again). Boomer can roast me, it's okay." So Boomer goes at Lentz
hard in the final section; Gil still gets his one defending line (hard rule 10). The final leads the
page. There are no new calls, because there is no next week: the last section closes the season.

Boomer runs SCORCHING (standing). The copy never says or implies who writes the Booth, and never
mentions any other league. No money register.

Verified against foh_wk16_facts.json, foh_season.json through Week 16, foh_history.json and
gen2/hist_foh_games.json (finals since 2011).
"""
import os

import booth
from booth import award, boomer, byecard, gil, graded_list, halftime_tiles, jump, ledger, mcard, tape, TAPE_CSS
from compute import by_owner, ledger_rows, load

FACTS = load("foh_wk16_facts.json")
SEASON = load("foh_season.json")
T = by_owner(FACTS)
SCALE = max(t["score"] + t["left"] for t in FACTS["perTeam"])

OWNER_OF_WEEK = "Owner of the Week · Eric Olson, 119.50"
WORST_OWNER = "Worst Owner · Michael Smith, 60.94"

NAV = (
    '<nav class="nav" aria-label="Sections"><ul>'
    "<li><a href=\"#final\">The Final</a></li>"
    "<li><a href=\"#winners\">Third Place</a></li>"
    "<li><a href=\"#hardware\">The Hardware</a></li>"
    "<li><a href=\"#toilet\">The Toilet Bowl</a></li>"
    "<li><a href=\"#freiermuth\">The Freiermuth Rule</a></li>"
    "<li><a href=\"#ledger\">The Bench Ledger</a></li>"
    "<li><a href=\"#wire\">The Waiver Wire</a></li>"
    '</ul></nav>'
)

HEADLINE = "Eric Olson Was Gone For Eleven Seasons. He Came Back And Won The Title. Spencer Lentz Finished Second For The Fifth Time."
DEK = (
    "Eric Olson beat Spencer Lentz 119.50 to 100.30 in the Friends of Herb final. It is Olson's second title and his first since 2005. Lentz, the first seed, has now finished in the top three nine times without winning, and has lost all three finals he has played since 2011. He released Patrick Mahomes, benched Trevor Lawrence and started Cam Ward, who scored 8.50. Aron Rogers beat Michael Smith for third place by 76.98, and Smith's bench outscored his lineup. Boomer went 5 and 6 and finishes the season 81 and 83."
)
META = (
    "Gil and Boomer call the Friends of Herb final: Eric Olson, back after eleven seasons away, beats first seed Spencer Lentz 119.50 to 100.30 for his first title since 2005. The third place game, the Toilet Bowl and the end of the season."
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
        "This is the last issue of the season. The final was one game, in Week 16, and it is over. It comes first. After it, the third place game, The Hardware, and The Toilet Bowl, where seven teams finished their seasons."))
    parts.append(boomer(
        "We have a champion, Gil. We also have a man who has now finished second in this league five times, and I picked this game in ink, and for once the ink held."))

    # ================= THE FINAL
    parts.append(TAPE_CSS)
    parts.append('<h2 id="final">The Final · Olson 119.50, Lentz 100.30</h2>')
    w, l = card_rows("Eric Olson", "Spencer Lentz")
    parts.append(mcard(
        "m-final", "The Final · Olson by 19.20, and his first title since 2005", w, l,
        "Josh Allen 32.14, Ashton Jeanty 24.70 and Cam Little 18.00 for Eric Olson, with Jordan Addison at 4.70 and Trey McBride at 3.20, and Emeka Egbuka's 18.90 on his bench. Sean Tucker 22.40, Chuba Hubbard 18.70 and Kenneth Walker III 15.60 for Spencer Lentz, with Cam Ward at 8.50, Tee Higgins at 6.80 and Parker Washington at 0.90, and Trevor Lawrence's 17.64 on his bench.",
        SCALE, key=True))
    parts.append(gil(
        "Eric Olson, the third seed, beats Spencer Lentz, the first seed, 119.50 to 100.30, and wins the Friends of Herb title. It is his second, and his first since 2005, when he won it as the Blind Squirrels. He lost the 2014 final, has no season on record from 2015 through 2025, came back this year and won. Josh Allen scored 32.14. Olson left 25.70 behind and won by 19.20. The series between them is now 4 and 4."))
    parts.append(boomer(
        "Twenty-one years between titles. He lost a final in 2014 with 79.40 and left for eleven seasons. He came back as the third seed, beat the second seed by 49 and the first seed by 19, and leaves with the trophy. And he did it sloppy. Trey McBride, 3.20. He signed Jordan Addison this week and started him for 4.70 with Emeka Egbuka scoring 18.90 on the bench. The champion left 25.70 sitting down in a title game and still won. Twenty-one years, and he won it with room to spare."))
    parts.append(halftime_tiles([
        ("21 years", "between Olson's two titles, 2005 and 2026"),
        ("0 for 9", "Lentz titles in nine top-three finishes"),
        ("0 and 3", "Lentz in finals since 2011"),
        ("23.64", "the gap between the two quarterbacks, in a game decided by 19.20"),
    ]))
    parts.append(gil(
        "Spencer Lentz was the first seed at 10 and 3. He was the runner-up in 2009, 2010, 2012 and 2022, and now 2026. He finished third in 2006, 2011, 2013 and 2023. He has lost all three finals he has played since 2011: by 9.56 in 2012, by 58.22 in 2022, and by 19.20 this year. He is 7 and 12 in the winner's bracket in that time. His 100.30 was the fifth-best score of the ten teams that played this week."))
    parts.append(boomer(
        "Second place. Again. 2009, 2010, 2012, 2022, 2026. Five times. Nine trips to the top three and not one title. He averaged 131.56 a week for fifteen weeks. Then he showed up to the one game with a trophy in it and scored 100.30, his second-lowest score of the year. He has been losing this league at the last step since 2009. Five seconds. The trophy has never had to learn his name."))
    parts.append(gil(
        "The quarterbacks decided it. Lentz released Patrick Mahomes this week to sign Trevor Lawrence. Mahomes scored 17.84. Lawrence scored 17.64 on Lentz's bench. Cam Ward started and scored 8.50 on a projection of 24.72. Josh Allen scored 32.14 for Olson. The gap at quarterback was 23.64 and the final margin was 19.20."))
    parts.append(boomer(
        "Three quarterbacks went through that roster in one week. He cut Patrick Mahomes. Patrick Mahomes. He signed Trevor Lawrence and sat him. Then he started Cam Ward. Mahomes, 17.84. Lawrence, 17.64. Ward, 8.50. Three doors, Gil, and behind two of them was the same seventeen points, and he opened the third one. And Parker Washington. Projected for 15. Scored 0.90. In a final. With a receiver named Harrison Wallace III scoring 7.00 on the bench, which I only bring up because seven is more than 0.90."))
    parts.append(gil(
        "In fairness to Spencer Lentz, his best possible lineup this week scored 115.54, and Olson scored 119.50. No lineup on his roster wins this game. He finished the season with the second-most points in the league and was the first seed. Sean Tucker, whom he started over Javonte Williams, scored 22.40 to Williams's 5.40."))
    parts.append(boomer(
        "Gil thinks that helps. He could have played every man right and still lost by 3.96. That is not an alibi. That is a second way to lose. He held the first seed for fourteen weeks and it had 115 in it on the only day that counted. And I will say this for him, because somebody should. He got the running back right. Tucker over Williams, seventeen points. He got one decision right in a final and it was the one that did not matter."))
    parts.append(tape(
        "The record, after the final",
        ["", "Lentz", "Olson"],
        [
            ("Titles", "0", "2 (2005, 2026)"),
            ("Runner-up", "5 (2009, 2010, 2012, 2022, 2026)", "1 (2014)"),
            ("Third place", "4 (2006, 2011, 2013, 2023)", "None on record"),
            ("Winner's bracket since 2011", "7 and 12", "3 and 3"),
            ("Title games since 2011", "0 and 3", "1 and 1"),
            ("The series", "4 wins", "4 wins"),
            ("This season", "10 and 3, first seed", "9 and 4, third seed"),
            ("The final", "100.30", "119.50"),
        ],
        "Titles and finishes cover both eras of the league. Weekly scores begin in 2011, so playoff records start there."))
    parts.append(tape(
        "Position by position, the final",
        ["", "Lentz", "Olson"],
        [
            ("Quarterback", "Cam Ward 8.50", "Josh Allen 32.14"),
            ("Running backs", "Sean Tucker 22.40, Chuba Hubbard 18.70", "Ashton Jeanty 24.70, Travis Etienne Jr. 6.20"),
            ("Receivers", "Tee Higgins 6.80, Parker Washington 0.90", "Christian Watson 8.06, Jordan Addison 4.70"),
            ("Tight end", "Harold Fannin Jr. 8.40", "Trey McBride 3.20"),
            ("Flex", "Kenneth Walker III 15.60", "Bhayshul Tuten 11.50"),
            ("Kicker", "Matt Gay 11.00", "Cam Little 18.00"),
            ("Defense", "Texans 8.00", "Saints 11.00"),
            ("Total", "100.30", "119.50"),
        ]))
    parts.append(gil(
        "Lentz had the better of it at running back, 41.10 to 30.90, at tight end and in the flex. Olson had it at quarterback, at receiver, 12.76 to 7.70, at kicker and on defense. Olson averaged 116.81 over the first fifteen weeks and scored 119.50. Lentz averaged 131.56 and scored 100.30, which is 31.26 under."))
    parts.append(boomer(
        "Last week I picked Olson and I told you why. I said one player can win a one-game final and Eric has that player. Josh Allen, 32.14. I said I had seen what the other man does when there is a trophy in the room, and I said 56.40, which is what he scored in his last final. This time he scored 100.30. So that is progress. He nearly doubled it and lost by nineteen. Eric Olson scored his average and it was plenty. Congratulations to the champion. He waited twenty-one years. The other man is still waiting."))

    # ================= THIRD PLACE
    parts.append('<h2 id="winners">The Winner\'s Bracket · Third Place</h2>')
    parts.append(gil(
        "The two teams that lost the semifinals played for third."))
    w, l = card_rows("Aron Rogers", "Michael Smith")
    parts.append(mcard(
        "m-rogers", "Third place · Rogers by 76.98 with the high score of the week", w, l,
        "Jacory Croskey-Merritt 22.70, D'Andre Swift 21.00, Anthony Richardson Sr. 18.42 and Tony Pollard 18.00 for Aron Rogers, with George Pickens's 26.30 and Pat Bryant's 24.10 on his bench. Jonathan Taylor 13.00 and Fernando Mendoza 11.24 for Michael Smith, with Mike Evans and Deebo Samuel Sr. at zero, and Samaje Perine's 32.10, Dak Prescott's 25.88 and Khalil Shakir's 21.80 on his bench.",
        SCALE))
    parts.append(gil(
        "Aron Rogers, the second seed, beats Michael Smith, the fourth seed, 137.92 to 60.94, and finishes third. Rogers had the high score of the week and outscored all nine other teams that played. A week ago he had the lowest score in the league. Smith started Mike Evans and Deebo Samuel Sr., who did not score, and left 73.24 behind. The five players on his bench scored 100.08. His nine starters scored 60.94. Rogers now leads the lifetime series 12 and 7."))
    parts.append(boomer(
        "Michael Smith's bench beat his lineup by 39. I want everybody to sit with that. Samaje Perine, 32.10. Dak Prescott, 25.88. Khalil Shakir, 21.80. All three sitting down while two men who did not score a point between them started at receiver and flex. Last week Shakir scored 24.50 on that bench and I asked for one thing. Start him. He scored 21.80 on the bench again. Michael had the cleanest bench in this league for fifteen weeks and then left 73 in one afternoon."))
    parts.append(gil(
        "In fairness to Michael Smith, his best possible lineup scored 134.18, and Rogers scored 137.92. In fairness to Aron Rogers, he left 26.30 behind himself, with George Pickens on his bench at 26.30 behind CeeDee Lamb's 9.20."))
    parts.append(boomer(
        "Aron Rogers scored 83.90 in a semifinal and 137.92 in the game after it. He found 54 more points one week too late. He had the second seed and the high score of the final week, and what he has to show for it is third place and George Pickens on his bench. Those are the right two scores in the wrong order."))

    GRADED = ([
        ("Colorado Narcoleptic Kestrels", "Eric Olson beats Spencer Lentz for the title.", "RIGHT",
         "By 19.20. I put it in ink last week with the whole league watching. Josh Allen scored 32.14 and the first seed scored 100.30. It is the best call I made all season."),
        ("Balls Deep", "Kenneth Walker III clears 18 for Spencer Lentz.", "WRONG",
         "15.60. Short by 2.40. I said if I was wrong about the final, he would be why. I was not wrong about the final."),
        ("Kim Jong Un Pleasure Squad", "Aron Rogers beats Michael Smith for third place.", "RIGHT",
         "By 76.98. I said Amon-Ra St. Brown and CeeDee Lamb were not scoring eight between them twice. They scored 24.10."),
        ("Midget Grinders", "Khalil Shakir starts for Michael Smith in Week 16.", "WRONG",
         "On the bench, 21.80. That is 46.30 from Khalil Shakir in two playoff games and none of it counted."),
        ("Pack Up", "Rahul Pahuja beats Bob Dorsch.", "RIGHT",
         "By 31.48. Four straight wins to finish, and the last one was over the defending champion."),
        ("WPB Steel City", "Bob Dorsch leaves under 10 on his bench in Week 16.", "WRONG",
         "12.40. One week after a perfect lineup. Jalen Coker scored 12.30 behind DeVonta Smith's 5.90."),
        ("Dallas Dawgs", "Matt Davis beats Ryan Kelly.", "RIGHT",
         "By 48.78. I asked for nine men who were playing football that day and he gave me nine. Joe Burrow scored 29.48."),
        ("Old Man Smashers", "Caleb Williams clears 20 for Ryan Kelly.", "WRONG",
         "9.40. Four straight weeks over 20 and then this, on the last day."),
        ("| croup", "Brock Bowers starts for Aaron Jezioro in Week 16.", "WRONG",
         "On the bench, 14.50. Dalton Kincaid started and scored 14.60. Aaron beat me by a tenth of a point. It may be the only call in that lineup he got right."),
        ("I Loved You Tom Brady", "Billy Norton beats Aaron Jezioro.", "RIGHT",
         "By 33.30. My last pick of his season, and he made it stand up with 89.24."),
        ("Napoleon's Army", "Michael Turner scores 90 or more on the bye.", "WRONG",
         "74.22, with two zeros in the lineup again. All I wanted was a lineup of players who were playing. Two weeks running I did not get one."),
    ])
    WB = {"Balls Deep", "Midget Grinders", "Kim Jong Un Pleasure Squad", "Colorado Narcoleptic Kestrels"}
    WBO = {"Spencer Lentz", "Michael Smith", "Aron Rogers", "Eric Olson"}

    # ---- WINNER'S BRACKET: ON THE RECORD
    parts.append('<h2 id="calls">Winner\'s Bracket · On The Record</h2>')
    parts.append(boomer(
        "Eleven calls came due in the last week of the season. Five right, six wrong. Four of them were on the playoff teams and I went two and two, and the two I got right were the two games. I finish the season 81 and 83. Two games under. I was two calls from a winning record and I used one of them on Kenneth Walker III."))
    parts.append(graded_list([g for g in GRADED if g[0] in WB]))
    parts.append(gil(
        "There are no new calls. The season is over, and every call Boomer made this year has now been graded on this page, right or wrong."))

    # ---- HARDWARE
    parts.append('<h2 id="hardware">The Hardware</h2>')
    parts.append(gil(
        "One piece of hardware per owner per week, for the last time this season. Sit of the Week goes first to a benching that cost a game. No single benching flipped a result this week, so the booth gave it to the one made in the final. When an owner already holds one, the next name in line takes it."))
    parts.append(award(
        "good", "Owner of the Week", "Eric Olson · Colorado Narcoleptic Kestrels",
        "119.50 in the final and a 19.20 win over the first seed. It is his second title and his first since 2005. Aron Rogers had the high score of the week at 137.92, in the third place game.",
        "Third Owner of the Week of his season and his second in a row. He won a semifinal and a final back to back, and I gave him this trophy both times. Eric left 25.70 on his bench and started a receiver he had signed that week for 4.70. None of it mattered. When you have Josh Allen and the other man has Cam Ward, you can be a little careless."))
    parts.append(award(
        "bad", "Worst Owner of the Week", "Michael Smith · Midget Grinders",
        "60.94 in the third place game, with 73.24 left behind, the most in the league this week. Two of his starters did not score. His bench scored 100.08. He used 45.4% of his best possible lineup, by points.",
        "First Worst Owner of his season. He made it fifteen weeks without one. Then he started Mike Evans and Deebo Samuel Sr., who scored nothing, with 79.78 from three men sitting behind them. Michael, I gave you one job last week. One name. He scored 21.80 and you never looked at him."))
    parts.append(award(
        "good", "Start of the Week", "Aron Rogers · Jacory Croskey-Merritt, 22.70",
        "Projected for 9.48, so 13.22 over, the biggest gap of the week. His Browns defense was 10.26 over, with 17.00 on a projection of 6.74. Josh Allen's 32.14 for Eric Olson was 7.98 over.",
        "Third Start of the Week of his season. One week after Worst Owner of the Week. Aron Rogers found a running back projected for nine and got 22.70 out of him, in the game for third place, seven days after he needed it. I have never seen a man fix a lineup so completely and so late."))
    parts.append(award(
        "bad", "Sit of the Week", "Spencer Lentz · Trevor Lawrence, 17.64 on the bench",
        "Cam Ward started for 8.50, a swing of 9.14 in a final he lost by 19.20. By size, Michael Smith's Samaje Perine was the biggest benching of the week, and Smith holds Worst Owner. This one came in the title game.",
        "Second Sit of the Week of his season, and this one comes with a silver medal. He signed Trevor Lawrence this week. He released Patrick Mahomes to do it. Then he sat the man he had just signed and started the other one for 8.50. It would not have won him the game. It would have made it a game. Five times second, and this time he picked the quarterback himself."))
    parts.append(award(
        "bad", "Waste of the Week", "Aaron Jezioro · 43.80 left behind",
        "He started Chase Brown and Carnell Tate, who did not play, and Brock Purdy for 2.64. Braelon Allen scored 21.50 and Denzel Boston 16.40 on his bench. He lost by 33.30, and his best lineup wins by 10.50. Michael Smith left more, 73.24, and holds Worst Owner.",
        "Second Waste of the Week of his season, to go with three Worst Owners and three Sits. Aaron Jezioro scored 55.94, the lowest score in the league, with a lineup that had two empty chairs in it. He finishes the year with 317.04 left on his bench, the most in the league. This man won three titles in a row once. I have seen the record. I believe it less every week."))

    # ================= THE TOILET BOWL
    parts.append('<h2 id="toilet">The Toilet Bowl</h2>')
    parts.append(gil(
        "Seven teams, three games and a bye, and the end of their seasons. Officially it is the consolation bracket. Around here it is the Toilet Bowl."))
    parts.append(boomer(
        "The team that scored the most points in this league all year finished its season down here. So did the defending champion. Ryan Kelly, Billy Norton and Bob Dorsch have four titles apiece, and all three finished down here. This is the most decorated Toilet Bowl I have ever called."))

    # ---- Pahuja over Dorsch
    w, l = card_rows("Rahul Pahuja", "Bob Dorsch")
    parts.append(mcard(
        "m-pahuja", "Toilet Bowl · Pahuja by 31.48 over the defending champion", w, l,
        "Jaxon Smith-Njigba 24.70, Isaiah Likely 20.10 and Bryce Young 15.28 for Rahul Pahuja, with Luther Burden III at 3.70 and C.J. Stroud's 18.06 on his bench. Jordan Love 19.20 and Jeremiyah Love 12.30 for Bob Dorsch, with Derrick Henry at 0.40 and Sam LaPorta at 4.00, and Jalen Coker's 12.30 on his bench.",
        SCALE))
    parts.append(gil(
        "Rahul Pahuja beats Bob Dorsch 103.18 to 71.70. Pahuja left 6.38 behind, the cleanest lineup in the league this week. He won his last four games of the season. Dorsch, the defending champion, got 0.40 from Derrick Henry on a projection of 14.71. Dorsch still leads the lifetime series 15 and 9."))
    parts.append(boomer(
        "Rahul Pahuja scored 147, 143 and 103 in his last three, won all of them, and finished on four straight wins. None of it got him into the playoffs. He had C.J. Stroud at 18.06 on the bench behind Bryce Young at 15.28, so even the hottest team in the league had the wrong quarterback this week. And Bob Dorsch had Bijan Robinson, Saquon Barkley and Davante Adams on his bench, and the three of them scored nothing. Three of the biggest names in the league, sitting, for zero. The champion finished his title defense with Derrick Henry at 0.40."))

    # ---- Davis over Kelly
    w, l = card_rows("Matt Davis", "Ryan Kelly")
    parts.append(mcard(
        "m-davis", "Toilet Bowl · Davis by 48.78, and the most points in the league this season", w, l,
        "Joe Burrow 29.48, Jahmyr Gibbs 22.40 and Tetairoa McMillan 18.70 for Matt Davis, with Quinshon Judkins at 4.50 and Tyler Warren's 17.80 on his bench. Rashee Rice 15.60, Tyler Allgeier 14.50 and Blake Corum 14.00 for Ryan Kelly, with Caleb Williams at 9.40, Cam Skattebo at 3.30 and Drew Stevens at zero.",
        SCALE))
    parts.append(gil(
        "Matt Davis beats Ryan Kelly 123.08 to 74.30. Davis had the second-best score of the week. He finishes with 2,100.72 points across sixteen weeks, the most in the league, 26.96 more than Spencer Lentz, and he did not make the playoffs. Kelly's kicker, Drew Stevens, did not score, and his other kicker, Chris Boswell, scored minus 2.00 on the bench. Davis leads the lifetime series 19 and 12."))
    parts.append(boomer(
        "Matt Davis scored more points than anybody in this league and finished his season in the Toilet Bowl beating a 3 and 9 team by 49. For two weeks he started a man who was not playing. This week, with nothing on it, nine men who played and 123. Matt, that is the cruelest lineup you set all year. And Ryan Kelly carried two kickers. Two. One scored zero and the other scored minus two. He had a spare kicker and the spare was worse than nothing."))

    # ---- Norton over Jezioro
    w, l = card_rows("Billy Norton", "Aaron Jezioro")
    parts.append(mcard(
        "m-norton", "Toilet Bowl · Norton by 33.30 over Jezioro, the lowest score in the league", w, l,
        "DJ Moore 13.50, Kirk Cousins 13.34 and the Jets defense 13.00 for Billy Norton, with Stefon Diggs at 1.20 and RJ Harvey's 10.70 on his bench. Dalton Kincaid 14.60 and Ja'Marr Chase 11.50 for Aaron Jezioro, with Brock Purdy at 2.64 and Chase Brown and Carnell Tate at zero, and Braelon Allen's 21.50, Denzel Boston's 16.40 and Brock Bowers's 14.50 on his bench.",
        SCALE))
    parts.append(gil(
        "Billy Norton beats Aaron Jezioro 89.24 to 55.94. Jezioro's 55.94 was the lowest score in the league this week and was outscored by all nine other teams that played. He left 43.80 behind, and his best lineup scores 99.74, which wins by 10.50. In fairness to him, he started Dalton Kincaid over Brock Bowers and was right, 14.60 to 14.50. Norton finished the regular season 2 and 11 and won his last game. Norton leads the lifetime series 17 and 9."))
    parts.append(boomer(
        "Billy Norton has four titles and went 2 and 11, and he closed the year by beating a man who started two players who were not in uniform. That is how you get a win at 2 and 11. You wait for Aaron Jezioro. Chase Brown, zero. Carnell Tate, zero. Braelon Allen scored 21.50 on the bench and Denzel Boston scored 16.40 next to him. Aaron had the game won on his own roster and left it there. Billy started Stefon Diggs for 1.20 and won anyway."))

    # ---- Turner bye
    o = T["Michael Turner"]
    parts.append(byecard(
        "m-bye", "Toilet Bowl bye · Michael Turner, 74.22 with nobody across from him",
        {"team": o["name"], "owner": "Michael Turner", "score": o["score"], "left": o["left"]},
        "Chase McLaughlin 16.00, Jayden Daniels 15.42 and Chris Olave 15.40 for Michael Turner, with Drake London and Zach Charbonnet at zero, and Garrett Wilson's 24.10 on his bench. Bye-week scores never take a trophy.",
        SCALE))
    parts.append(gil(
        "Michael Turner had the last bye of the season. His lineup scored 74.22 and left 31.10 behind. Drake London and Zach Charbonnet were in his lineup and did not play. Garrett Wilson scored 24.10 on his bench."))
    parts.append(boomer(
        "Michael Turner finished his season against nobody and I am not sure he won. Chase McLaughlin led his team with 16. Two starters at zero, for the second week in a row. Garrett Wilson had 24 on the bench. The only reason he does not have a trophy this week is that we do not hand them out on the bye. Michael, the rule saved you. Take it and go home."))

    # ---- TOILET BOWL: ON THE RECORD
    parts.append('<h2 id="toilet-calls">Toilet Bowl · On The Record</h2>')
    parts.append(boomer(
        "Seven of my eleven calls were down here. Three right, four wrong. I got all three games and missed the other four. Ask me who wins and I am fine. Ask me anything else and I am 0 and 4."))
    parts.append(graded_list([g for g in GRADED if g[0] not in WB]))

    # ---- FREIERMUTH RULE
    parts.append('<h2 id="freiermuth">The Freiermuth Rule</h2>')
    parts.append(gil(
        "The rule: do not leave the answer on your own bench. One owner broke it this week. Aaron Jezioro left 43.80 and lost by 33.30. In the final nobody did: Spencer Lentz's best lineup loses by 3.96. In the third place game, Michael Smith left 73.24, and his best lineup still loses, by 3.74."))
    parts.append(boomer(
        "Two men lost the two biggest games of the week with benches that could not have saved them. Smith was 3.74 short and his bench scored a hundred. The rule had one man to catch this week, and he had the lowest score in the league."))

    # ---- LEDGER
    parts.append('<h2 id="ledger">The Bench Ledger</h2>')
    parts.append(boomer(
        "All eleven of you, every week, and this is the final count. Aaron Jezioro wins it at 317.04. Nobody was close. Spencer Lentz finishes second at 264.42, second on the bench, second in the standings. The man has a number. Michael Turner is third at 225.02. Michael Smith had the cleanest bench in the league through fifteen weeks, left 73.24 in the sixteenth, and handed that title to Matt Davis, who finishes at 155.80."))
    _rows = ledger_rows(FACTS, SEASON)
    parts.append(gil("The Winner's Bracket."))
    parts.append(ledger([r for r in _rows if r[0] in WBO], 16))
    parts.append(gil("The Toilet Bowl."))
    parts.append(ledger([r for r in _rows if r[0] not in WBO], 16, season_note=(
        "Season totals are final, come from the season ledger through Week 16 and include bye weeks. Aaron Jezioro leads at 317.04, Spencer Lentz is second at 264.42, Michael Turner third at 225.02. Matt Davis left the fewest, 155.80.")))
    parts.append(gil(
        "One bench cost a game this week. Aaron Jezioro left 43.80 and lost by 33.30. Rahul Pahuja left the least, 6.38, and won."))
    parts.append(boomer(
        "The man who left the fewest points on his bench all year scored the most points in the league and missed the playoffs. The man who left the second-most finished second. The champion is ninth on this list. I said last week I was starting to think there is no lesson in this table. I looked one more time. It is still not there."))

    # ---- WIRE
    parts.append('<h2 id="wire">The Waiver Wire</h2>')
    parts.append(gil(
        "<strong>Best move that made a lineup:</strong> Bob Dorsch signing Jeremiyah Love, who started and scored 12.30. Spencer Lentz's Matt Gay started for 11.00 after Ka'imi Fairbairn, the kicker he released, scored 6.00. Eric Olson's Saints defense started for 11.00."))
    parts.append(gil(
        "<strong>A move that went backwards:</strong> Spencer Lentz released Patrick Mahomes, who scored 17.84, for Trevor Lawrence, who scored 17.64 on his bench. Eric Olson released Jaylen Waddle, who scored 7.40, for Brian Robinson Jr., who scored 4.20 on his bench."))
    parts.append(boomer(
        "The two finalists made nine of the twelve moves in this league this week. Nine. Everybody else had gone home and these two were still rearranging chairs. Olson made five and Lentz made four, and the best thing either man got into a lineup out of all nine was 11 points, from a kicker on one side and a defense on the other. Bob Dorsch signed Pat Freiermuth, released Pat Freiermuth and signed a running back who scored 12.30. The defending champion won the wire in a week he lost by 31."))
    parts.append(gil(
        "Twelve moves went through, five more than last week."))
    _wb = sum(1 for m in FACTS["moves"] if m["owner"] in WBO)
    parts.append(gil(
        f"By bracket: the four Winner's Bracket teams made {_wb} of the {len(FACTS['moves'])} moves and the seven Toilet Bowl teams made {len(FACTS['moves']) - _wb}."))

    # ---- THE SEASON
    parts.append('<h2 id="season">That Is The Season</h2>')
    parts.append(gil(
        "Eric Olson is the 2026 Friends of Herb champion. Spencer Lentz is the runner-up, Aron Rogers finished third, and Michael Smith fourth. Matt Davis led the league in points. That is sixteen weeks, and every number on these pages came from the league."))
    parts.append(boomer(
        "Eleven owners, sixteen weeks, and I picked on every one of you at least twice. I went 81 and 83 doing it, so you got some of your own back. Eric, enjoy it. It took you twenty-one years and you made the last one count. The rest of you have until the draft. I will be here, and I will have the ink."))

    return "".join(parts)


if __name__ == "__main__":
    body = build()
    doc = booth.page(
        "foh", 16, HEADLINE, DEK, body, META, "foh-week-16.png", nav=NAV,
        published="2026-12-30T12:00:00-05:00",
    )
    booth.sweep(doc)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs", "foh", "week-16.html")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(doc)
    print("wrote", out, len(doc), "bytes")
