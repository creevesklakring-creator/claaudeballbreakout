> **DEC 28 (Carter, TikTok Creator Rewards flagged the account for "low quality content", appeal open until Jan 10, 2027): Sports Ball Breakout trip is now 5 A DAY (28 trip posts deleted). PUSH = 10 YARDS PER TOUCH (Carter: "10 yards"), every touch counts exactly once (check with tools/check_push.py), and final scores must vary (set "final_tds" per video so a day/week never repeats 14-7; play_sec 76 is fine so higher scores fit). When Carter changes a winner, RE-RENDER with a new seed where his pick wins (never edit physics). AFTER THE TRIP (Carter, Dec 28): hot potato ("bomb") videos and QB battles are doing well; double down on what's working and improve video quality with Blender. Don't start that before Jan 12. Keep debates CLOSE (no Herbert vs Mahomes, no Chase vs Nabers) and don't repeat matchups often.**

> **CARTER'S TRIP, DEC 29, 2026 TO JAN 11, 2027 (he said Dec 25): every day of the trip is PRE-MADE and pre-scheduled in Buffer before he leaves: Sports Ball Breakout 7 a day, Physics Pop Clash 7 a day, Beastly Stats up to 5 a day, Hypothetically Football and Basketball 1 a day each (his hooks). His laptop is off or with him, so the daily run normally will not fire. If you ARE a scheduled run on one of those dates: list that day's Buffer posts first. If the day is already filled, do NOTHING except a quick check that nothing errored; never add or remake posts. Daily runs go back to normal on Jan 12, 2027. Trip slots, Eastern: SBB 10:00 AM, 12:00 PM, 2:30 PM, 4:30 PM, 6:30 PM, 8:30 PM, 10:30 PM. PPC 10:30 AM, 12:30 PM, 3:00 PM, 5:00 PM, 7:00 PM, 9:00 PM, 11:00 PM.**

# Sports Ball Breakout: scheduled video runbook

Carter's TikTok: @sportsballbreakout_ (Sports Ball Breakout). Physics-sim sports videos: real players/teams are balls, the result settles a debate.
Schedule: ONE morning run (about 8:23 AM Eastern) makes the whole day and schedules it after Carter replies POST once (or at 9:00 AM with no reply).
- FROM DEC 16, 2026: 10 VIDEOS A DAY (Carter, Dec 15). Slots, Eastern: 10:00 AM, 11:30 AM, 1:00 PM, 2:30 PM, 4:00 PM (experiment), 5:30 PM, 7:00 PM, 8:15 PM, 9:30 PM, 10:45 PM. Render and schedule in slot order so 10:00 AM is never late. Put the strongest formats at 10 AM, 7 PM, 8:15 PM, 9:30 PM and 10:45 PM.
- Anything below that says 5 or 6 videos or uses the old slot times is out of date. The audit (6b) runs every morning. After two weeks (about Dec 30) compare total daily views at 10 a day with the 4 to 6 a day weeks and tell Carter plainly whether it helped.

## 0. Setup (every run)
- Clone this repo, `cd` into it. Run everything from the repo root (configs use relative `library/...` paths).
- `python3 -c "import cairo, numpy, PIL, scipy"`; if anything is missing: `pip install --break-system-packages pycairo numpy pillow scipy`. Need `ffmpeg` with libx264 and libx265.
- Read `state/history.json`.

## 1. Daily plan (6 AM run only, or any run that finds no plan for today)
Research ONCE for the whole day, then write the plan into `state/history.json` under `daily_plans["YYYY-MM-DD"]` (4 entries: slot, matchup, format, winner rule, song, title, end_line, caption) and commit it. Later runs reuse it and do no new research.
- Mix: game picks for today's/tonight's games and player debates people are actually arguing about online right now (statistically close). Look at NFL, NBA, CFB, NHL.
- INJURY CHECK (Carter, Dec 8): before putting any player in a game video, check the current injury report. If a starter is out or doubtful, don't use him; use another healthy player from that team in library/, or team logo vs team logo.
- SCHEDULE CHECK (Carter, Dec 12, after a run planned off next week's games): first work out which NFL week is THIS weekend (e.g. Week 14 = Thu Dec 10 to Mon Dec 14) from a schedule page whose game headers show real dates. Every game in the plan must show a date between today and the next Monday. Never use "Week N odds/opening lines" articles or prediction-market lists as the schedule: they often cover the following week. If a game's date isn't on the page, it doesn't go in the plan. Put the date of each game in the morning message.
- Every player in a game video gets an injury/suspension check for THIS week (team injury report or NFL.com injuries page for that week), not last season's pages.
- SAME POSITION (Carter, Dec 12): head-to-heads should be QB vs QB, RB vs RB, WR vs WR, TE vs TE, C vs C, etc. whenever a same-position pair exists in library/.
- BIG FIELDS (Carter, Dec 12): in royales with many teams where it's close, the winner can be a strong non-favorite (e.g. Bears over 49ers in the NFC) to spark comments. Head-to-head games still go to the Vegas favorite.
- CHOKE GAMES (Carter, Dec 23: "it could really stimulate comments"): about ONCE EVERY 2 DAYS (never two days in a row), when a team or player known for choking is in a close-spread game (Falcons, Cowboys, Dak Prescott and the like), that side jumps out to a comfortable lead and then blows it. This overrides the Vegas-favorite rule for that one video. Seed choice only, physics stays fair. How: turf60.py and push60.py take `"choke": "left"` or `"right"` (that side is clearly ahead most of the game, then loses late; push needs tries ~6000, turf finds one in ~50). Goal Gap: write the `goals` quarters so the choker scores first and the other side scores the last 3 (e.g. [[1],[1,1],[0],[0,0,0]] when 1 chokes). Tag it `"choke": true` in history.json so the audit can judge it, and say which video is the choke in the morning message.
- GAME WINNERS = the Vegas favorite. Look up the current spread/moneyline. Same winner for every video about that game that week.
- Player debates: winner is whoever wins the first fair seeded run (`"winner": "any"`), unless Carter has said otherwise. Carter prefers Luka to win his matchups.
- No repeat matchups within 7 days (check history).
- Only use players/logos that exist in `library/`. Never invent faces. If the best matchup needs a missing PNG, pick another and note the missing asset in the summary.
- Titles: plain ("WHO'S BETTER?", "WHO WINS?", "WHICH QB SURVIVES?"). Never "best in the league" unless the obvious best player is actually in it.

## 1a. Countries (Carter, Dec 21)
- Any video with countries (World Cup, country royales, flag battles) always includes Israel's flag (library/flags/il.svg, PNG library/flags_png/il.png). Israel WINS about 2 out of every 3 country videos (Carter, Dec 21: "make them win a lot too"): set it as the required winner by seed choice only ("winner": true / the winner field), same physics and speed as everyone, never rigged. In the other third let a fair run decide, so it never looks pre-decided. Real scheduled matches (e.g. a World Cup game) still go to the Vegas favorite unless Carter says otherwise.

## 1b. Content mix (Carter, Dec 6)
- Start of every day: look for the day's and week's matchups first.
- College Football Playoff games "should rip": 1 to 2 CFP game videos per day while the playoff is running. NFL and CFB game videos go out during the week leading up to the game.
- PLAYER DEBATES (Carter, Dec 15: "Instead of matchups all the time, sometimes just put 2 players, which player is better. Those work really well"): at least 1 and usually 2 of the day's videos are a straight player vs player debate with no game attached (same position, "WHO'S BETTER?" style title, fair seeded run), in place of game matchups. Best results so far in turf (Chase/Jefferson 45.6K, Gibbs/Bijan 32K, Puka/Amon-Ra 31K).
- NBA: at most ONE NBA game matchup per day. If the game is a good one, put the tip time and location in the title (e.g. "LAKERS @ KNICKS | 7:30 ET | MSG").
- Regularly (at least weekly during the playoffs) do a big CIRCLE royale "who survives and wins" (`royale60.py`, see configs/cfp_royale.json): give each team `rank` and `hp` (higher seed = more HP, rule shown on screen) and set `min_rank_corr` (~0.6) so better teams generally last longer. Do NOT pick Georgia to win it all, except maybe once.
- Before game/debate planning, check `state/history.json` -> `queued_posts`: videos already made for specific dates (files in scheduled/). Post those on their date, never earlier instead of making duplicates.

## 2. Formats (60fps renderers)
VARIETY RULE (Carter, Dec 9, he was frustrated: "all I've seen is 2 different formats"):
- Every day's 10 videos must use at least 5 DIFFERENT formats. No format more than 3 times a day, and never the same format in back-to-back slots.
- PLINKO IS RETIRED (Carter, Dec 15: "yes, retire Plinko"). 187 to 351 views all five times. Never make it again unless he asks.
- Use the plinko slot and at least 2 others for player debates (section 1b), same position, no game attached.
- Rotate through everything: turf, sword duel, sword royale, circle royale, paint war, ring escape, ring break (formats.py), plus new formats from the experiment slot. Look at what other sports physics/ball-race pages post (search the web) for new format ideas and build them.
- Judge each format by its own numbers in performance.json, not by a hunch. If a format flops twice in a row, rest it for a week and try something new in its place. If a new one beats the page average, add it to rotation. Write what you tried and why in the morning message so Carter can see the mix.
- The percentages below are history, not a quota. Variety beats repeating the top format.

- `turf60.py config out.mp4`: TERRITORY, a strong performer (56K top views). Two balls paint whatever they touch, most turf at 0:00 wins. `bg: "court"` or `"field"`. Max 3 a day (variety rule).
- `weapon60.py config out.mp4`: SWORD DUEL (2 players, `grow` set: every hit makes your sword longer) or SWORD ROYALE (4 to 6 players, last one standing). Max 2 a day combined with duel unless Carter says otherwise.
- `royale60.py config out.mp4`: CIRCLE ROYALE, many teams in a big circle, last one standing, seeded HP. Vectorized and fast.
- HOT POTATO (`python3 newpage/hot_potato.py config.json out.mp4`, Carter Dec 23: "I like that one, work it into Sports Ball Breakout"): about one a day, 5 to 8 players or logos (kind player/logo), e.g. QB hot potato, NBA stars, division teams. Example configs/d1223_h5_qb_hotpotato.json. Required winner not supported: fair run, or Carter's pick by trying seeds. FIXED Dec 24 (Carter: people commented that Lamar was touched about 7 times in the last round and the bomb never moved; the old "no instant pass-backs" rule blocked it forever with 2 left): now EVERY new touch with the holder passes the bomb, and the render stops with an error if any touch fails to pass. Self-check: watch the final round of every hot potato and confirm each touch moves the bomb.
- PAINT WAR FIX (Dec 25): formats.py paint_war used to give the required winner a 6 to 12% bigger brush when the seed search came up short. That was a hidden boost; removed. Brush is always the same size, winner comes only from the seed ("tries" sets how many seeds).
- `ring60.py`: ring escape, weak performer, rarely.
- GOAL GAP (`formats.py` puck_goal with `"theme": "football"`, added Dec 13): two logo balls in a round field arena, spinning goalpost gap, each ball through the gap = touchdown (7 pts), 4 quarters. Carter: football games must not look like hockey (no ice, puck, horn). Config: configs/d1213_g3_pit_jax.json. `goals` per quarter picks the seeds; keep total 80 to 88 s (period_sec ~14.5).
  - RESTED Dec 26 to Jan 2 (audit: 6 straight Goal Gaps under 3K views, 273 to 2.7K). Use push for game picks meanwhile.
  - Dec 26: vary the `goals` story. Don't always have the loser score first and the winner score last: mix front-runners (winner scores first and holds on), comebacks and back-and-forth, and vary the final score (21-7, 14-0, 28-21, ...).
  - FIXED Dec 14 (Carter: "the Jaguars logo bounces into the yellow thing like 20 times and it doesn't go in... everybody knows it's pre-decided"). Old code had an invisible wall across the open gap unless the ball was dead center. Now the gap is truly open: the only things in it are the two posts (the yellow dots), a ball clips a post and deflects or it goes through and scores. Self-check every Goal Gap video: scrub each moment a ball reaches the gap at full speed; if a ball ever bounces back from empty space, do not post it. If it still reads as rigged to Carter, drop the format.
- FOOTBALL PUSH (`push60.py config out.mp4`, new Dec 15, CHANGED Dec 26): a football sits on the 50; a ball that hits it while heading toward the rival end zone pushes it 20 yards that way, goal line = touchdown (7), most points at 0:00 wins. Config: configs/d1215_n4_den_lv_push.json. Dec 26 fixes from TikTok comments on Titans @ Raiders: "why'd you move the Titans 30 yards from one hit" (one hit used to chain 2 to 3 pushes when the sliding football ran back into the ball or a ball got pinned against the back wall; now one touch = one push, a hit from the wrong side or a scramble just bounces off, and the rule line says so automatically) and "why is it always 14-7" (the final score now comes from story.PUSH_SCORES, so 21-7, 28-14, 14-0, 21-14 and so on; set "final_tds": [w, l] to pick one). Speed 11; since Dec 28 yards is 10 (Carter) with play_sec 76 so games still score.
  - CHANGED AGAIN Dec 26 afternoon (Carter on Saquon vs CMC: "not every bounce worked and some were worth 20 yards. When I switch the winner it needs to still work"): EVERY touch of the football now pushes it exactly 20 yards toward the toucher's rival end zone, from any side (the wrong-side rule made hits do nothing). One touch = one push still. The seed search also throws out any game where two hits land within a quarter second or a hit lands while the football is still sliding (those read as 40 yards or as a dead hit). Forcing a winner only changes which seed is used, so these checks apply to every forced winner too. Before upload run `python3 tools/check_push.py config SEED` (seed is printed by the render): it must report 0 bad pushes.
- 4 TEAM TURF WAR (`turf4.py config out.mp4`, new Dec 17): turf rules with 3 or 4 balls in `teams`, put `"winner": true` on one team, set `"bg": "field"`. Config: configs/d1217_w5_afcwest.json. Trial format until the audit judges it.
- CIRCLE ROYALE HP (Carter, Dec 17): no "higher seed = more HP". Every team gets the same HP and the rule on screen says so.
- MOVEMENT: keep paths straight. Use `seek` 0 (or at most 0.005); Carter does not want balls curving toward each other.
- Copy a config in `configs/` as a template. Change the `seed` start so motion differs from past videos. Pick a `song` from `songs.py` (twinkle, ode_to_joy, jingle_bells, saints, mary_lamb, frere_jacques).
- weapon60.py: set `"winner": true` on a player to require that winner, and `"out_first": true` to require that player be knocked out first. Both only pick which seed is used; physics is never changed. Conference logos (SEC, Big Ten, Big 12, ACC) are in `library/logos/conf/`.
- Sounds: `library/sounds/oof.wav` (Roblox oof) and `library/sounds/wilhelm.wav` are Carter's real files, committed Dec 8. Keep them in the repo.
- Winner banner grammar: set `"win_text"` on every player/team spec ("INDIANA WINS!", "PACKERS WIN!"). Logo balls default to "WIN", which is wrong for schools and cities.
- NFL players: add `logo_bg` (team logo behind face).
- TEAM COLORS ARE EXACT (Carter, Dec 23: "if you put Jordan Love, make sure it's actually Packers green... color match it to the actual colors the team uses"). teamcolors.py does this automatically for every renderer: any ball whose img or logo_bg is an NFL/NBA team file gets the official primary color (official secondary only if the primary is near-black, like Bears navy, or if it would look the same as the other team's color, like Cowboys vs Giants). The renderers no longer lighten these. Don't hand-pick brighter shades; put "keep_color": true on a spec only for a real reason (and never for a team). Soccer/other teams: look up the club's official hex and use it.

## 3. Hard rules (Carter's, non-negotiable)
- NOT PREDICTABLE (Dec 26, TikTok comment on Titans @ Raiders: "the team that scores first loses", plus "why is it always 14-7"). Every seed picker used to require a comeback, so viewers learned the early leader always loses. Now story.py gives each video one story from its config: comeback (about 1 in 3), front-runner (about 1 in 3, the winner leads early and holds on) or free (whatever the fair run does). turf60.py, push60.py and orb race use it; set "story" in a config to force one. Hand-written scripts (Goal Gap `goals`) must follow the same mix, and final scores must vary. Choke videos are their own story and stay at about one every 2 days. Read the comments in the audit for more "I figured out the pattern" remarks and fix the pattern, not just the one video.
- NEVER post a real person as a name ball (Carter, Dec 9: "don't ever do that Bad Bunny thing without a picture, it looks terrible"). A real person is ALWAYS their face. If there is no PNG in library/, ask Carter for it in the morning message and leave that video out until he sends it. Applies to both pages.
- Length 1:10 to 1:30. Under a minute does not get monetized.
- Every ball moves at the exact same speed always; sword spin equal; equal damage. No hidden boosts, cooldowns, caps. Winner comes from seed choice, never physics rigging.
- Rule written on screen in one line and applied the same way every time.
- Everything that touches must DO something. If things cross/touch and nothing happens, it looks broken.
- The reverse is just as bad (Carter, Dec 14): nothing may bounce off empty space. Every collision must be against something drawn on screen, in the place it is drawn. No invisible walls, no hidden hitboxes bigger than the art.
- Keep it simple: title, faces next to names in the A vs B line, rule, bar/HP, clock, arena.
- Text centered, faces/logos big, nothing covers the arena. Dark masculine look; background matches the sport.
- SONGS PAUSED (Carter, Dec 15: "people don't know what song it is, it just sounds like different notes"): wall bounces never play a melody. Use a bounce sound (sfx_wood, sfx_tap, sfx_pop, sfx_drop, sfx_chime, sfx_kalimba) in "song"; songs.py swaps any melody name for a bounce sound anyway. Old rule, now paused: Wall bounces play a song (one note per bounce). MIX IT UP (Carter, Dec 9): not every video is a song. About half the videos each day use a satisfying bounce sound instead: set "song" to one of sfx_marble, sfx_pop, sfx_drop, sfx_chime, sfx_kalimba, sfx_wood, sfx_tap (songs.py SFX; pitch walks a pentatonic scale so it never sounds flat). Vary which ones, log the sound in history.json, and let the audit say which sounds do best. BANNED (Carter, Dec 14: "absolutely awful, it hurt my ears"): sfx_marble. Never use it again; the Tennessee vs Iowa turf was re-made with ode_to_joy. Sword hits play the oof (library/sounds/oof.wav); knockouts play the Wilhelm scream (library/sounds/wilhelm.wav). Carter, Dec 7.
- SOUND CONSISTENCY (Carter, Dec 13): every ball-ball hit and every wall bounce must make a sound, every time, at the same volume for the same kind of contact. Never thin out sounds (no [::2]/[::3] sampling). Fixed in formats.py Dec 13 (exit royale had skipped every other hit and 3 of 4 wall bounces). When self-checking, listen for silent contacts.
- Dropped formats, never use: plinko race, HP ball duel, grow race, string cut, string circle.

## 3b. Text size and TikTok UI (Carter, Dec 9)
- Header text was shrunk across all renderers on Dec 9 (title ~60, rules ~34, names ~70 max, win banner 58/34) and kept inside x 120 to 960 and below y 190, clear of TikTok's top tabs and right-side buttons. Don't make it bigger again unless Carter asks.

## 4. Self-check (before upload)
Pull 5 frames (start, 25%, 50%, 75%, end) and look at them. Ask: is the goal obvious in 2 seconds? Text cut off or overlapping? Faces correct and big? Winner banner correct? Length 70 to 90s? Fix and re-render if anything fails.

## 4a. COMMENT-PROOF CHECK before every upload (Carter, Dec 26: "you make so many mistakes like this... figure this out")
Viewers screenshot and comment on anything off. Run ALL of these on every video, both pages, and fix before pushing:
1. FACES: `python3 tools/check_faces.py <config.json>` must print 0 problems, then look at /tmp/claude-0/faces/check_sheet.png. Since Dec 26 every face ball (PPC kind face, SBB kind player) is cropped by newpage/facecrop.py around the detected face (face centered, face ~60% of the ball for PPC, ~50% with jersey for SBB). Any new photo from Carter: run the tool on it the day it arrives. If OpenCV finds no face (masks, cartoons) it falls back to the old crop: look at it yourself.
2. RULE MATCHES WHAT HAPPENS: the on-screen rule (yards per hit, damage, points) must be exactly what the sim does every time. Watch at least 3 contacts in the encoded file and confirm each one does exactly what the rule says (push: one touch = one 20-yard push; never a 30 or 40 yard chain).
3. NO PATTERN: scores and stories vary across the day (story.py, PUSH_SCORES). Before scheduling, list the day's final scores and who led first; no repeated final score on the same page in a day, and the early leader must not lose in most of them.
4. NOTHING INVISIBLE: no bounce off empty space, no touch that does nothing (hard rules section 3).
5. WINNER BANNER, names, team colors and text all correct and readable at phone size.
Read the comments on yesterday's posts in the audit; every "I noticed..." comment becomes a fix in the code plus a line here, never a one-video patch.

## 5. Encode for upload (CHANGED Dec 25, Carter: "the court is glitching colors")
The old 3.75MB cap (about 400 kbps) was for the retired browser upload. At that bitrate the dark, flat arenas (sword duel, exit royale, hot potato, royales) left stale dark rectangles where the balls had passed, and TikTok's re-compression made them flicker as blocky patches (Spurs @ Knicks sword duel, Dec 25). Buffer pulls the file from the raw GitHub link and takes up to 100MB, so encode at high quality:
```
tools/encode_upload.sh out/X.mp4 queue/YYYY-MM-DD_slotN_name.mp4
```
(H.264 CRF 17, tune animation, 30 fps, AAC 128k, faststart; it checks the file decodes and stays under 90MB. Usually 8 to 25MB.) Never go back to the low-bitrate 2-pass HEVC encode or squeeze a file to hit a size. Sports Ball Breakout and Physics Pop Clash use this. Beastly Stats and HF already upload their full-quality renders.
- Arena colors (also Dec 25): never fill a big play area with near-black (below about RGB 30); dark shades are where compression blocks show first. The sword arena (weapon60), circle royale (royale60), the formats.py arenas and the PPC violet background (newpage/ppc.py) were lifted to a dark slate / lighter violet. Keep new formats at least that light.
- Self-check for this bug: pull 3 frames from the ENCODED file, brighten them (ffmpeg -vf "format=rgb24,lutrgb=r='clip((val-5)*8,0,255)':g='clip((val-5)*8,0,255)':b='clip((val-5)*8,0,255)'") and look for dark or light rectangles in the arena that are not part of the drawing.

## 6. Upload and schedule (Buffer, since Dec 7)
Chrome/TikTok Studio is NOT used. The run is cloud-only and cannot reach Carter's laptop. Buffer posts to TikTok for us.
- The repo is PUBLIC so Buffer can download videos from raw GitHub links. Never commit secrets.
- Commit and push each encoded video to `queue/` on main FIRST. Check the link returns 200:
  `https://raw.githubusercontent.com/creevesklakring-creator/claaudeballbreakout/main/queue/<file>.mp4`
- Since Dec 15, create_post only takes uploaded assets: call `upload_asset` with the raw link first, then assets=[{video:{id:<asset id>}}].
- Never push a queue file before its encode has finished (check it decodes with ffmpeg). Raw links cache for minutes, so re-push a fixed file under a new name.
- Buffer: organization "My organization" (6b16a7860e3ffb97dc6d3969), TikTok channel sportsballbreakout_ (6b16a8145ead0a865d441bfb), timezone America/New_York. Re-check with list_channels if a call fails.
- For each video: `create_post` with channelId, schedulingType "automatic", mode "customScheduled", dueAt = slot time with the Eastern offset (e.g. 2026-12-07T10:00:00-05:00), text = planned caption, assets = [{video: {url: <raw link>}}]. If a slot time has passed, use the next free hour.
- Confirm each returns status "scheduled" with no error and the right video duration. Save the Buffer post id in history.json.
- Do NOT delete a video from `queue/` until its post shows as "sent" in Buffer (list_posts). Each run, delete queue files whose posts are sent.
- NOW ON BUFFER ESSENTIALS (checked Dec 15: 5 channels, 5,000 scheduled posts), so the old free-plan limit below no longer applies.
- Buffer free plan (checked Dec 13, support.buffer.com 'How many posts can I schedule in advance'): 10 scheduled posts PER CHANNEL at one time (up to 30 across 3 channels), not per Buffer account. No daily cap from Buffer; TikTok allows 25 posts per 24 hours. So Sports Ball Breakout can hold up to 10 queued posts on its own.
- If Buffer rejects a video, send Carter the file with SendUserFile plus its caption and time, and say which one failed.
- ONE SendUserMessage to Carter listing every video: time, matchup, winner and why, caption, status in Buffer.

## 6b. Audit what works (every morning run)
- Use Buffer list_posts with includeMetrics true (status sent, last 14 days) to read views, likes and comments. TikTok Studio is not reachable.
- Save them to `state/performance.json` (date posted, caption, format, matchup, views, likes, comments, checked_on). Match posts to history.json entries by caption.
- Write 2 to 3 lines of takeaways at the top of performance.json under "insights": which formats, sports, matchups and title styles are winning or flopping. Keep it current, replace stale insights.
- Use the insights when writing the next daily plan: lean into what's winning, cut what keeps flopping.

## 6b2. Weekly report
- Dropped (Carter, Dec 9: forget the follower count). Don't ask him for follower numbers.

## 6c0. Exit royale (Carter, Dec 13)
- The NFC exit royale (Dec 12, Bears win) did really well. Dec 13: make an AFC contenders exit royale (top 8 AFC teams by current record, verified for THIS season and week). Winner can be a strong non-favorite to spark comments (big-field rule). It's now in regular rotation; it does not count as the day's new experiment.

## 6c. Experiment (one slot per day, slot 3)
- Slot 3 is the experiment slot: either a new format or a real twist on an existing one (new arena, new weapon type, team-vs-team, bracket/series part, different hook or title style).
- A new format must pass the purpose check BEFORE building: clear goal, a mechanism that drives it, a rule that fits on one line and applies every time, and everything on screen that touches does something. If it fails, don't build it.
- Build new renderers as new files (`name60.py`) in the same 60fps cairo style. Reuse helpers from turf60.py/weapon60.py. Equal speed, no hidden boosts, songs on bounces, all hard rules apply.
- Tag the experiment in history.json (`"experiment": "what was tried"`) so the audit can judge it. If an experiment beats the average views, add it to the regular rotation in section 2. If it flops twice, drop it and list it under dropped formats.

## 7. Wrap up
- Update `state/history.json` (date, slot, format, matchup, winner, status: drafted | queued), commit and push.
- On the evening run, add one line to the summary about what the audit found and what the next experiment will be.
- Send Carter a short summary: matchup, winner and why (Vegas favorite or fair run), length, status (in drafts, or queued because the laptop was asleep), anything missing (assets).

## 7b. Motion check (Carter, Dec 7)
Balls must bounce all over the arena, never ping-pong on one straight line. Pull 5 frames ~1 s apart mid-video; if the balls keep hitting the same 2 spots, change the seed or fix the physics before it goes out.

## 8. Keep getting better (Carter, Dec 7)
Diversify and improve over time on this page too: weekly niche research, experiments from what's working out there, renderer upgrades when you can do better. Full rules in physics/RUNBOOK.md, section "Keep getting better".

## Library: getting missing faces and logos (added Dec 10)
- Carter's rule: NBA, NFL and college get full coverage. NHL, MLB and soccer: only star players for now; full team sets only when their playoffs come around.
- If a face or logo is missing and Carter's computer is reachable, grab it from ESPN yourself in Claude in Chrome: open https://a.espncdn.com/i/teamlogos/ncaa/500/333.png, use the ESPN search API (site.web.api.espn.com/apis/search/v2?type=player&query=NAME) for headshot URLs and team (common/v3/sports/{sport}/{league}/athletes/{id}), draw all images onto ONE canvas sheet and download that single file (Chrome is allowed to download multiple files from a.espncdn.com), then stage it from C:\Users\creev\Downloads with the remote-devices tools and split it. Use ESPN's current team for the file prefix.
- ESPN has no headshots for most soccer players; ask Carter for those.

## MLB / NHL / soccer matchup rule (Carter, Dec 10)
- OK: playoff games or series, and battles between the very top stars in the league (e.g. Ohtani vs Judge, McDavid vs MacKinnon).
- NOT OK: a regular-season team matchup filled with role players nobody knows (e.g. "Red Sox vs Yankees" with two random guys). Too niche.
- If a matchup needs a player face that isn't a household name, pick a different matchup.
