"""Append the week (WEEK env) to both season ledgers: rows, totals, awards, graded calls,
and the new calls with machine-checkable check blocks. Safe to run twice."""
import json
import os

from compute import DATA, grade, load, result_for

AWARDS = {
    "dlffl": {
        "ownerOfWeek": "Scott Howard",
        "worstOwner": "Doug Fields",
        "startOfWeek": "Spencer Lentz",
        "sitOfWeek": "Adam Hershberger",
        "wasteOfWeek": "Casey Couture",
    },
    "foh": {
        "ownerOfWeek": "Rahul Pahuja",
        "worstOwner": "Matt Davis",
        "startOfWeek": "Eric Olson",
        "sitOfWeek": "Aron Rogers",
        "wasteOfWeek": "Bob Dorsch",
    },
}

def _h2h(w, l): return {"type": "h2h", "winner": w, "loser": l, "week": 15}
def _pl(o, p, v): return {"type": "playerAtLeast", "owner": o, "week": 15, "player": p, "value": v}
def _st(o, p): return {"type": "startsPlayer", "owner": o, "week": 15, "player": p}
def _sc(o, v): return {"type": "scoreAtLeast", "owner": o, "week": 15, "value": v}
def _bu(o, v): return {"type": "benchUnder", "owner": o, "week": 15, "value": v}

NEW = {
    "dlffl": [
        ("Spencer Lentz", "C.J. Stroud clears 15 for Spencer Lentz.", 15, _pl("Spencer Lentz", "C.J. Stroud", 15)),
        ("Scott Reisert", "Scott Reisert scores 100 or more in Week 15.", 15, _sc("Scott Reisert", 100)),
        ("Geoff Cavender", "Jordan Love clears 18 for Geoff Cavender.", 15, _pl("Geoff Cavender", "Jordan Love", 18)),
        ("Kent Frenger", "Kent Frenger scores 115 or more in Week 15.", 15, _sc("Kent Frenger", 115)),
        ("Scott Howard", "Scott Howard scores 100 or more in Week 15.", 15, _sc("Scott Howard", 100)),
        ("Adam Calvelage", "Brock Purdy starts for Adam Calvelage in Week 15.", 15, _st("Adam Calvelage", "Brock Purdy")),
        ("dennis couture", "Josh Allen clears 20 for DA.", 15, _pl("dennis couture", "Josh Allen", 20)),
        ("Doug Fields", "Doug Fields leaves under 20 on his bench in Week 15.", 15, _bu("Doug Fields", 20)),
        ("Adam Hershberger", "Jameson Williams starts for Adam Hershberger in Week 15.", 15, _st("Adam Hershberger", "Jameson Williams")),
        ("Casey Couture", "Baker Mayfield starts for Casey Couture in Week 15.", 15, _st("Casey Couture", "Baker Mayfield")),
        ("Ryan Reed", "Bryce Young clears 15 for Ryan Reed.", 15, _pl("Ryan Reed", "Bryce Young", 15)),
        ("Beth Couture", "Mama Beth scores 90 or more in Week 15.", 15, _sc("Beth Couture", 90)),
    ],
    "foh": [
        ("Michael Smith", "Michael Smith beats Spencer Lentz.", 15, _h2h("Michael Smith", "Spencer Lentz")),
        ("Spencer Lentz", "Chuba Hubbard clears 18 for Spencer Lentz.", 15, _pl("Spencer Lentz", "Chuba Hubbard", 18)),
        ("Aron Rogers", "Aron Rogers beats Eric Olson.", 15, _h2h("Aron Rogers", "Eric Olson")),
        ("Eric Olson", "Josh Allen clears 22 for Eric Olson.", 15, _pl("Eric Olson", "Josh Allen", 22)),
        ("Matt Davis", "Matt Davis beats Rahul Pahuja.", 15, _h2h("Matt Davis", "Rahul Pahuja")),
        ("Rahul Pahuja", "Bryce Young starts for Rahul Pahuja in Week 15.", 15, _st("Rahul Pahuja", "Bryce Young")),
        ("Bob Dorsch", "Bob Dorsch beats Aaron Jezioro.", 15, _h2h("Bob Dorsch", "Aaron Jezioro")),
        ("Aaron Jezioro", "Brock Purdy clears 18 for Aaron Jezioro.", 15, _pl("Aaron Jezioro", "Brock Purdy", 18)),
        ("Michael Turner", "Michael Turner beats Ryan Kelly.", 15, _h2h("Michael Turner", "Ryan Kelly")),
        ("Ryan Kelly", "Ryan Kelly scores 90 or more in Week 15.", 15, _sc("Ryan Kelly", 90)),
        ("Billy Norton", "Ladd McConkey starts for Billy Norton on the bye.", 15, _st("Billy Norton", "Ladd McConkey")),
    ],
}

UPDATED = "2026-12-17"

NOTE = {
    "dlffl": (
        "Week 14 published 2026-12-17. Boomer went 7 and 5 and is 68 and 88 on the season. The regular season is over; Dewart Lake playoff rounds are two weeks, so Week 15 calls are on players, lineups and scores, never a matchup result. Boomer runs at full heat. "
        "THE RACE (gen2/race.py, FantasyPros playoff and title odds) ran after the Scoreboard through the playoff cut (Week 14 was the final edition). "
        "No series line on the cards and no Owner Spotlight (both pulled after Week 8). Mama Beth is never the headline, "
        "Worst Owner or a jab target. Grade every call that resolves at the TOP of the next issue, right or wrong, "
        "before anything else, then make a new call on every team at the bottom."
    ),
    "foh": (
        "Week 14 published 2026-12-17. Boomer went 6 and 5 and is 70 and 72 on the season. The regular season is over; semifinals are Week 15, the final Week 16. THE RACE (gen2/race.py, "
        "FantasyPros playoff and title odds) ran after the Scoreboard through the playoff cut (Week 14 was the final edition). No series line on the "
        "cards and no Owner Spotlight (both pulled after Week 8). Grade every call that resolves at the TOP of the next "
        "issue, right or wrong, before anything else, then make a new call on every team at the bottom."
    ),
}


def run(league):
    facts = load(f"{league}_wk{os.environ.get('WEEK', '14')}_facts.json")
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
