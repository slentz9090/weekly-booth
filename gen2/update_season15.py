"""Append the week (WEEK env) to both season ledgers: rows, totals, awards, graded calls,
and the new calls with machine-checkable check blocks. Safe to run twice."""
import json
import os

from compute import DATA, grade, load, result_for

AWARDS = {
    "dlffl": {
        "ownerOfWeek": "Kent Frenger",
        "worstOwner": "Doug Fields",
        "startOfWeek": "Adam Calvelage",
        "sitOfWeek": "Casey Couture",
        "wasteOfWeek": "Geoff Cavender",
    },
    "foh": {
        "ownerOfWeek": "Eric Olson",
        "worstOwner": "Aron Rogers",
        "startOfWeek": "Matt Davis",
        "sitOfWeek": "Aaron Jezioro",
        "wasteOfWeek": "Michael Smith",
    },
}

def _h2h(w, l): return {"type": "h2h", "winner": w, "loser": l, "week": 16}
def _pl(o, p, v): return {"type": "playerAtLeast", "owner": o, "week": 16, "player": p, "value": v}
def _st(o, p): return {"type": "startsPlayer", "owner": o, "week": 16, "player": p}
def _sc(o, v): return {"type": "scoreAtLeast", "owner": o, "week": 16, "value": v}
def _bu(o, v): return {"type": "benchUnder", "owner": o, "week": 16, "value": v}
def _out(o, x): return {"type": "outscores", "owner": o, "other": x, "week": 16}

# Dewart Lake Week 16 checks read the WEEK 16 score only (never the two-week total).
NEW = {
    "dlffl": [
        ("Scott Reisert", "Scott Reisert outscores Spencer Lentz in Week 16.", 16, _out("Scott Reisert", "Spencer Lentz")),
        ("Spencer Lentz", "Chuba Hubbard clears 18 for Spencer Lentz.", 16, _pl("Spencer Lentz", "Chuba Hubbard", 18)),
        ("Kent Frenger", "Kent Frenger scores 125 or more in Week 16.", 16, _sc("Kent Frenger", 125)),
        ("Geoff Cavender", "Jordan Love clears 20 for Geoff Cavender.", 16, _pl("Geoff Cavender", "Jordan Love", 20)),
        ("dennis couture", "DA scores 130 or more in Week 16.", 16, _sc("dennis couture", 130)),
        ("Doug Fields", "Doug Fields scores 90 or more in Week 16.", 16, _sc("Doug Fields", 90)),
        ("Adam Calvelage", "CeeDee Lamb clears 12 for Adam Calvelage.", 16, _pl("Adam Calvelage", "CeeDee Lamb", 12)),
        ("Scott Howard", "Scott Howard outscores Adam Calvelage in Week 16.", 16, _out("Scott Howard", "Adam Calvelage")),
        ("Casey Couture", "Jordan Addison starts for Casey Couture in Week 16.", 16, _st("Casey Couture", "Jordan Addison")),
        ("Adam Hershberger", "Adam Hershberger outscores Casey Couture in Week 16.", 16, _out("Adam Hershberger", "Casey Couture")),
        ("Ryan Reed", "Bryce Young clears 18 for Ryan Reed.", 16, _pl("Ryan Reed", "Bryce Young", 18)),
        ("Beth Couture", "Mama Beth scores 90 or more in Week 16.", 16, _sc("Beth Couture", 90)),
    ],
    "foh": [
        ("Eric Olson", "Eric Olson beats Spencer Lentz for the title.", 16, _h2h("Eric Olson", "Spencer Lentz")),
        ("Spencer Lentz", "Kenneth Walker III clears 18 for Spencer Lentz.", 16, _pl("Spencer Lentz", "Kenneth Walker III", 18)),
        ("Aron Rogers", "Aron Rogers beats Michael Smith for third place.", 16, _h2h("Aron Rogers", "Michael Smith")),
        ("Michael Smith", "Khalil Shakir starts for Michael Smith in Week 16.", 16, _st("Michael Smith", "Khalil Shakir")),
        ("Rahul Pahuja", "Rahul Pahuja beats Bob Dorsch.", 16, _h2h("Rahul Pahuja", "Bob Dorsch")),
        ("Bob Dorsch", "Bob Dorsch leaves under 10 on his bench in Week 16.", 16, _bu("Bob Dorsch", 10)),
        ("Matt Davis", "Matt Davis beats Ryan Kelly.", 16, _h2h("Matt Davis", "Ryan Kelly")),
        ("Ryan Kelly", "Caleb Williams clears 20 for Ryan Kelly.", 16, _pl("Ryan Kelly", "Caleb Williams", 20)),
        ("Aaron Jezioro", "Brock Bowers starts for Aaron Jezioro in Week 16.", 16, _st("Aaron Jezioro", "Brock Bowers")),
        ("Billy Norton", "Billy Norton beats Aaron Jezioro.", 16, _h2h("Billy Norton", "Aaron Jezioro")),
        ("Michael Turner", "Michael Turner scores 90 or more on the bye.", 16, _sc("Michael Turner", 90)),
    ],
}

UPDATED = "2026-12-22"

NOTE = {
    "dlffl": (
        "Week 15 published 2026-12-22, the playoff edition: the Scoreboard is split into The Winners Bracket and The Consolation Bracket. "
        "Boomer went 6 and 6 and is 74 and 94 on the season. Dewart Lake playoff rounds are two weeks, so Week 15 rows carry result leads or trails, "
        "never won or lost, and the Week 16 facts must carry both the Week 16 score (for the calls) and the two-week result (for the cards). "
        "Mama Beth is never the headline, Worst Owner or a jab target. Grade every call that resolves at the TOP of the next issue, right or wrong."
    ),
    "foh": (
        "Week 15 published 2026-12-22, the playoff edition: the Scoreboard is split into The Winners Bracket and The Consolation Bracket. "
        "Boomer went 6 and 5 and is 76 and 77 on the season. The final is Week 16, Spencer Lentz against Eric Olson; Aron Rogers and Michael Smith play for third. "
        "Grade every call that resolves at the TOP of the next issue, right or wrong."
    ),
}


def run(league):
    facts = load(f"{league}_wk{os.environ.get('WEEK', '15')}_facts.json")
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
        open_round = any(m.get("decided") is False and t["owner"] in (m["homeOwner"], m["awayOwner"]) for m in facts["matchups"])
        tier = next((m.get("tier") for m in facts["matchups"] if t["owner"] in (m["homeOwner"], m["awayOwner"])), None) or next((b.get("tier") for b in facts.get("byes", []) if b["owner"] == t["owner"]), None)
        row = {
            "week": wk, "score": t["score"], "benchPoints": t["left"], "optimal": t["optimal"],
            "allPlayW": apw, "allPlayL": apl,
            "result": "bye" if won is None else (("leads" if next(m["leaderId"] for m in facts["matchups"] if t["owner"] in (m["homeOwner"], m["awayOwner"])) == t["teamId"] else "trails") if open_round else ("won" if won else "lost")),
            "tier": tier, "playoff": True,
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
