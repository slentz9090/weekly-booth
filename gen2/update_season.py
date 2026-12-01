"""Append the week (WEEK env) to both season ledgers: rows, totals, awards, graded calls,
and the new calls with machine-checkable check blocks. Safe to run twice."""
import json
import os

from compute import DATA, grade, load, result_for

AWARDS = {
    "dlffl": {
        "ownerOfWeek": "Spencer Lentz",
        "worstOwner": "Ryan Reed",
        "startOfWeek": "Doug Fields",
        "sitOfWeek": "Kent Frenger",
        "wasteOfWeek": "Scott Howard",
    },
    "foh": {
        "ownerOfWeek": "Bob Dorsch",
        "worstOwner": "Aaron Jezioro",
        "startOfWeek": "Spencer Lentz",
        "sitOfWeek": "Eric Olson",
        "wasteOfWeek": "Aron Rogers",
    },
}

def _h2h(w, l): return {"type": "h2h", "winner": w, "loser": l, "week": 13}
def _pl(o, p, v): return {"type": "playerAtLeast", "owner": o, "week": 13, "player": p, "value": v}

NEW = {
    "dlffl": [
        ("Spencer Lentz", "Jaxon Smith-Njigba clears 20 for Spencer Lentz.", 13, _pl("Spencer Lentz", "Jaxon Smith-Njigba", 20)),
        ("Adam Calvelage", "Adam Calvelage beats Spencer Lentz.", 13, _h2h("Adam Calvelage", "Spencer Lentz")),
        ("Kent Frenger", "Ja'Marr Chase clears 15 for Kent Frenger.", 13, _pl("Kent Frenger", "Ja'Marr Chase", 15)),
        ("Scott Reisert", "Scott Reisert beats Kent Frenger.", 13, _h2h("Scott Reisert", "Kent Frenger")),
        ("Geoff Cavender", "Geoff Cavender beats Adam Hershberger.", 13, _h2h("Geoff Cavender", "Adam Hershberger")),
        ("Adam Hershberger", "Adam Hershberger leaves under 15 on his bench in Week 13.",
         13, {"type": "benchUnder", "owner": "Adam Hershberger", "week": 13, "value": 15}),
        ("Scott Howard", "Scott Howard beats Casey Couture.", 13, _h2h("Scott Howard", "Casey Couture")),
        ("Casey Couture", "D'Andre Swift clears 15 for Casey Couture.", 13, _pl("Casey Couture", "D'Andre Swift", 15)),
        ("Ryan Reed", "Bryce Young clears 15 for Ryan Reed.", 13, _pl("Ryan Reed", "Bryce Young", 15)),
        ("Doug Fields", "Doug Fields beats Ryan Reed.", 13, _h2h("Doug Fields", "Ryan Reed")),
        ("dennis couture", "Josh Allen clears 20 for DA.", 13, _pl("dennis couture", "Josh Allen", 20)),
        ("Beth Couture", "Mama Beth beats DA.", 13, _h2h("Beth Couture", "dennis couture")),
    ],
    "foh": [
        ("Michael Turner", "Jayden Daniels clears 20 for Michael Turner on the bye.", 13, _pl("Michael Turner", "Jayden Daniels", 20)),
        ("Ryan Kelly", "Ryan Kelly beats Aaron Jezioro.", 13, _h2h("Ryan Kelly", "Aaron Jezioro")),
        ("Aaron Jezioro", "Rome Odunze starts for Aaron Jezioro in Week 13.",
         13, {"type": "startsPlayer", "owner": "Aaron Jezioro", "week": 13, "player": "Rome Odunze"}),
        ("Aron Rogers", "Aron Rogers beats Billy Norton.", 13, _h2h("Aron Rogers", "Billy Norton")),
        ("Billy Norton", "James Cook III clears 15 for Billy Norton.", 13, _pl("Billy Norton", "James Cook III", 15)),
        ("Michael Smith", "Michael Smith beats Spencer Lentz.", 13, _h2h("Michael Smith", "Spencer Lentz")),
        ("Spencer Lentz", "Patrick Mahomes clears 15 for Spencer Lentz.", 13, _pl("Spencer Lentz", "Patrick Mahomes", 15)),
        ("Rahul Pahuja", "Rahul Pahuja beats Eric Olson.", 13, _h2h("Rahul Pahuja", "Eric Olson")),
        ("Eric Olson", "Trey McBride clears 12 for Eric Olson.", 13, _pl("Eric Olson", "Trey McBride", 12)),
        ("Matt Davis", "Jahmyr Gibbs clears 20 for Matt Davis.", 13, _pl("Matt Davis", "Jahmyr Gibbs", 20)),
        ("Bob Dorsch", "Bob Dorsch beats Matt Davis.", 13, _h2h("Bob Dorsch", "Matt Davis")),
    ],
}

UPDATED = "2026-12-01"

NOTE = {
    "dlffl": (
        "Week 12 published 2026-12-01. Boomer went 5 and 7 and is 55 and 77 on the season. Boomer runs at full heat. "
        "THE RACE (gen2/race.py, FantasyPros playoff and title odds) runs after the Scoreboard through the playoff cut. "
        "No series line on the cards and no Owner Spotlight (both pulled after Week 8). Mama Beth is never the headline, "
        "Worst Owner or a jab target. Grade every call that resolves at the TOP of the next issue, right or wrong, "
        "before anything else, then make a new call on every team at the bottom."
    ),
    "foh": (
        "Week 12 published 2026-12-01. Boomer went 5 and 6 and is 58 and 62 on the season. THE RACE (gen2/race.py, "
        "FantasyPros playoff and title odds) runs after the Scoreboard through the playoff cut. No series line on the "
        "cards and no Owner Spotlight (both pulled after Week 8). Grade every call that resolves at the TOP of the next "
        "issue, right or wrong, before anything else, then make a new call on every team at the bottom."
    ),
}


def run(league):
    facts = load(f"{league}_wk{os.environ.get('WEEK', '12')}_facts.json")
    season = load(f"{league}_season.json")
    wk = facts["week"]

    # 1. grade
    graded = {"RIGHT": 0, "WRONG": 0, "OPEN": 0}
    for p in season["predictions"]:
        if p.get("graded"):
            continue
        verdict, why = grade(p, facts)
        if verdict is None:
            graded["OPEN"] += 1
            continue
        p["graded"] = wk
        p["correct"] = verdict == "RIGHT"
        p["evidence"] = why
        graded[verdict] += 1

    # 2. weekly rows and totals
    for t in facts["perTeam"]:
        o = season["owners"].setdefault(t["owner"], {
            "team": t["name"], "display": t["owner"], "weeks": [], "totals": {
                "pointsFor": 0, "benchPoints": 0, "allPlayW": 0, "allPlayL": 0, "weeksPlayed": 0},
            "awards": {k: [] for k in AWARDS[league]},
        })
        if any(w["week"] == wk for w in o["weeks"]):
            continue
        apw, apl = (int(x) for x in t["allPlay"].split("-"))
        # all-play counts only teams that played this week (a bye score never counts, either way)
        played = {}
        for m in facts["matchups"]:
            played[m["homeOwner"]] = m["homeScore"]; played[m["awayOwner"]] = m["awayScore"]
        if facts.get("byes") and t["owner"] in played:
            me = played[t["owner"]]
            apw = sum(1 for o2, s2 in played.items() if o2 != t["owner"] and me > s2)
            apl = sum(1 for o2, s2 in played.items() if o2 != t["owner"] and me < s2)
        won, margin, opp = result_for(facts, t["owner"])
        row = {
            "week": wk, "score": t["score"], "benchPoints": t["left"], "optimal": t["optimal"],
            "allPlayW": apw, "allPlayL": apl,
            "result": "bye" if won is None else ("won" if won else "lost"),
            "margin": margin, "opponent": opp,
        }
        if t.get("worst"):
            row["worstSit"] = {
                "benched": t["worst"]["benched"], "pts": t["worst"]["benchedPts"],
                "started": t["worst"]["started"], "startedPts": t["worst"]["startedPts"],
                "cost": t["worst"]["delta"],
            }
        o["weeks"].append(row)
        tot = o["totals"]
        tot["pointsFor"] = round(tot["pointsFor"] + t["score"], 2)
        tot["benchPoints"] = round(tot["benchPoints"] + t["left"], 2)
        tot["allPlayW"] += apw
        tot["allPlayL"] += apl
        tot["weeksPlayed"] += 1

    # 3. awards (PHASE=rows stops after grading and rows, so the scan can see the week before the
    #    booth has picked awards or made calls; the full run afterwards is safe to repeat)
    rows_only = os.environ.get("PHASE") == "rows"
    for kind, owner in ({} if rows_only else AWARDS[league]).items():
        aw = season["owners"][owner].setdefault("awards", {})
        aw.setdefault(kind, [])
        if wk not in aw[kind]:
            aw[kind].append(wk)

    # 4. new calls
    n = max((p["n"] for p in season["predictions"]), default=0)
    have = {(p["week"], p["owner"], p["call"]) for p in season["predictions"]}
    for owner, call, resolves, check in ([] if rows_only else NEW[league]):
        if (wk, owner, call) in have:
            continue                      # idempotent: a second run never appends the calls twice
        n += 1
        season["predictions"].append({
            "n": n, "week": wk, "by": "Boomer", "owner": owner, "call": call,
            "resolvesWeek": resolves, "graded": None, "correct": None, "check": check,
        })

    season["throughWeek"] = wk
    season["updated"] = UPDATED
    if not rows_only:
        season["note"] = NOTE[league]
    season["record"] = {
        "graded": sum(1 for p in season["predictions"] if p.get("graded")),
        "right": sum(1 for p in season["predictions"] if p.get("correct") is True),
        "wrong": sum(1 for p in season["predictions"] if p.get("correct") is False),
        "open": sum(1 for p in season["predictions"] if p.get("graded") is None),
    }
    with open(os.path.join(DATA, f"{league}_season.json"), "w", encoding="utf-8") as fh:
        json.dump(season, fh, indent=1)
    print(league, "graded", graded, "record", season["record"], "owners", len(season["owners"]))


if __name__ == "__main__":
    for lg in ("dlffl", "foh"):
        run(lg)
