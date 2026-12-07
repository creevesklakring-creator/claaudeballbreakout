# The Ball League: second page runbook (pure physics, no sports)

Carter's second TikTok page. Handle and Buffer channel live in `physics/page.json`. If `enabled` is false, skip this page entirely.
Runs inside the same daily batch as Sports Ball Breakout: 2 videos a day, listed in the SAME morning message, scheduled after the SAME single POST reply.

## The lane
8 original ball characters (drawn in code, `physics/chars.py`: BLAZE, TIDE, ZAP, MOSS, DUKE, COCO, FROST, PEBBLE). No real people, no logos, no copyrighted characters, ever.
Every ball has identical physics. Characters differ only in look and name; the story comes from the standings (records, streaks, underdogs, the crown).
Faces react live: eyes follow movement, wince when hit or bumped, grin when leading, X eyes when knocked out. The reigning champion wears a crown in every video.

## Weekly schedule (`python3 physics/league.py plan YYYY-MM-DD` prints today's 2 videos)
- Mon to Sat, slot 1 (12:00 PM ET): league game, 1v1, alternating TURF and SWORD DUEL. Counts in W-L.
- Mon/Wed/Fri slot 2 (8:00 PM ET): MAZE RACE, 6 balls. Tue/Thu/Sat slot 2: another 1v1 league game in the other format.
- Sunday slot 1: CHAMPIONSHIP sword duel between the top 2 records ("CHAMPIONSHIP: FOR THE CROWN"). Winner becomes champion.
- Sunday slot 2: ROYALE, all 8, last ball standing.
- Winners are never picked. Every video uses `"winner": "any"`: the first fair seed that meets the length/closeness checks decides it.

## Formats (all 1080x1920, 60fps, run from the repo root)
- `python3 physics/turf.py cfg out.mp4`: TURF WAR. Rule: "WHATEVER YOU TOUCH TURNS YOUR COLOR | MOST AT 0:00 WINS". Template `physics/configs/turf_blaze_tide.json`.
- `python3 physics/duel.py cfg out.mp4`: SWORD DUEL (2 balls, `grow` 7: "EVERY HIT MAKES YOUR SWORD LONGER") or ROYALE (3 to 8 balls, no grow). Templates `duel_zap_moss.json`, `royale_all8.json`.
- `python3 physics/race.py cfg out.mp4`: MAZE RACE. Rule: "SAME SPEED FOR EVERYONE | FIRST BALL TO TOUCH THE CROWN WINS". Walls light up in the color of the ball that hits them. Template `race_six.json` (8x10 maze, ball_r 34, speed 7). The maze is generated from the seed, so every race has a new maze.
- Copy a template, set the balls, the title, `"league": true` for W-L games, a new `seed` start (so motion differs from past videos), and a `song` from songs.py.
- Each renderer prints JSON with the winner (and loser). Record it right after rendering:
  - 1v1 league game: `python3 physics/league.py result WINNER LOSER`
  - race or royale: `python3 physics/league.py title WINNER race|royale`
  - Sunday championship: `python3 physics/league.py crown WINNER`
  Render in schedule order and record each result BEFORE rendering the next video, because headers show current records and the crown.

## Hard rules (same as Sports Ball Breakout)
- Length 1:10 to 1:30. Every ball the exact same speed always; equal sword spin and damage. No hidden boosts, cooldowns, caps, steering.
- One-line rule on screen, applied the same way every time. Everything that touches does something (walls: note + glow/spark; balls: clack + bounce + wince; swords: damage or clash).
- Wall bounces play the song, one note per bounce. Male yell on sword hits.
- Keep it simple, text centered, nothing covers the arena.
- Self-check: pull 5 frames (start, 25%, 50%, 75%, end). Is the goal obvious in 2 seconds? Text cut off? Faces readable? Winner banner and record right? Length 70 to 90s? Fix and re-render if anything fails.

## Titles and captions
- Titles: "WHO WINS?", "CHAMPIONSHIP: FOR THE CROWN", "MAZE RACE: WHO GETS THE CROWN?", "SUNDAY ROYALE: WHO SURVIVES?".
- Caption: short question + "who you got" + 3 hashtags, e.g. "BLAZE (4-1) vs TIDE (3-2). who you got? #satisfying #physics #simulation". Never add TikTok sounds.

## Encode, queue, schedule
- Encode exactly like RUNBOOK.md section 5, file name `queue/YYYY-MM-DD_league_slotN_name.mp4`, under 3.75MB.
- Push to queue/ on main, confirm the raw link returns 200, then (after Carter's POST) `create_post` in Buffer with `buffer_channel_id` from page.json, dueAt = slot time with the Eastern offset.
- Buffer free plan: at most 10 scheduled posts at once across both pages, 3 channels. Both pages together schedule 6 a day; if the limit blocks a post, tell Carter.
- Log each video in `state/history.json` under `league_posts` (date, slot, format, balls, winner, caption, buffer id) and commit `physics/league.json`.

## Audit
- Same as RUNBOOK 6b, kept separate in `state/performance.json` under `"league"`. Which format, which characters, which title styles win. Characters fans comment about most get more screen time (still never a rigged result).
