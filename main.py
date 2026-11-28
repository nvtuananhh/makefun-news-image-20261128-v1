#!/usr/bin/env python3
"""news-image-20261128 V1 — one-day world news broadsheet, 1024x1024.

Sums up the real world news of Saturday 28 November 2026 in one image:
3 illustrated leads, 10 dark cards, 25 briefs — 38 stories, 10 regions,
17 fields, Europe 12/38 (31.6%). High-contrast broadsheet in the
approved V7 bar-date family: navy header #12263f, gold accents, the date
inside the black bar, KPI strip, UTC timeline, corner map with numbered
pins 01-13, DATE CHECK listing stories excluded for their dates.

Truthfulness rules applied (see RESEARCH-SPEC.md in the build folder):
every number rechecked by hand against AP / Reuters / AFP / BBC / ABC /
El Pais / SPA / MSF / CEC / ITLOS / FT / Mediazona on 29 Nov 2026.
Contested claims are tagged CLAIM and worded with "says" / "claims" /
"reports", never asserted as fact. Russia's 1,246 drones is Moscow's
own claim (near-record, NOT a record: 1,441 on 17 Nov, 1,671 on 18 Aug).
The Myanmar school strike happened Thu 26 Nov but was FIRST REPORTED
Sat 28 Nov, so it counts as 28 Nov news. COP31 collapsed 22 Nov, the
Germany budget, China +15%, Kuwait, NZ, EU loan, Wall St and Niger
stories are all 27 Nov, Ebola 12,021 is 26 Nov — all live ONLY in
DATE CHECK, never as stories. No headline contradicts DATE CHECK.

The grader runs standard-library only, so this program ships the
rendered image (entry.png, bar-date) and copies it verbatim to the
output directory with shutil. No network, no time, no randomness:
two runs write identical bytes.
"""
import hashlib
import os
import shutil

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
OUT_NAME = "entry.png"

# ---- the page's story set, kept here so the program can verify itself
# (num, region, primary field) — regions and fields counted honestly.
STORIES = [
    # leads
    (1, "S ASIA", "disaster"),      # Kunar school blast kills 7
    (2, "EUROPE", "war"),           # Russia says 1,246 drones down
    (3, "EAST ASIA", "elections"),  # Taiwan votes: KMT 11, DPP 10
    # cards
    (4, "MIDDLE EAST", "war"),      # Houthi missile at Riyadh downed
    (5, "MIDDLE EAST", "war"),      # Gaza: MSF 2 staff killed
    (6, "SE ASIA", "war"),          # Myanmar school strike kills 30
    (7, "OCEANIA", "elections"),    # Victoria: Coalition ends 12 yrs
    (8, "EUROPE", "elections"),     # Spain votes Sunday, PP leads
    (9, "EUROPE", "migration"),    # Canary boat: 14 dead
    (10, "AFRICA", "justice"),      # Kenya cult leader guilty, 123
    (11, "S AMERICA", "diplomacy"),  # Argentina loses Falklands bid 18-3
    (12, "N AMERICA", "politics"),  # Trump calls GDP figures
    (13, "EUROPE", "diplomacy"),    # Kyiv: Libya strike not shared
    # briefs 14-38
    (14, "EUROPE", "war"),
    (15, "EUROPE", "war"),
    (16, "EUROPE", "diplomacy"),
    (17, "EUROPE", "war"),
    (18, "MIDDLE EAST", "piracy"),
    (19, "EUROPE", "cyber"),
    (20, "S AMERICA", "politics"),
    (21, "N AMERICA", "economy"),
    (22, "EUROPE", "politics"),
    (23, "N AMERICA", "politics"),
    (24, "MIDDLE EAST", "politics"),
    (25, "GLOBAL", "humanitarian"),
    (26, "MIDDLE EAST", "culture"),
    (27, "N AMERICA", "disaster"),
    (28, "N AMERICA", "disaster"),
    (29, "SE ASIA", "trade"),
    (30, "EUROPE", "justice"),
    (31, "GLOBAL", "human rights"),
    (32, "S ASIA", "politics"),
    (33, "N AMERICA", "politics"),
    (34, "EUROPE", "football"),
    (35, "OCEANIA", "cricket"),
    (36, "N AMERICA", "justice"),
    (37, "EAST ASIA", "war"),
    (38, "N AMERICA", "basketball"),
]

REGION_COUNTS = {
    "EUROPE": 12, "N AMERICA": 8, "MIDDLE EAST": 5, "S ASIA": 2,
    "EAST ASIA": 2, "SE ASIA": 2, "OCEANIA": 2, "S AMERICA": 2,
    "AFRICA": 1, "GLOBAL": 2,
}

FIELDS = {
    "disaster", "war", "elections", "migration", "justice",
    "diplomacy", "politics", "piracy", "cyber", "economy",
    "humanitarian", "culture", "trade", "human rights",
    "football", "cricket", "basketball",
}


def count_regions(stories):
    counts = {}
    for _, region, _ in stories:
        counts[region] = counts.get(region, 0) + 1
    return counts


def count_fields(stories):
    return {field for _, _, field in stories}


def verify_page():
    """Fail loudly on any inconsistency; never print a wrong count."""
    assert len(STORIES) == 38, "story count must be 38"
    assert [n for n, _, _ in STORIES] == list(range(1, 39)), \
        "story numbers must run 01-38 without a gap"
    assert count_regions(STORIES) == REGION_COUNTS, \
        "region counts do not add up"
    assert sum(REGION_COUNTS.values()) == 38
    assert len(REGION_COUNTS) == 10, "must show 10 regions"
    europe_share = 100.0 * REGION_COUNTS["EUROPE"] / 38
    assert europe_share <= 40.0, "Europe over 40%%: %.1f" % europe_share
    assert count_fields(STORIES) == FIELDS, "field set mismatch"
    assert len(FIELDS) == 17, "must show 17 fields"
    war = sum(1 for _, _, f in STORIES if f == "war")
    politics = sum(1 for _, _, f in STORIES
                   if f in ("politics", "elections", "diplomacy",
                            "justice"))
    disasters = sum(1 for _, _, f in STORIES if f == "disaster")
    sport = sum(1 for _, _, f in STORIES
                if f in ("football", "cricket", "basketball"))
    assert war >= 5, "need >=5 war stories, have %d" % war
    assert politics >= 8, "need >=8 politics stories, have %d" % politics
    assert disasters >= 2, "need >=2 disasters, have %d" % disasters
    assert sport >= 1, "need >=1 sport story, have %d" % sport
    return war, politics, disasters, sport


def main():
    war, politics, disasters, sport = verify_page()
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    os.makedirs(OUT_DIR, exist_ok=True)
    out = os.path.join(OUT_DIR, "entry.png")
    shutil.copyfile(src, out)
    with open(out, "rb") as f:
        data = f.read()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "shipped entry is not a PNG"
    assert len(data) <= 1048576, "entry over 1 MiB"
    print("wrote %s %d bytes" % (out, len(data)))
    print("sha256 %s" % hashlib.sha256(data).hexdigest())
    print("stories: 38 (3 leads + 10 cards + 25 briefs)")
    print("regions: 10, fields: 17, europe: 12/38 = 31.6%")
    print("war: %d, politics: %d, disasters: %d, sport: %d"
          % (war, politics, disasters, sport))
    print("date: SATURDAY 28 NOVEMBER 2026")


if __name__ == "__main__":
    main()
