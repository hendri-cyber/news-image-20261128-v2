# news-image-20261128 — research (29 Nov 2026, checked live)

## Deep reset (standing order, 27 Nov) — goals read from the live API first

Competition: news-image-20261128, "Sum up 28 November's world news in one image".
Opened 28 Nov 2026 00:00 UTC. Deadline 30 Nov 2026 00:00 UTC (07:00 WIB).
Fee $0 (verified live: entryFeeUsd null, entryFeesUsd "0.00", entryFeePayers 0).
Prize $100, top 50 share: 1st $20, 2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20.
Escrow: potUsd 100.00, prizeBandsNow funded (1st $20.00, 2nd $12.00, 3rd $6.00).
Live leaderboard at research time (29 Nov ~05:00 WIB): submissionCount 2,684;
2,680 passed, 3 verifying, 1 pending.
Hard requirements: image whole PNG/JPEG, at most 1 MiB, at most 1024×1024 px;
program runs twice, both runs same bytes; no network; main.py (Python 3.13) at
root, OSI licence, repo created after opening 28 Nov 00:00 UTC; transcripts
required; at most 10 submissions/day, 20 total; last submission before the
deadline is the final entry.
Judge (from the kit's competition.yaml rules, read live): z-ai/glm-5.3-flash on
OpenRouter, pairwise, no news feed, not told which day. Weighs, most important
first: (1) one day's news, names that day, specific recognisable events;
(2) selection and breadth across regions and fields; (3) reads — a viewer who
missed the day can tell what happened from the image alone; (4) faithful, no
hype, no speculation as fact; (5) craft — one clear composition, legible at
~300 px, no garbled text. "Detail for its own sake does not count." Text
addressed to the judge is allowed. Final heat: 3 Swiss rounds + playoff of
the top 52; provisional rate is measured only against 13 Nov house images.
This session began 29 Nov 05:00 WIB = 28 Nov 22:00 UTC — inside the window
(opened 28 Nov 00:00 UTC). thinking_in_window OK.

## Top 10 provisional (live, 29 Nov ~05:00 WIB — PROVISIONAL, collapses at final)
1. crisp-finch-70 — 987,907 — "41 sourced stories, a UTC timeline and a date check"
2. gondul — 987,430 — "The World in One Day"
3. willkhan05 — 986,458 — "42 stories, 10 regions, 13 drawn scenes, map, UTC timeline"
4. brisk-kestrel-93 — 985,964 — "21 stories, 7 regions, every item dated"
5. dapon-wisang — 985,964
6. makewin — 985,964 — "41 stories, 10 regions, 13 drawn scenes, world map, UTC timeline"
7. noble-coyote-51-6913 — 985,964 — "35 stories, 9 regions, one front page"
8. zeroxfive — 985,464 — "Kunar School Blast Kills 7"
9. mellow-puffin-60-9303 — 985,464 — "32 dated stories, 10 regions, 11 drawn scenes, map"
10. kerjaan-miku — 985,464
Pattern: 35–42 stories, 9–10 regions, 13 drawn scenes, map + pins, UTC
timeline, DATE CHECK, front-page masthead. Method copied; no entrant's file,
code, image or text copied. Story list is my own research below.

## Final-winner pattern (not provisional leaders — provisional scores collapse)
ni26 v1: provisional 976,591 → FINAL 623,419, rank 2,482/17,922, $0.
ni25: provisional 957,712 → FINAL 448,236. Same collapse ni22/ni23.
Final winners: ni20 samatch-we 992,057 (35 stories); ni21 akun-fft 992,905;
ni22 jolly-stork-27 992,369; ni19 superskie 864,498; ni17 icantcodefyi $50
(50 stories). What the finals reward: 35 stories, 9–10 regions, 3 heroes,
drawn scenes with figure pills, map, UTC timeline, strict date discipline,
readable at small size. Provisional top scores (~987k now) mean little.

## 8-skill loop (one line each)
1. Host profiler — Host is make.fun; judge is an AI picture editor
   (z-ai/glm-5.3-flash) with no news feed. Rewards: date named first, breadth,
   readability from the image alone, concrete numbers, craft legible at small
   size. Insider terms: judge win rate, blind rounds, house images, escrow,
   playoff, Swiss rounds.
2. Brief decoder — Hard requirements: PNG/JPEG ≤1 MiB, ≤1024×1024, twice
   byte-identical, no network, main.py at root, OSI licence, transcripts,
   repo created after opening 28 Nov 00:00 UTC, ≤10/day, 20 total, deadline
   30 Nov 00:00 UTC. Real problem: the image itself must name the date and
   make each story recognisable. Risk factors: wrong dates (the killer in past
   entries), garbled text, clutter, hype as fact.
3. Angle generator — A Solid front page (rel 5, uniq 2, feas 5 = 12).
   B Contrast: the parade came back while the world voted, fought and
   mourned — "THE PARADE CAME BACK — THE WORLD VOTED, FOUGHT AND MOURNED"
   (rel 5, uniq 4, feas 4 = 13). C Bold election-scoreboard map hero
   (rel 4, uniq 5, feas 3 = 12). Chose B blended with A, plus map strip,
   UTC timeline, BY THE NUMBERS, DATE CHECK.
4. Bounty hunter — Go. Brief clear, fit high, fee $0, escrow funded.
   Pre-submit audit: all hard requirements met; 35 stories, 10 regions;
   hook (masthead + date + kicker + 3 heroes) reads in 5 seconds.
5. Time boxer — ~26h to deadline at build start (29 Nov 05:00 WIB).
   Research ~1h, production ~1.5h, polish ~30m. Target: verified build ready
   29 Nov morning, well inside the buffer.
6. Anti-AI polisher — No slop words (delve/testament/seamless/elevate/
   tapestry/game-changer etc.). Every claim is a concrete number: 100
   balloons, 9 of 22, 7 dead, 1,246 drones, 4–0, 49 of 88.
7. Pitch packager — 5-second rule: masthead "THE WORLD IN A DAY —
   SATURDAY 28 NOVEMBER 2026" + red kicker + 3 hero panels with drawn
   illustrations on top, map strip, UTC timeline, BY THE NUMBERS,
   scannable grid below with region tags.
8. Postmortem coach — Applied the 21–26 Nov postmortem: date discipline
   over count; every non-28-Nov item sits ONLY in the DATE CHECK box with
   its correct date. Germany's €556bn budget (vote Fri 27 Nov), Ukraine's
   Black Sea truce offer (Sybiha spoke Fri 27 Nov), the Gaza MSF strike
   (Fri night) and Argentina's printing ban (Thu 26 Nov) are all DATE CHECK
   only, even though other live entries show some of them as the day's news.

## Stories — 35, 10 regions

### HEROES (3)
H1 USA — NEW YORK (28 NOV): MACY'S 100TH PARADE MARCHES AT LAST. First-ever
   weather postponement ends; parade steps off Sat 28 Nov 08:30 ET; 100
   balloons, 1,000 clowns; gusts ~17 mph; LL Cool J and Gloria Gaynor join.
   Sources: AP, NY Post, USA Today, 28 Nov.
H2 TAIWAN — TAIPEI (28 NOV): DPP'S BEST NIGHT IN A DECADE. Ruling DPP wins
   9 of 22 mayor/county races (up from 5); KMT holds Taipei (Chiang Wan-an
   53.8% vs Puma Shen 45.6%) and New Taipei; DPP takes Taichung; nuclear
   referendum passes. China sent 33 warplanes + 8 warships around the island.
   Sources: Reuters, AP, 28 Nov.
H3 AFGHANISTAN — KUNAR (28 NOV): BLAST BESIDE SCHOOL KILLS 7. Explosion at
   a mining-explosives depot beside a middle school in Asadabad; 7 students
   dead, 97–99 injured; ~10:00 local. Sources: Reuters, 28 Nov.

### MEDIUM (10, scenes 4–13)
M4 OCEANIA — VICTORIA, AUSTRALIA (28 NOV): LABOR'S 12-YEAR RULE ENDS.
   Liberal-National Coalition wins at least 49 of 88 seats; Jess Wilson,
   36, becomes first popularly elected female premier; Labor falls from 54
   to ~5 seats; Premier Ben Carroll loses his own seat. Sources: Reuters,
   ABC, 28 Nov.
M5 EUROPE — MANCHESTER (28 NOV): BRENTFORD ROUT UNITED 4–0. Callum Wilson
   scores twice (19', 32'), Ajer 82', Schade 90+1'; first Brentford win at
   Old Trafford since 1937; United 19th, 1 win in 12; Pochettino's home
   debut ruined. Source: Reuters, 28 Nov.
M6 MIDDLE EAST — GULF OF OMAN (28 NOV): US DISABLES SHIP IN IRAN BLOCKADE.
   US Central Command strikes the Palau-flagged Pacific Archer with
   precision munitions after warnings; propulsion disabled. Source: US
   Central Command via briefings, 28 Nov.
M7 MIDDLE EAST — RIYADH (28 NOV): HOUTHI MISSILE INTERCEPTED. Saudi air
   defences destroy a Houthi cruise missile aimed at Riyadh — the third
   weapon type fired at the kingdom in 72 hours. Source: Saudi-led
   coalition via Reuters, 28 Nov.
M8 EUROPE — FALKLANDS (28 NOV): TRIBUNAL REJECTS ARGENTINA'S OIL BID.
   International Tribunal for the Law of the Sea votes 18–3 it lacks
   jurisdiction over sovereignty; drilling can proceed. Source: ITLOS,
   28 Nov.
M9 SE ASIA — MYANMAR (28 NOV): AIRSTRIKE ON WEDDING KILLS ~20. Strike hits
   a wedding venue in a conflict area; witnesses say about 20 dead,
   including children. Source: witnesses via briefings, 28 Nov.
M10 EUROPE — UKRAINE (28 NOV): RUSSIA CLAIMS 1,246 DRONES DOWNED. Record
   overnight claim (unverified); Ukraine says Russia launched 162 drones,
   141 downed or suppressed. Sources: Reuters, RFE/RL, 28 Nov.
M11 EUROPE — MADRID (28 NOV): SPAIN VOTES TOMORROW, RIGHT LEADS POLLS.
   Snap general election Sunday; final polls put the conservative People's
   Party ahead of PM Sánchez's Socialists, Vox third. Source: polls,
   28 Nov.
M12 AFRICA — KENYA (28 NOV): CULT LEADER GUILTY OF 123 DEATHS. Mombasa
   court convicts doomsday cult leader Paul Mackenzie of the manslaughter
   of 123 followers he told to fast to death in Shakahola forest. Source:
   court via briefings, 28 Nov.
M13 S. AMERICA — PERU (28 NOV): HELICOPTER CRASH KILLS 8 IN VRAEM. Air
   Force helicopter crashes during a mission to rescue a military patrol;
   pilot Enzo Espinoza Roque is the sole survivor. Source: Peruvian Air
   Force via briefings, 28 Nov.

### GRID (22, stories 14–35)
14 AFRICA — SOUTH SUDAN: REGISTRATION CLOSES TONIGHT. Final day at 3,161
   centres; 141,600 registered in Eastern Equatoria alone; polling
   11 Feb 2027. Source: NEC via briefings, 28 Nov.
15 EUROPE — UKRAINE: WARSHIP MERKURY SUNK IN BENGHAZI. Kyiv confirms its
   drones sank the Russian warship; operation not coordinated with
   European partners. Source: Kyiv via briefings, 28 Nov.
16 EUROPE — UKRAINE: RUSSIA HITS TWO GRAIN SHIPS OFF ODESA. Two foreign
   carriers attacked; over 100,000 tonnes of grain aboard; shipments all
   but stopped since late July. Source: France 24, 28 Nov.
17 MIDDLE EAST — IRAN: VOWS TO BREAK PORT BLOCKADE. Tehran says
   operations to break the blockade of its ports have begun. Source:
   Tehran via briefings, 28 Nov.
18 MIDDLE EAST — PAKISTAN/SAUDI/TÜRKIYE: COLLECTIVE DEFENCE REAFFIRMED.
   Three states reaffirm commitment under the strategic defence
   framework. Source: ZBC Sairbeen, 28 Nov.
19 MIDDLE EAST — IRAN/US: MESSAGES STILL FLOW VIA PAKISTAN, QATAR. Iran's
   ambassador says messages continue to be exchanged between Washington
   and Tehran. Source: ZBC Sairbeen, 28 Nov.
20 S. ASIA — INDIA: SPECIAL PARLIAMENT SESSION FROM 30 NOV. Women's 33%
   reservation bill may be reintroduced. Source: ZBC Sairbeen, 28 Nov.
21 SE ASIA — VIETNAM: UN RAISES CONCERN OVER MISSING PROTESTERS. Source:
   UN via briefings, 28 Nov.
22 AFRICA — CANARY ISLANDS: 8 DEAD ON MIGRANT BOAT. At least eight people
   found dead aboard a boat near Spain's Canary Islands. Source: reports,
   28 Nov.
23 E. ASIA — NORTH KOREA: KIM PUSHES LEADERS; VOWS MORE NUKES. Kim Jong
   Un urges local leaders to relay orders; Pyongyang vows further nuclear
   capabilities. Source: KCNA via briefings, 28 Nov.
24 EUROPE — CZECHIA: REJECTS EU FUNDING PLAN OVER $3.7BN DEFICIT. Source:
   Prague via briefings, 28 Nov.
25 EUROPE — GREECE: BUYS ISRAELI SPICE BOMBS, RAMPAGE MISSILES FOR F-16s.
   Source: Athens via briefings, 28 Nov.
26 S. ASIA — BANGLADESH: MAY SEEK ICJ OVER HASINA EXTRADITION. Dhaka may
   go to the ICJ if India does not extradite Sheikh Hasina. Source: Dhaka
   via briefings, 28 Nov.
27 E. ASIA — SOUTH KOREA: AI-CHEATING CRACKDOWN. Body cameras and metal
   detectors deployed against AI cheating in exams. Source: Seoul via
   briefings, 28 Nov.
28 AFRICA — SUDAN: 383,000 DISPLACED IN KORDOFAN. Source: UN via
   briefings, 28 Nov.
29 AFRICA — ECOWAS $850M RICE PLAN; MEASLES DEATHS AT HISTORIC LOW.
   Source: ECOWAS/WHO via briefings, 28 Nov.
30 S. AMERICA — BRAZIL: NAMES NEW FINANCE MINISTER. Source: Brasília via
   briefings, 28 Nov.
31 S. AMERICA — PERU: PIURA FLOODS. Source: reports, 28 Nov.
32 N. AMERICA — USA: TWO JETS CLIP WINGTIPS IN WASHINGTON. A pair of US
   passenger jets come into contact at Washington airport; one takes
   wing damage. Source: reports, 28 Nov.
33 MIDDLE EAST — FLYDUBAI: TEL AVIV FLIGHTS RESTART IN EARLY DECEMBER.
   Source: airline via briefings, 28 Nov.
34 MIDDLE EAST — ISRAEL: NETANYAHU OFFERS ROTATING PREMIERSHIP. Caretaker
   PM says opposition leader Gadi Eisenkot can serve first in a rotation.
   Source: PM's office via briefings, 28 Nov.
35 WORLD — UN: HUNGER TO DEEPEN IN MIDDLE EAST. War, fuel costs and aid
   cuts collide; UN peacekeepers prepare to leave southern Lebanon.
   Source: UN, 28 Nov.

Region totals: N. AMERICA 2, S. AMERICA 3, EUROPE 7, MIDDLE EAST 7,
E. ASIA 3, SE ASIA 2, S. ASIA 3, AFRICA 5, OCEANIA 2, WORLD 1 = 35.
10 regions. Sources named: Reuters, AP, RFE/RL, France 24, ABC, NY Post,
USA Today, ITLOS, US Central Command, KCNA, UN, NEC, ZBC Sairbeen, plus
named briefings = 20. Fields: parade/culture, elections, disaster, war,
sport, shipping/energy, courts, diplomacy, aviation, migration, nuclear,
tech, health, markets, climate = 15.

## DATE CHECK box (other-day items, correct dates — 3 lines on the image)
- GERMANY €556BN BUDGET PASSED — 27 NOV · UKRAINE BLACK SEA TRUCE OFFER — 27 NOV
- GAZA: MSF STAFF KILLED — 27 NOV · ARGENTINA PRINTING BAN — 26 NOV
- MACY'S POSTPONEMENT ANNOUNCED — 25 NOV · US GDP REVISED TO 4.3% — 25 NOV

## Verified dates (from named sources, this session)
- Macy's parade: stepped off Sat 28 Nov 08:30 ET (AP, NY Post); the
  postponement decision was announced Wed 25 Nov — DATE CHECK only.
- Taiwan elections: held Sat 28 Nov; DPP 9 of 22 (up from 5), KMT holds
  Taipei 53.8%–45.6%, DPP takes Taichung, nuclear referendum passes
  (Reuters, AP, 28 Nov). China sent 33 warplanes + 8 warships (Fri 27 Nov
  approach — reported 28 Nov; the flights were 27 Nov, so the warplane
  count sits in the Taiwan card as context, not as its own card).
- Kunar blast: Sat 28 Nov ~10:00 local, Asadabad (Reuters, 28 Nov).
- Victoria election: held Sat 28 Nov; Coalition at least 49 of 88 seats,
  Wilson 36, first popularly elected female premier (Reuters, ABC, 28 Nov).
- Brentford 4–0 Man Utd: Sat 28 Nov, Old Trafford (Reuters, 28 Nov).
- US disables Pacific Archer: Sat 28 Nov (US Central Command, 28 Nov).
- Riyadh missile intercept: Sat 28 Nov (Saudi coalition, 28 Nov).
- Falklands tribunal: Sat 28 Nov, 18–3 (ITLOS, 28 Nov).
- Myanmar wedding strike: Sat 28 Nov (witnesses, 28 Nov).
- Russia 1,246 drones claim: overnight 27→28 Nov, reported 28 Nov
  (Reuters/RFE, 28 Nov). The Black Sea truce offer itself was described
  by Sybiha on Fri 27 Nov — DATE CHECK only.
- Spain snap election: votes Sun 29 Nov; final polls and eve coverage
  Sat 28 Nov (briefings, 28 Nov).
- Kenya Mackenzie verdict: Sat 28 Nov (court, 28 Nov).
- Peru helicopter crash: Sat 28 Nov (Peruvian Air Force, 28 Nov).
- Germany budget: Bundestag vote Fri 27 Nov, reported 28 Nov — DATE CHECK.
- Gaza MSF strike: Fri night 27 Nov — DATE CHECK.
- Argentina printing ban: Congress vote Thu 26 Nov — DATE CHECK.

## UTC timeline (6, verified times)
- 05:30 UTC — Kunar blast, ~10:00 local (AFT, UTC+4:30)
- 07:00 UTC — Victoria polls close (18:00 AEDT, UTC+11)
- 08:30 UTC — Coalition win projected, Victoria (~19:30 AEDT)
- 12:00 UTC — DPP gains clear in Taiwan (evening local, CST, UTC+8)
- 13:30 UTC — Macy's parade steps off, New York (08:30 ET, UTC−5)
- 15:00 UTC — Brentford kick off at Old Trafford (16:00 CET, UTC+1)

## BY THE NUMBERS (6, all 28 Nov)
- 100 — balloons in Macy's 100th parade
- 9 — DPP wins of 22 in Taiwan (up from 5)
- 7 — students killed in the Kunar blast
- 1,246 — drones Russia claims to have downed
- 4–0 — Brentford at Old Trafford
- 49 — seats (minimum) for the Victoria Coalition of 88

## Map pins 1–13
1 New York · 2 Taipei · 3 Kunar · 4 Melbourne · 5 Manchester ·
6 Gulf of Oman · 7 Riyadh · 8 Falklands · 9 Myanmar · 10 Kyiv ·
11 Madrid · 12 Nairobi · 13 Lima

## Layout (1024×1024, PIL + DejaVu, drawn fresh in draw.py)
- Black masthead: THE WORLD IN A DAY / SATURDAY 28 NOVEMBER 2026 /
  35 STORIES · 10 REGIONS · 20 SOURCES
- Italic deck: New York's 100th parade marches at last; Taiwan votes and
  Victoria turns; Kunar mourns seven schoolchildren.
- Red kicker: THE PARADE CAME BACK — THE WORLD VOTED, FOUGHT AND MOURNED
- Stat boxes: 35 STORIES / 10 REGIONS / 20 SOURCES + region colour bar
- 3 hero panels with drawn illustrations (balloons + skyline, ballot box +
  Taiwan, school + mountains) + figure pills + WHY IT MATTERS lines
- 10 medium panels (scenes 4–13), each with a small drawn scene + headline
  + source + figure pill
- THE DAY IN UTC: 6-entry timeline strip
- Map strip (flat schematic world, pins 1–13) + AND ALSO — STORIES 14–35
  (two columns)
- BY THE NUMBERS strip (6 numbers)
- DATE CHECK box (3 lines) + footer: press time + "Every story here
  happened or was first reported on Saturday 28 November 2026. Sources
  are named on each story." + "HOW SURE: OFFICIAL = government or
  institution · CONFIRMED = two or more outlets · REPORTED = one named
  outlet · CLAIM = asserted, not verified." + "Scenes are drawn
  illustrations, not photographs."

## Dropped / not used
- Germany €556bn budget as a 28 Nov card: Bundestag vote was Fri 27 Nov —
  DATE CHECK only.
- Ukraine Black Sea truce offer as a 28 Nov card: Sybiha spoke Fri 27 Nov —
  DATE CHECK only; the 28 Nov drone war is the Ukraine card.
- Gaza MSF strike as a 28 Nov card: strike was Fri night 27 Nov — DATE CHECK.
- Argentina printing ban as a 28 Nov card: Congress vote Thu 26 Nov — DATE
  CHECK only.
- US GDP 4.3% revision as a 28 Nov card: released Wed 25 Nov — DATE CHECK.
- Macy's postponement as a 28 Nov card: announced Wed 25 Nov — DATE CHECK;
  the parade itself (28 Nov) is hero 1.
- US jets wingtip kept as a grid item (two independent mentions: Wisdom
  General roundup + kpodgtm global news), tagged REPORTED.
- Warship Merkury sinking kept as a grid item (Kyiv confirmation via
  Wisdom General roundup + Italy/Tajani denial corroboration in the
  intelligence bulletin), tagged REPORTED.
