> **OUT OF DATE. Physics Pop Clash now runs from newpage/RUNBOOK_PPC.md. Use this file only for the physics/ renderers it describes.**

> **RELAUNCH AS PHYSICS POP CLASH (PPC), SETUP ONLY (Carter, Dec 21, 2026).** Profile picture options are in newpage/brand/. This page is coming back on the TikTok and Instagram that used to be his Underdog accounts. The old the.ball.league account and Buffer channel are not used. Do NOT make or post videos for it until Carter says go. `physics/page.json` stays `enabled: false` until then.
> - Theme: pop culture (music, artists, movies, apps, brands, games, food, some teams). Be creative, try many formats, keep what gets views.
> - Carter gives the ideas. Send ideas as text and get his OK before rendering anything new.
> - NEVER use gods, idols, mythology or anything religious.
> - Real people are always their face, from a PNG he sent. Copyrighted characters are not drawn.
> - No ElevenLabs. Every video over 1 minute.
> - New formats ready in `newpage/`: String Steal (`strings.py`, brands via CFG=configs/string_apps.json), plain-arena territory (`pop_turf.py`).

# The Ball League: second page runbook (pure physics, no sports framing)

Carter's second TikTok page. Handle and Buffer channel live in `physics/page.json`. If `enabled` is false, skip this page entirely.
Runs inside the same daily batch as Sports Ball Breakout: 3 videos a day (from Dec 8; was 2), listed in the SAME morning message, scheduled after the SAME single POST reply.

## What goes on this page (Carter, Dec 7: "switch it up")
- **Roster league:** 8 original characters drawn in code (`physics/chars.py`: BLAZE, TIDE, ZAP, MOSS, DUKE, COCO, FROST, PEBBLE). Records, the crown, a Sunday championship. The recurring story.
- **Flags:** countryball style, the flag on the ball with eyes. Use rivalries and countries in the news. 70+ countries by name in `physics/entities.py` (COUNTRIES), any other by ISO code via "entities".
- **Companies:** the company NAME on a ball in its brand color. Never a logo. (Nike vs Adidas, Coke vs Pepsi, McDonald's vs Burger King, Apple vs Samsung...)
- **Music artists / real people (Carter, Dec 9):** FACE balls only, never a name ball ("that doesn't even mean anything"). Before using a person, ask Carter for their PNG in the morning message and use it once he sends it (save to `library/people/<name>.png`). No PNG = don't use that person that day. Only in turf, race or escape (no swords on real people). Mark them `"person": true` in entities; the renderer refuses swords for them.
- **Sports teams:** once in a while, from the existing library logos. Rare, since Sports Ball Breakout covers sports.
- **Never:** politicians or political figures, photos of real people Carter didn't send, logos of companies, copyrighted characters.
- Pick what is relevant right now (news, trends, a release, a big rivalry). Research once per day, in the same research pass as page 1.

## Brand battles (Carter, Dec 7: "crush it")
- Logos: `library/logos/simple/` (Simple Icons, ~3,470 brands, one-color logo on the brand-color ball) plus `library/logos/vlz/` (VectorLogoZone, ~1,080 extra brands Simple Icons lacks, full-color logo on a white ball). Lookup order: Carter's custom PNGs, then Simple Icons, then VectorLogoZone. Any brand name in a config auto-resolves to its logo ball (logo on its brand color); `python3 -c "import sys; sys.path.insert(0,'physics'); import entities as E; print(E.logo_lookup('Toyota'))"` checks one.
- Categories to rotate through the open slots: fast food, car brands, athletic wear, social media apps, streaming, sports leagues, sodas/drinks, tech, gaming consoles, airlines, plus flags. Pick matchups people actually argue about (Nike vs Adidas, Toyota vs Honda, TikTok vs Instagram).
- Every ball in a video uses the same kind: all logos (any logo source is fine together), or all name balls. No mixing logos with name balls.
- Colors must be easy to tell apart: no two balls with near-identical colors (e.g. KFC, Wendy's and Chick-fil-A are all red). Swap a brand or pick a different set.
- Known gaps in the logo set (ask Carter for PNGs, mention them in the morning message): Kroger, Publix, Aldi, Whole Foods, Trader Joe's, CVS, Walgreens, Wendy's, Chick-fil-A, Popeyes, Subway, Domino's, Pizza Hut, Chipotle, NFL, NASCAR, Lululemon, Asics, Converse, Vans, Dodge, Lexus, Mercedes. Carter's own logos go in `library/logos/custom/<name>.png` (lowercase letters/digits, e.g. `walmart.png`, `chickfila.png`). They are picked up automatically by name, override Simple Icons, and draw full-color on a white ball.
- Races need real lead swaps: the renderer only takes seeds where at least 3 balls lead for 3+ seconds and the winner leads under 55% of the race.

## Daily slots (`python3 physics/league.py plan YYYY-MM-DD` prints the default)
- Slot 1 (12:00 PM ET): roster league game, 1v1, alternating TURF and SWORD DUEL. Counts in W-L.
- Slots 2 (3:30 PM ET) and 3 (8:00 PM ET): OPEN slots, never the same subject or format on the same day. The plan suggests a subject (flags, companies, artists, roster) and a format (escape, race, turf). Pick the actual balls.
- Sunday: slot 1 CHAMPIONSHIP sword duel between the top 2 records (winner wears the crown all week), slot 2 all-8 ROYALE, slot 3 open (default flag escape).
- These are defaults for week 1. After that, the performance loop below decides the mix.
- Winners are never picked: every video uses `"winner": "any"` / `"result": "any"`; the first fair seed that passes the length and closeness checks decides it.

## Formats (1080x1920, 60fps, run from the repo root)
- `physics/turf.py`: TURF WAR, 2 balls. "WHATEVER YOU TOUCH TURNS YOUR COLOR | MOST AT 0:00 WINS". Template `configs/turf_blaze_tide.json`.
- `physics/duel.py`: SWORD DUEL (2 balls, `grow` 7) or ROYALE (3 to 8). Templates `duel_zap_moss.json`, `royale_all8.json`. No real people.
- `physics/race.py`: MAZE RACE, 4 to 8 balls. "SAME SPEED FOR EVERYONE | FIRST BALL TO TOUCH THE CROWN WINS". Template `race_six.json`.
- `physics/escape.py`: RING ESCAPE, 1 ball, 8 spinning rings, 1:20 clock. "SLIP THROUGH A GAP = RING BREAKS | BREAK ALL 8 BEFORE 0:00". Template `escape_flag.json`. Result escape or trapped, from the seed (escapes land in the last 14 seconds; traps happen with 1 ring left; no dead stretch over ~22s). Title "CAN ___ ESCAPE IN TIME?".
- Flag / name balls: add `"entities"` to any config, e.g. `{"NIKE": {"kind": "label", "color": "#F05A28"}}`, `{"DRAKE": {"kind": "label", "color": "#C9A227", "person": true}}`, `{"PORTUGAL": {"kind": "flag", "code": "pt"}}`. Countries in COUNTRIES need no entry. Names longer than ~8 letters need a short `"text"` for the ball ("McD", "BK", "CFA"); the header still shows the full name.
- Copy a template, set balls/title, a new `seed` start (so motion differs from past videos), and a `song` from songs.py.
- Record results right after each render (headers show current records and the crown):
  - roster 1v1: `python3 physics/league.py result WINNER LOSER`; roster race/royale win: `python3 physics/league.py title WINNER race|royale`; Sunday championship: `python3 physics/league.py crown WINNER`. Non-roster videos are not recorded in the league.

## Hard rules (same as Sports Ball Breakout)
- Length 1:10 to 1:30. Every ball the exact same speed always; equal sword spin and damage; rings all spin at the same speed. No hidden boosts, cooldowns, caps, steering.
- One-line rule on screen, applied the same way every time. Everything that touches does something (walls/rings: note + glow; balls: clack + bounce + wince; swords: damage or clash).
- Wall bounces play the song, one note per bounce. MIX IT UP (Carter, Dec 9): not every video is a song. About half the videos each day use a satisfying bounce sound instead: set "song" to one of sfx_marble, sfx_pop, sfx_drop, sfx_chime, sfx_kalimba, sfx_wood, sfx_tap (songs.py SFX; pitch walks a pentatonic scale so it never sounds flat). Vary which ones, log the sound in history.json, and let the audit say which sounds do best. Sword hits play the Roblox "oof" (library/sounds/oof.wav); a ball knocked out plays the Wilhelm scream (library/sounds/wilhelm.wav). Carter, Dec 7.
- Keep it simple, balls big, text centered, nothing covers the arena.
- MOTION CHECK (Carter, Dec 7): balls must bounce all over, never ping-pong back and forth on one straight line (the first Brazil escape did that and looked lame). Escape: spinning rings drag the ball on every bounce (`drag` 0.6) and seeds are rejected unless the ball hits the rings from at least 7 of 24 directions in every 10 s window. For any format, pull 5 frames ~1 s apart mid-video: if the ball is in the same 2 spots, re-render with another seed or fix the physics.
- Turf (Dec 9): `physics/turf.py` now skips seeds whose start angle is within `min_angle_deg` (default 25) of horizontal or vertical, since those ping-pong on one line (first England vs France render did). Seed choice only, physics unchanged.
- Self-check: pull 5 frames (start, 25%, 50%, 75%, end). Goal obvious in 2 seconds? Text cut off? Balls readable? Banner right? Length 70 to 90s? Fix and re-render if anything fails.

## Performance loop: double down or move on (Carter, Dec 7)
Every morning run, before planning:
1. Pull this page's sent posts from Buffer (list_posts with includeMetrics, this channel, last 14 days). Save each to `state/performance.json` under `"league"` with: date, format, subject (roster / flags / companies / artists / teams), balls, title, views, likes, comments.
2. Compare each format and each subject to the page's median views over the last 14 days.
3. DOUBLE DOWN: anything at 1.5x the median or better gets more slots the next days (e.g. escape doing well = escape in the open slot most days; a flag rivalry popping = run a follow-up or rematch; a roster character people comment about = put them in more games). If a single video pops (3x median), make a sequel within 2 days.
4. MOVE ON: a format or subject under 0.5x the median twice in a row is dropped for 2 weeks; write it under `"dropped"` with the date. A roster-league format that flops still keeps the league going in its other format (the standings are the hook).
5. Keep 1 slot every 2 days as a test of something new or something dropped that is due back, so the page keeps learning.
6. Write 2 to 3 plain lines at the top of `"league"` -> `"insights"` and put one line about it in the morning message ("Escape is your best format this week, doing more of it").
Before there are 7 days of data, follow the default schedule.

## Titles and captions
- Titles: "WHO WINS?", "CHAMPIONSHIP: FOR THE CROWN", "MAZE RACE: WHO GETS THE CROWN?", "SUNDAY ROYALE: WHO SURVIVES?", "CAN ___ ESCAPE IN TIME?", flag/company/artist: "BRAZIL vs ARGENTINA: WHO WINS?".
- Caption: short question + "who you got" + 3 hashtags (e.g. #satisfying #physics #simulation, or swap one for the subject: #countryballs #flags). Never add TikTok sounds.

## Encode, queue, schedule
- Encode exactly like RUNBOOK.md section 5, file name `queue/YYYY-MM-DD_league_slotN_name.mp4`, under 3.75MB.
- Push to queue/ on main, confirm the raw link returns 200, then (after Carter's POST) `create_post` in Buffer with `buffer_channel_id` from page.json, dueAt = slot time with the Eastern offset.
- Buffer free plan: at most 10 scheduled posts at once across both pages, 3 channels. Both pages schedule 7 a day; if the limit blocks a post, tell Carter.
- Log each video in `state/history.json` under `league_posts` (date, slot, format, subject, balls, result, caption, buffer id) and commit `physics/league.json`.

## Keep getting better (Carter, Dec 7: "diversify and improve as your capabilities improve")
Applies to BOTH pages.
- Every Monday run: spend part of the research pass on the niche itself, not just matchups. Look at what is blowing up in physics-sim / ball-battle TikTok this week (new formats, hooks, title styles, sounds, lengths, what top pages like Earclacks and Chef Bounce are posting). Write 3 to 5 lines in `state/performance.json` under `"niche_notes"` with the date.
- Turn the best finding into the week's experiments (the open slot here, slot 3 on Sports Ball Breakout). Same purpose check and hard rules as any new format.
- Upgrade the renderers when you can do better: smoother physics, better collisions, nicer effects, sharper faces, new arenas. Build upgrades as new files or behind a config flag, render a test, self-check, then switch over. Never ship an upgrade that breaks equal speed, the one-line rule, or "everything that touches does something".
- Don't let the page go stale: no format more than about half of a week's videos unless the numbers say it's carrying the page.
- Mention any upgrade or new format in one line of the morning message so Carter knows what changed.
