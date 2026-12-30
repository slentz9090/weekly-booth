"""Week 16 edition. Append the week (WEEK env) to both season ledgers: rows, totals, awards, graded calls,
and the new calls with machine-checkable check blocks. Safe to run twice."""
import json
import os

from compute import DATA, grade, load, result_for

AWARDS = {
    "dlffl": {
        "ownerOfWeek": "Spencer Lentz",
        "worstOwner": "Ryan Reed",
        "startOfWeek": "Adam Calvelage",
        "sitOfWeek": "Geoff Cavender",
        "wasteOfWeek": "Doug Fields",
    },
    "foh": {
        "ownerOfWeek": "Eric Olson",
        "worstOwner": "Michael Smith",
        "startOfWeek": "Aron Rogers",
        "sitOfWeek": "Spencer Lentz",
        "wasteOfWeek": "Aaron Jezioro",
    },
}

def _pl(o, p, v): return {"type": "playerAtLeast", "owner": o, "week": 17, "player": p, "value": v}
def _st(o, p): return {"type": "startsPlayer", "owner": o, "week": 17, "player": p}
def _sc(o, v): return {"type": "scoreAtLeast", "owner": o, "week": 17, "value": v}
def _bu(o, v): return {"type": "benchUnder", "owner": o, "week": 17, "value": v}
def _out(o, x): return {"type": "outscores", "owner": o, "other": x, "week": 17}

# Dewart Lake Week 17 is the first half of the two-week final round: every check reads the
# WEEK 17 score only. Friends of Herb is finished: its season ended with the Week 16 final.
NEW = {
    "dlffl": [
        ("Kent Frenger", "Kent Frenger outscores Spencer Lentz in Week 17.", 17, _out("Kent Frenger", "Spencer Lentz")),
        ("Spencer Lentz", "Jaxon Smith-Njigba clears 18 for Spencer Lentz.", 17, _pl("Spencer Lentz", "Jaxon Smith-Njigba", 18)),
        ("Geoff Cavender", "Samaje Perine starts for Geoff Cavender in Week 17.", 17, _st("Geoff Cavender", "Samaje Perine")),
        ("Scott Reisert", "Scott Reisert scores 100 or more in Week 17.", 17, _sc("Scott Reisert", 100)),
        ("dennis couture", "DA outscores Adam Calvelage in Week 17.", 17, _out("dennis couture", "Adam Calvelage")),
        ("Adam Calvelage", "Garrett Wilson clears 12 for Adam Calvelage.", 17, _pl("Adam Calvelage", "Garrett Wilson", 12)),
        ("Scott Howard", "Scott Howard outscores Casey Couture in Week 17.", 17, _out("Scott Howard", "Casey Couture")),
        ("Casey Couture", "Casey Couture leaves under 15 on his bench in Week 17.", 17, _bu("Casey Couture", 15)),
        ("Doug Fields", "Doug Fields scores 90 or more in Week 17.", 17, _sc("Doug Fields", 90)),
        ("Ryan Reed", "Bo Nix starts for Ryan Reed in Week 17.", 17, _st("Ryan Reed", "Bo Nix")),
        ("Adam Hershberger", "Justin Herbert clears 18 for Adam Hershberger.", 17, _pl("Adam Hershberger", "Justin Herbert", 18)),
        ("Beth Couture", "Mama Beth outscores Adam Hershberger in Week 17.", 17, _out("Beth Couture", "Adam Hershberger")),
    ],
    "foh": [],
}

UPDATED = "2026-12-30"

NOTE = {
    "dlffl": (
        "Week 16 published 2026-12-30: the two-week semifinals and Toilet Bowl first round are decided on Weeks 15 plus 16. "
        "Week 16 rows carry the ROUND result (won or lost) with margin = the two-week margin; weekScoreMargin is the Week 16 margin. "
        "Boomer went 1 and 11 and is 75 and 105 on the season. The final is Spencer Lentz against Kent Frenger over Weeks 17 and 18; "
        "Geoff Cavender and Scott Reisert play for third. Week 17 rows will be leads or trails again. "
        "Mama Beth is never the headline, Worst Owner or a jab target. Grade every call that resolves at the TOP of the next issue, right or wrong."
    ),
    "foh": (
        "Week 16 published 2026-12-30: the season is over. Eric Olson beat Spencer Lentz 119.50 to 100.30 in the final; "
        "Aron Rogers beat Michael Smith for third. Boomer went 5 and 6 in the last week and finished the season 81 and 83. No open calls remain."
    ),
}


def run(league):
    facts = load(f"{league}_wk{os.environ.get('WEEK', '16')}_facts.json")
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
        week_margin = margin
        rnd = next((m.get("round") for m in facts["matchups"] if t["owner"] in (m["homeOwner"], m["awayOwner"])), None)
        if rnd and all(m.get("decided") for m in facts["matchups"]):
            margin = rnd["totalMargin"]          # a decided two-week round: the row carries the round
        open_round = any(m.get("decided") is False and t["owner"] in (m["homeOwner"], m["awayOwner"]) for m in facts["matchups"])
        tier = next((m.get("tier") for m in facts["matchups"] if t["owner"] in (m["homeOwner"], m["awayOwner"])), None) or next((b.get("tier") for b in facts.get("byes", []) if b["owner"] == t["owner"]), None)
        row = {
            "week": wk, "score": t["score"], "benchPoints": t["left"], "optimal": t["optimal"],
            "allPlayW": apw, "allPlayL": apl,
            "result": "bye" if won is None else (("leads" if next(m["leaderId"] for m in facts["matchups"] if t["owner"] in (m["homeOwner"], m["awayOwner"])) == t["teamId"] else "trails") if open_round else ("won" if won else "lost")),
            "tier": tier, "playoff": True,
            "margin": margin, "opponent": opp,
        }
        if rnd:
            row["weekScoreMargin"] = week_margin
            me_home = next(m for m in facts["matchups"] if t["owner"] in (m["homeOwner"], m["awayOwner"]))["homeOwner"] == t["owner"]
            row["roundTotal"] = rnd["homeTotal"] if me_home else rnd["awayTotal"]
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
