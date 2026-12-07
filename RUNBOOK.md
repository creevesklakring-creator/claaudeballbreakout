# Sports Ball Breakout: scheduled video runbook

Carter's TikTok: @sportsballbreakout_ (Sports Ball Breakout). Physics-sim sports videos: real players/teams are balls, the result settles a debate.
Schedule: ONE morning run (about 6:40 AM Eastern) makes all 4 of the day's videos and schedules them in TikTok for 10:00 AM, 1:00 PM, 4:00 PM and 7:00 PM Eastern after Carter replies POST once.
- Slot 1 = 10 AM, slot 2 = 1 PM, slot 3 = 4 PM (experiment slot), slot 4 = 7 PM. The audit (6b) runs every morning on yesterday's posts.

## 0. Setup (every run)
- Clone this repo, `cd` into it. Run everything from the repo root (configs use relative `library/...` paths).
- `python3 -c "import cairo, numpy, PIL, scipy"`; if anything is missing: `pip install --break-system-packages pycairo numpy pillow scipy`. Need `ffmpeg` with libx264 and libx265.
- Read `state/history.json`.

## 1. Daily plan (6 AM run only, or any run that finds no plan for today)
Research ONCE for the whole day, then write the plan into `state/history.json` under `daily_plans["YYYY-MM-DD"]` (4 entries: slot, matchup, format, winner rule, song, title, end_line, caption) and commit it. Later runs reuse it and do no new research.
- Mix: game picks for today's/tonight's games and player debates people are actually arguing about online right now (statistically close). Look at NFL, NBA, CFB, NHL.
- GAME WINNERS = the Vegas favorite. Look up the current spread/moneyline. Same winner for every video about that game that week.
- Player debates: winner is whoever wins the first fair seeded run (`"winner": "any"`), unless Carter has said otherwise. Carter prefers Luka to win his matchups.
- No repeat matchups within 7 days (check history).
- Only use players/logos that exist in `library/`. Never invent faces. If the best matchup needs a missing PNG, pick another and note the missing asset in the summary.
- Titles: plain ("WHO'S BETTER?", "WHO WINS?", "WHICH QB SURVIVES?"). Never "best in the league" unless the obvious best player is actually in it.

## 1b. Content mix (Carter, Dec 6)
- Start of every day: look for the day's and week's matchups first.
- College Football Playoff games "should rip": 1 to 2 CFP game videos per day while the playoff is running. NFL and CFB game videos go out during the week leading up to the game.
- NBA: at most ONE NBA game matchup per day. If the game is a good one, put the tip time and location in the title (e.g. "LAKERS @ KNICKS | 7:30 ET | MSG").
- Regularly (at least weekly during the playoffs) do a big CIRCLE royale "who survives and wins" (`royale60.py`, see configs/cfp_royale.json): give each team `rank` and `hp` (higher seed = more HP, rule shown on screen) and set `min_rank_corr` (~0.6) so better teams generally last longer. Do NOT pick Georgia to win it all, except maybe once.
- Before game/debate planning, check `state/history.json` -> `queued_posts`: videos already made for specific dates (files in scheduled/). Post those on their date, never earlier instead of making duplicates.

## 2. Formats (60fps renderers)
- `turf60.py config out.mp4`: TERRITORY, the best performer (56K top views). Two balls paint whatever they touch, most turf at 0:00 wins. `bg: "court"` or `"field"`. ~60% of videos.
- `weapon60.py config out.mp4`: SWORD DUEL (2 players, `grow` set: every hit makes your sword longer) or SWORD ROYALE (4 to 6 players, last one standing). ~40%.
- `royale60.py config out.mp4`: CIRCLE ROYALE, many teams in a big circle, last one standing, seeded HP. Vectorized and fast.
- `ring60.py`: ring escape, weak performer, rarely.
- MOVEMENT: keep paths straight. Use `seek` 0 (or at most 0.005); Carter does not want balls curving toward each other.
- Copy a config in `configs/` as a template. Change the `seed` start so motion differs from past videos. Pick a `song` from `songs.py` (twinkle, ode_to_joy, jingle_bells, saints, mary_lamb, frere_jacques).
- Winner banner grammar: set `"win_text"` on every player/team spec ("INDIANA WINS!", "PACKERS WIN!"). Logo balls default to "WIN", which is wrong for schools and cities.
- NFL players: add `logo_bg` (team logo behind face). Colors: team colors, bright enough to read on dark backgrounds, and the two sides clearly different.

## 3. Hard rules (Carter's, non-negotiable)
- Length 1:10 to 1:30. Under a minute does not get monetized.
- Every ball moves at the exact same speed always; sword spin equal; equal damage. No hidden boosts, cooldowns, caps. Winner comes from seed choice, never physics rigging.
- Rule written on screen in one line and applied the same way every time.
- Everything that touches must DO something. If things cross/touch and nothing happens, it looks broken.
- Keep it simple: title, faces next to names in the A vs B line, rule, bar/HP, clock, arena.
- Text centered, faces/logos big, nothing covers the arena. Dark masculine look; background matches the sport.
- Wall bounces play a song (one note per bounce). Male yell on sword hits.
- Dropped formats, never use: HP ball duel, grow race, string cut, string circle.

## 4. Self-check (before upload)
Pull 5 frames (start, 25%, 50%, 75%, end) and look at them. Ask: is the goal obvious in 2 seconds? Text cut off or overlapping? Faces correct and big? Winner banner correct? Length 70 to 90s? Fix and re-render if anything fails.

## 5. Encode for upload (browser upload limit ~3.8MB)
```
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 out/X.mp4)
VB=$(python3 -c "print(int(3.55e6*8/$D/1000) - 40)")k
ffmpeg -y -i out/X.mp4 -vf fps=30 -c:v libx265 -preset slow -b:v $VB -x265-params pass=1:log-level=error -an -f mp4 /dev/null
ffmpeg -y -i out/X.mp4 -vf fps=30 -c:v libx265 -preset slow -b:v $VB -x265-params pass=2:log-level=error -tag:v hvc1 -c:a aac -b:a 40k -movflags +faststart queue/YYYY-MM-DD_slotN_name.mp4
```
Must be under 3.75MB. Copy the file into the session's starting folder (home directory) before uploading, since the browser upload only accepts files from there.

## 6. Upload
- Use Claude in Chrome (Carter's signed-in Chrome). If Chrome / the extension is unreachable, leave the encoded file in `queue/`, commit it, and the next run uploads it first.
- New tab: https://www.tiktok.com/tiktokstudio/upload?lang=en . Confirm the avatar is Sports Ball Breakout.
- Find the hidden file input, use file_upload. Wait until it shows "Uploaded" and 1080P.
- Decline popups that change settings (automatic content checks: Cancel). Dismiss tips ("Got it").
- Description: replace the filename with the planned caption (short question + "who you got" + 3 hashtags: league + both teams). Press Escape after hashtags.
- Do NOT add any TikTok sound/music (no Sounds button, no royalty-free sounds, no trending audio). The video's own audio only.
- Upload all 4 videos and click **Save draft** on each first.
- Then ONE SendUserMessage to Carter listing all 4: slot time, matchup, winner and why, caption. End with "Reply POST to schedule all 4."
- Only after Carter replies yes in this session: open each draft, set When to post = Schedule with its slot time (10:00 AM, 1:00 PM, 4:00 PM, 7:00 PM Eastern; confirm the picker's timezone) and confirm Schedule. If a slot time has already passed, use the next free hour. Then confirm all 4 show as Scheduled in Posts.
- If he asks to drop or change one, do that and schedule the rest. No reply = leave them in drafts.
- Close the tab. Delete the file from `queue/` after it is saved as a draft.

## 6b. Audit what works (evening run, slot 4, once a day)
- While in TikTok Studio, open Posts (https://www.tiktok.com/tiktokstudio/content) and read views, likes and comments for every post from the last 14 days.
- Save them to `state/performance.json` (date posted, caption, format, matchup, views, likes, comments, checked_on). Match posts to history.json entries by caption.
- Write 2 to 3 lines of takeaways at the top of performance.json under "insights": which formats, sports, matchups and title styles are winning or flopping. Keep it current, replace stale insights.
- Use the insights when writing the next daily plan: lean into what's winning, cut what keeps flopping.

## 6b2. Monday follower report (every Monday, in the one message to Carter)
- Every run: record today's follower count (TikTok Studio Analytics or the profile) in `state/weekly.json` under `daily_followers` {date: count}.
- On Mondays: open TikTok Studio, Analytics, Overview, range Last 7 days. Read video views, net followers and total followers. Save them in `state/weekly.json` under `weeks` {week_ending: {views, followers_gained, total_followers}}.
- At the top of the Monday message, compare with the previous week, plainly, e.g.: "This week you gained 150 followers and got 100,000 views. Last week you gained 100 followers and got 30,000 views, so this week was better." If there is no previous week saved yet, give this week's numbers and say it's the baseline.

## 6c. Experiment (one slot per day, slot 3)
- Slot 3 is the experiment slot: either a new format or a real twist on an existing one (new arena, new weapon type, team-vs-team, bracket/series part, different hook or title style).
- A new format must pass the purpose check BEFORE building: clear goal, a mechanism that drives it, a rule that fits on one line and applies every time, and everything on screen that touches does something. If it fails, don't build it.
- Build new renderers as new files (`name60.py`) in the same 60fps cairo style. Reuse helpers from turf60.py/weapon60.py. Equal speed, no hidden boosts, songs on bounces, all hard rules apply.
- Tag the experiment in history.json (`"experiment": "what was tried"`) so the audit can judge it. If an experiment beats the average views, add it to the regular rotation in section 2. If it flops twice, drop it and list it under dropped formats.

## 7. Wrap up
- Update `state/history.json` (date, slot, format, matchup, winner, status: drafted | queued), commit and push.
- On the evening run, add one line to the summary about what the audit found and what the next experiment will be.
- Send Carter a short summary: matchup, winner and why (Vegas favorite or fair run), length, status (in drafts, or queued because the laptop was asleep), anything missing (assets).
