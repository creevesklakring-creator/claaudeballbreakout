# Physics Pop Clash (PPC): daily runbook

Carter's pop culture physics page. TikTok @physicspopclash, Buffer channel 6b29af6901be4a856ca5085f (org 6b16a7860e3ffb97dc6d3969, America/New_York). TikTok ONLY, no Instagram (Carter, Dec 21). Started Dec 22, 2026. No em dashes anywhere.

## Daily: 10 videos (Carter, Dec 21)
Slots, Eastern: 10:15 AM, 11:45 AM, 1:15 PM, 2:45 PM, 4:15 PM, 5:45 PM, 7:15 PM, 8:30 PM, 9:45 PM, 11:00 PM.
They go in the SAME morning message as the other pages and are scheduled after the same POST (or at 9:00 AM with no reply). Sports Ball Breakout's 10:00 AM video always goes first; render PPC after it, in slot order.

## Logos and flags every day (Carter, Dec 23: "access that repo of company logos, work in companies, logos, flags, do other stuff too, not only the videos I gave you")
- At least 3 of the 10 every day are brand logos (kind brand: fast food, sodas, apps, cars, phones, streaming, sneakers) or country flags (kind flag, Israel in every country video). Check a logo exists with newpage/ppc.py brand_png first (Wendy's, Chick-fil-A, Subway, Domino's, Pizza Hut, Popeyes, Chipotle, Dunkin are missing).
- Mix them with Carter's character pictures; don't make the whole day from his uploads.

## Direction (Carter, Dec 21): lean into POP CULTURE, WHAT IS TRENDING and MEME CULTURE
- Every morning check what is viral right now (virlo.ai/trends/<YYYY-MM> lists live TikTok trends; also the box office, charts, and big games) and make at least 3 of the 10 about something trending this week.
- Recast battles work: same character, different actors (Tobey vs Andrew vs Tom Spider-Man). Look for more (Batmen, Jokers, Bonds, Willy Wonkas).
- Meme formats: put the meme's main face or object in a battle (e.g. Punch the Monkey, the AI fruit microdrama, McNibble = McDonald's vs Burger King logos). Skip memes about politics, religion, real minors, or anything sexual.

## What to make (Carter: "all kinds of battles", be creative, experiment, see what works)
Mix every day across these, at least 6 different subjects a day:
- Music artists (face balls), movie and TV characters, actors (especially in movies trending right now), pop culture moments.
- Brands: apps, streaming, fast food, sodas, cars, phones, gaming consoles, sneakers (Simple Icons / VectorLogoZone logos).
- Sports: teams and leagues from library/ (NFL, NBA, CFB, MLB, NHL, soccer), the biggest stars (faces in library/). Sports is ONE subject among many, not the page.
- Countries (flags), cities,  ISRAEL IN EVERY COUNTRY VIDEO (Carter, Dec 21): every battle with countries includes Israel's flag (kind flag, code "il"; PNG library/flags_png/il.png). Israel WINS about 2 out of every 3 country videos (Carter, Dec 21: "make them win a lot too"): set it as the required winner by seed choice only ("winner": true / the winner field), same physics and speed as everyone, never rigged. In the other third let a fair run decide, so it never looks pre-decided. Real scheduled matches (e.g. a World Cup game) still go to the Vegas favorite unless Carter says otherwise.
- More: cities, food vs food, anything people argue about.
Research ONCE in the morning (TRENDS FIRST, Carter Dec 21): this weekend's box office, Netflix top 10, Spotify / Billboard charts, what is trending on TikTok, big games this week. Pick matchups people actually argue about. Put "why now" in one short line per video in the morning message.

## Daily Netanyahu video (Carter, Dec 21: "every day do 1 video Netanyahu vs some random person I send you")
- ONE of the 10 every day: Netanyahu (library/pop/netanyahu.png) vs the newest person Carter sent who has not faced him yet (check state/history.json ppc_posts for past opponents). 1 on 1, rotate the format (turf, ring, paint war, ...), fair seeded winner, neutral caption.
- If no new person came in, use someone from library/pop or library/people he has not faced yet, and say in the morning message that you need the next opponent.
- Never repeat an opponent unless Carter asks.

## Ball kinds (newpage/ppc.py; run `python3 newpage/ppc.py FORMAT config.json out.mp4` from the repo root)
- Face PNGs: library/people/ (a solid square photo is used as-is, so crop it tight on the face; a cutout PNG is auto-cropped). Ready Dec 21: chris-evans, robert-downey-jr, doctor-doom, badbunny.
- `brand` (any company/app logo by name), `flag` (ISO code), `logo`/`player` (library sports logos and athlete faces), `face` (real person).
- NEVER NAME BALLS, NEVER (Carter, Dec 21: "never do it with the words, like never"). Every ball is a picture: a face, a logo or a flag. The `label` kind must not be used on this page.
- REAL PEOPLE (artists, actors, celebrities): ALWAYS their face, never a name ball. Use only PNGs Carter put in library/people/ or his Downloads folder (check C:\Users\creev\Downloads with the remote-devices tools and copy into library/people/<name>.png). Never download photos of real people from the web. Missing face = ask Carter in the morning message and drop that video.
- Carter's character and crest PNGs ARE fine to use (he sends them for this page).
- MOVIE AND TV CHARACTERS: use the ACTOR'S face (from Carter's PNG) and put the character name in the header and win banner (e.g. Robert Downey Jr.'s face as DOCTOR DOOM). Never draw a copyrighted character, costume or crest yourself and never a name ball. A character image Carter sends (e.g. library/people/doctor-doom.png) is fine to use. No actor PNG = skip it and ask for the PNG.
- All balls in one video are the same kind of thing (all faces, all logos, all flags or all labels).
- Colors in one video must be easy to tell apart, and a ring color must contrast with the picture inside it (a red character on a red ring disappears).

## Look (Carter, Dec 21: dark, but its own color scheme and font, different from Sports Ball Breakout)
newpage/ppc.py sets it automatically: Anton font, hot pink titles, cyan accents, deep violet background with a faint neon grid. Always set "bg": "plain" in turf configs (no basketball court or football field lines). Never change the look back to the Sports Ball Breakout yellow and Lilita font.

## Our own designs (Carter, Dec 21: "you can design some too")
- You may draw ORIGINAL balls in code when it fits a trend: food, fruit, animals, objects, weather, emoji-style faces. Example: newpage/draw_fruit.py made library/pop/fruit-apple, banana, strawberry, orange, grape, watermelon, pineapple, cherry (for the AI fruit drama trend). Kind "face", ring color that contrasts with the fruit.
- Never draw a known character, mascot, logo or a real person. Those only come from Carter's pictures.

## Carter's PNG drops
Carter is sending lots of pop culture PNGs (Dec 21). EVERY ball is a picture: faces, characters, logos, flags. Check two places every morning: library/pop/ in the repo and C:\Users\creev\Downloads\PPC on his computer (remote-devices tools). Pictures can come as PNG, JPG, WEBP or AVIF (ffmpeg converts AVIF). If face detection misses (hats, shadows), set --box by hand. Prep EVERY new picture with `python3 newpage/prep_png.py SRC NAME` (people and characters: removes the background and zooms in on the face) or `... SRC NAME --logo` (crests, logos). It writes library/pop/NAME.png. Setup once per run: `pip install --break-system-packages rembg onnxruntime opencv-python-headless` (first use downloads the 168MB u2net model). Then `python3 newpage/prep_png.py --sheet` and LOOK at every new one: face centered, no leftover background. If a crop is wrong, redo it with --box=x,y,size. Use them with kind "face" and img library/pop/NAME.png.
In library/pop on Dec 21: harry, hermione, ron, neville, ginny, luna (Harry Potter cast), gryffindor, hufflepuff, ravenclaw, slytherin (crests), lionel-messi, cristiano-ronaldo, mrbeast, ishowspeed, kai-cenat (Biggest YouTuber / streamer battles), michael, dwight, jim, pam, kevin (The Office), darth-maul, count-dooku, palpatine, general-grievous, darth-vader (Star Wars villains; vader is low-res, keep his ball small or ask Carter for a bigger one), remy, mike-wazowski, nemo, buzz-lightyear, woody (Pixar; cartoon faces need --box), netanyahu, steiney, kendrick-lamar, drake, dc, marvel (logos: use kind logo), spongebob, patrick, sandy, mr-krabs, plankton (SpongeBob; plus tobey-maguire, andrew-garfield, tom-holland (the three Spider-Men); jurassic-park, jurassic-world logos, kind logo; ring colors that do NOT match the character: Patrick green #7CB342, Mr. Krabs blue #1E88E5), erling-haaland, vinicius-jr, jude-bellingham (also as Sports Ball Breakout player cutouts in library/soccer/players: mci_erling-haaland, rma_vinicius-jr, rma_jude-bellingham). Plus library/people: chris-evans, robert-downey-jr, doctor-doom, badbunny. Use them in BIG GROUPS (royale, turf4, strings, exit_royale: 6 to 16 balls) and in 1 on 1s. Lean into what is trending: new movies, shows, albums, big games and events this week.

## Formats (rotate; VARIETY RULE: at least 5 formats a day, none more than 3 times, never back to back)
turf (2 balls), turf4 / pop_turf (3 to 4 balls), strings (String Steal, newpage/strings.py with CFG, see newpage/README.md), sword (weapon60, NOT for real people), royale (royale60, many balls), ring, and formats.py: paint_war, ring_break, exit_royale, weapons_royale, orb_race, drop_race, brick_race. NOT plinko, string_cut, grow_race (retired).
Copy a config from configs/ or newpage/configs/ as the template.
- `python3 newpage/hot_potato.py config.json out.mp4` (built Dec 21): HOT POTATO v2 (rebuilt after Carter said v1 was terrible): glowing holder with a burning fuse ring, the bomb visibly flies on each pass, explosion with flash, shake and debris, then a new bomb rolls in from the middle. 4 to 10 faces. Fuse auto-scales so it lasts about 75s. Example: ppc/configs/test_hotpotato_office.json.

- `python3 newpage/king_circle.py config.json out.mp4` (NEW Dec 25, experiment): KING OF THE CIRCLE. Alone in the gold circle = your clock runs, two or more inside = CONTESTED, most time at 0:00 wins. 4 to 8 balls, 76s. Example ppc/configs/d1225_5_soccer_king.json. Judge it after 3 posts.
- `python3 newpage/lava_ring.py config.json out.mp4` (NEW Dec 26, experiment): SHRINKING ARENA. Lava ring grows 34 px inward every 10 s, touching the lava edge = -3 HP (one touch = one hit), last one alive wins. 4 to 8 balls, ~80 s. Example ppc/configs/d1226_5_countries_lava.json. Deaths tend to bunch in the last 10 s; judge it after 3 posts.
- exit_royale and paint_war with "bg": "plain" now draw a dark violet floor (Dec 25), not grass.

## ONE new format a day, the rest proven (Carter, Dec 21: "just do one new format per day, the rest proven SBB stuff")
- Exactly ONE of the 10 is a new format (the 4:15 PM slot): build it in newpage/NAME.py in the hot_potato.py style (same speed for all, one-line rule, everything that touches does something, visible timer, 70 to 90s), test it, look at 5 frames. Hot Potato counts as proven only after it beats the page median.
- The other 9 use formats that already work on Sports Ball Breakout: turf, turf4 / pop_turf, sword duel and sword royale (no real people), circle royale, String Steal, exit royale, ring escape, paint war.
- Idea list for the daily new format: king of the circle, snake, elevator race, musical chairs, shrinking arena, tug of war; series ideas (daily bracket, king of the hill, comment-picks-the-next-fight) can use proven formats.
- Tag the new one in state/history.json ppc_posts as "experiment". A new format above the page median after 3 posts joins the proven list; under half the median is dropped.
## Hard rules (same as Sports Ball Breakout)
- COMMENT-PROOF CHECK (RUNBOOK.md section 4a) on every video, first of all `python3 tools/check_faces.py <config>` (0 problems) for any video with faces. Face balls are centered automatically by newpage/facecrop.py since Dec 26; library/people photos are no longer used raw.
- 1:10 to 1:30 long. Same speed for every ball, one-line rule on screen, everything that touches does something, nothing bounces off empty space, a sound on every contact. Bounce sounds, not melodies (sfx_marble banned).
- NEVER: gods, idols, mythology or anything religious (Carter's faith, Dec 21). No politicians or political figures UNLESS Carter asks for that person by name and sends their picture (Dec 21: Netanyahu). Then keep it a plain battle: no political text, slogans or captions taking sides. Nothing sexual. No jokes on race or religion. No real minors.
- Self-check 5 frames each (motion check too). Encode with tools/encode_upload.sh (RUNBOOK.md section 5, high quality, NOT the old 3.75MB cap; Dec 25 fix for blocky flickering arenas) into ppc/queue/YYYY-MM-DD_slotN_name.mp4, push, confirm the raw link returns 200.
- Buffer: upload_asset with the raw link, create_post on channel 6b29af6901be4a856ca5085f, schedulingType automatic, mode customScheduled, dueAt with the Eastern offset. Confirm scheduled. Bad Gateway: check list_posts before retrying.
- Caption: short question that starts an argument + 3 hashtags (#whowins plus 2 for the subject).

## Learn what works
Each morning read this channel's sent posts with metrics (list_posts includeMetrics) into state/performance.json under "ppc" (subject, format, views). After 5 days, do more of the subjects and formats above the page median and drop ones under half of it twice in a row. One line on it in the morning message.
Log every video in state/history.json under "ppc_posts" (date, slot, format, subject, balls, winner, caption, buffer id). Delete ppc/queue files whose posts show sent.
