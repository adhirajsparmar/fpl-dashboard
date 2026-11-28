#!/usr/bin/env python3
"""Pulls FPL league data and rewrites data.json. Run by GitHub Actions."""
import json, time, urllib.request, datetime, sys

LEAGUE = 1300822
BASE = "https://fantasy.premierleague.com/api"
WEEKLY = {"Abhinav Gulati","Adesh Agarwal","Adhiraj Parmar","Amarnath Patnaik","Devanshu Adib",
          "Hamit Cheema","Kunal Rajput","Manan Gupta","Nishan Pandey","Nishant Ferris","Pranay Chand",
          "Raghav Bhambri","Rishav Mehta","Vikram Gill","Vikrant Singh","Viren Thapar"}

def get(path):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0 (fpl-dashboard)"})
    for i in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except Exception as e:
            if i == 2: raise
            time.sleep(2 * (i + 1))

def build(get=get, now=None):
    results, page = [], 1
    while True:
        j = get(f"/leagues-classic/{LEAGUE}/standings/?page_standings={page}")
        results += j["standings"]["results"]
        if not j["standings"]["has_next"]: break
        page += 1
    ev = get("/bootstrap-static/")["events"]
    finished = max(e["id"] for e in ev if e["finished"])
    cur = [e["id"] for e in ev if e["is_current"] and not e["finished"]]
    live = cur[0] if cur else None
    players = []
    for r in sorted(results, key=lambda r: r["entry"]):
        h = get(f"/entry/{r['entry']}/history/")["current"]
        n = max([e["event"] for e in h] + [0])
        gw = [None] * n
        for e in h:
            gw[e["event"] - 1] = [e["points"], e["event_transfers_cost"]]
        players.append({"id": r["entry"], "name": r["player_name"], "weekly": r["player_name"] in WEEKLY, "gw": gw})
        time.sleep(0.15)
    names = {p["name"] for p in players}
    missing = WEEKLY - names
    if missing: sys.exit(f"Weekly players missing from league: {sorted(missing)}")
    if len(players) < 30: sys.exit("Too few players returned; aborting")
    ist = (now or datetime.datetime.utcnow()) + datetime.timedelta(hours=5, minutes=30)
    return {"updated": ist.strftime("%Y-%m-%d %H:%M IST"), "finished": finished, "live": live, "players": players}

if __name__ == "__main__":
    d = build()
    try:
        old = json.load(open("data.json"))
        if d["finished"] < old.get("finished", 0): sys.exit("finished GW went backwards; aborting")
        if old["players"] == d["players"] and old["finished"] == d["finished"] and old["live"] == d["live"]:
            print("No change"); sys.exit(0)
    except FileNotFoundError:
        pass
    json.dump(d, open("data.json", "w"), separators=(",", ":"), ensure_ascii=False)
    print("Updated: finished", d["finished"], "live", d["live"])
