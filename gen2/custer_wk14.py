"""THE CUSTER AWARDS, Week 14 one-off (Spencer asked for it by name, 2026-12-16): regular season
awards for the eliminated teams, Gil hosting, a cut to the fictional sideline reporter Gia Marchetti at a
karaoke bar, Boomer's serenade (original lyrics sung to the chorus of Huey Lewis and the News, "If This Is
It"), and the image as the closer. Each league gets only its own version. Gia is fictional; never a real
person or a lookalike name.
"""
from booth import boomer, esc, gil


def gia(text):
    return f'<p><span class="who">GIA:</span> {text}</p>'


def award(title, who, text):
    return f'<p><strong>{title}:</strong> {who}. {text}</p>'


def song(cue, lines):
    body = "<br>".join("" if not l else esc(l) for l in lines)
    return (f'<p class="note">{cue}</p>'
            f'<div class="bcom"><p><span class="who">BOOMER, SINGING:</span><br>{body}</p></div>')


def figure(src, alt, caption):
    return (f'<figure style="margin:1.5rem 0 0"><img src="{src}" alt="{esc(alt)}" loading="lazy" '
            f'style="display:block;width:100%;height:auto;border-radius:12px">'
            f'<figcaption class="note" style="margin-top:.5rem">{caption}</figcaption></figure>')


NAV_ITEM = '<li><a href="#custer">The Custer Awards</a></li>'


def dlffl():
    p = ['<h2 id="custer">The Custer Awards</h2>']
    p.append(gil("The Last Stand Awards. The regular season awards for the men who fought to the end and got wiped out anyway. Eight teams are here. Four are still playing. Boomer was scheduled to co-host. He is running late."))
    p.append(award("Best Supporting Assassin", "Adam Hershberger", "Already eliminated. Had Jameson Williams's 31.50 on his bench and lost to Scott Reisert by 0.84. One Hershberger win and Scott Howard is in. Hershberger is accepting in person and does not know why everyone is booing."))
    p.append(award("Best Wardrobe", "Casey Couture", "Started a running back in street clothes. Benched Baker Mayfield's 31.24. Two titles since 2020. Lineup Casey has not been seen since."))
    p.append(award("Lifetime Achievement", "Doug Fields", "13 and 0 against Scott Howard. Then left 33.34 on his bench and handed Howard the win he waited 14 tries for."))
    p.append(award("Best Exit", "Ryan Reed", "Six straight losses to close the year. Played off by the band after the second one."))
    p.append(award("The General Custer Award, Best Last Stand", "Scott Howard", "The nominees: Adam Calvelage, who won four of his last five, finished 8 and 6 and came up 90.36 points short. DA, third in points with the cleanest bench in the league, 7 and 7. And Scott Howard, who started 0 and 4, won six straight, beat Doug Fields for the first time in 14 tries with a perfect lineup, and missed by 28.58. The award goes to Scott Howard."))
    p.append(gil("Scott Howard is not here. He was last seen at a karaoke bar with Boomer, who apparently has the trophy. Our sideline reporter Gia Marchetti was sent to find them. Gia?"))
    p.append(gia("Thanks, Gil. For the record, I asked for the semifinals. I got a karaoke bar off the highway. Scott is at the bar. He has not noticed yet. Boomer is headed to the stage with the trophy in one hand and a beer in the other. He has told me twice that this is his moment. Let's go to the live footage. I'm sorry, Scott."))
    p.append(song("Huey Lewis and the News, If This Is It, from 1:00. Boomer, straight to Scott.", [
        "If this is it (oh no), Scotty, I'll tell you slow",
        "You beat Doug Fields (whoa), and they're sending you home",
        "Perfect lineup (oh no), six wins in a row",
        "Twenty-eight short, Scotty (whoa), the tiebreak said no",
        "",
        "You've been winning, I've been grinning",
        "Thirteen straight till you finally won",
        "Hershberger's sitting, Jameson's hitting",
        "Thirty-one on the pine and your season's done",
        "",
        "If this is it (oh no), Reisert's in the show",
        "Point eight four (whoa), and a guy off the wire, bro",
        "If this is it (oh no), take a bow, then go",
        "You're at the door, Scotty (whoa), and I'm right behind, you know",
    ]))
    p.append(gia("Scott has tried to leave twice. Boomer followed him out both times, still singing. The bartender has asked me if we are together. We are not. Boomer is now on one knee, handing Scott the trophy. Scott is holding it like it might be evidence."))
    p.append(boomer("Well, that'll really take the sting off. Gil, back to you."))
    p.append(gia("(off mic) I'm requesting a transfer."))
    p.append(gil("Thank you both. The first seed won its last game with two players. The other seven combined for 63.16. Congratulations, Scott."))
    p.append(figure("../img/dlffl-custer-wk14.jpg?v=2",
                    "Live from the karaoke bar: Boomer holding the DLFFL Custer Award trophy and a beer, sideline reporter Gia Marchetti with a Weekly Booth microphone, and Scott giving a thumbs up.",
                    "Gia's crew got one photo before the bartender cut the lights."))
    return "".join(p)


def foh():
    p = ['<h2 id="custer">The Custer Awards</h2>']
    p.append(gil("The Last Stand Awards. The regular season awards for the men who fought to the end and got wiped out anyway. Seven teams are here. Four are still playing. Boomer was scheduled to co-host. He is running late."))
    p.append(award("Best Single Performance in a Losing Cause", "Bob Dorsch", "Scored 201.30, the most on record in this league, and was eliminated the same week. Defending champ. 6 and 7."))
    p.append(award("Best Kingmaker", "Ryan Kelly", "High score of the league in Week 13. Low score in Week 14. That loss put Michael Smith in and Matt Davis out. Davis would like a word."))
    p.append(award("Best Scheduling", "Michael Turner", "Two wins all year. Both against Billy Norton."))
    p.append(award("Best Game of Hide and Seek", "Billy Norton", "Ladd McConkey outscored the guy starting ahead of him four weeks in a row. Billy is still looking. Last place."))
    p.append(award("Best Lineup Nobody Saw", "Aaron Jezioro", "116.18 with 1.20 left on his bench. On his bye."))
    p.append(award("The General Custer Award, Best Last Stand", "Matt Davis", "The nominees: Bob Dorsch, the defending champ, 6 and 7. Rahul Pahuja, high score of the week, 37.18 on his bench, eliminated anyway. And Matt Davis, most points in the league, one win from the playoffs, who rode into Eric Olson, now 9 and 1 against him, with Jahmyr Gibbs and Quinshon Judkins in the lineup. Neither one played. The award goes to Matt Davis."))
    p.append(gil("Matt Davis is not here. He was last seen at a karaoke bar with Boomer. Our sideline reporter Gia Marchetti is on the scene. Gia?"))
    p.append(gia("Thanks, Gil. I was told this was the Friends of Herb gala. It is a karaoke bar next to a tire shop. Matt is at the bar with a basket of wings. Boomer has signed up for one song and told the DJ it is about a man who had everything. Let's go to the live footage."))
    p.append(song("Huey Lewis and the News, If This Is It, from 1:00. Boomer, straight to Matt.", [
        "If this is it (oh no), Matty, I'll say it slow",
        "Most points of all (whoa), and they're sending you home",
        "If this is it (oh no), Olson stole the show",
        "Nine of ten, Matty (whoa), and he's never letting go",
        "",
        "You've been scoring, Olson's been snoring",
        "Still he beat you nine of ten",
        "Gibbs was missing, Judkins was missing",
        "Two in street clothes, cut again",
        "",
        "If this is it (oh no), Kelly lost, and so",
        "Smith walks in (whoa), seventh in points, you know",
        "If this is it (oh no), fix both zeros, though",
        "You still lose by sixty-six hundredths (whoa), Matty, it's a no",
    ]))
    p.append(gia("Matt has not looked up from the wings. Boomer is now standing on Matt's barstool. The DJ has asked him to come down. He will not come down. He is handing Matt the trophy."))
    p.append(boomer("Well, at least he still has the points. Gil, back to you."))
    p.append(gia("(off mic) Who do I talk to about my career?"))
    p.append(gil("Thank you both. The first seed left more points on his bench than anyone in the league and is somehow still alive. Congratulations, Matt."))
    p.append(figure("../img/foh-custer-wk14.jpg",
                    "Live from the karaoke bar: Boomer holding the FOHFFL Custer Award trophy and a beer, sideline reporter Gia Marchetti with a Weekly Booth microphone, and Matt giving a thumbs up.",
                    "One photo made it out before the DJ pulled the plug."))
    return "".join(p)


PILL = ('<p style="margin:.25rem 0 1rem"><a href="#custer" style="display:inline-block;padding:.45rem 1rem;'
        'border-radius:999px;background:#d4a640;color:#1a1408;font-weight:500;text-decoration:none;'
        'letter-spacing:.02em">Special: The Custer Awards &#8595;</a></p>')
