# Beastly Stats daily run

Carter's bar chart race page (Dec 15 2026). One format, any topic, not only sports. No em dashes anywhere.

## The format is LOCKED
Carter, Dec 15: the NFL passing TD video is "actually perfect", and "let's not change the format ever". Never change the look, layout, sounds, pacing or length in race60.py. Only the data and the config change. Do not run experiments on this page.

## Daily
FROM DEC 16, 2026: 5 VIDEOS A DAY, 7 days a week (Carter, Dec 15), each on BOTH TikTok and Instagram at the same time, all through BUFFER.
Slots, Eastern: 12:00 PM, 2:00 PM, 5:00 PM, 7:30 PM, 9:45 PM. That is 5 videos and 10 Buffer posts a day. Carter no longer posts weekends by hand.
- DAILY MIX (Carter said ok, Dec 15): 2 sports, 1 money or business, 1 pop culture (names, movies, music, YouTube, games), 1 countries or world. If a group has nothing verifiable that day, fill from another. After the first week lean toward whatever gets views.
- Only post what is verified. If fewer than 5 topics check out, post fewer and tell Carter how many and why. Never pad with weak data.
- BUILD A DAY AHEAD (Carter, Dec 15). Every morning post the 5 marked READY for that day. Then, after all four pages are scheduled, ALWAYS build the next day's 5: data, cross-check, render, look at 5 frames, push to stats/queue/, and mark each "READY for <date>, <time>" in topics.md with its caption. Send Carter the next day's 5 in the wrap up so he can veto one. The morning message only needs to list them.
- Before posting a READY video, make sure nothing big changed overnight (a record broken, a person on the chart died). If it did, rebuild or swap it.
1. If topics.md has a READY video, use it. Otherwise take the next topic with data you can verify.
2. Get the data, write stats/data/NAME.csv and stats/configs/NAME.json, check stills, render, check 5 frames of the finished file.
3. Put it in stats/queue/, push, confirm the raw.githubusercontent.com link returns 200, schedule in Buffer.
4. Mark the topic USED with the date in topics.md and push. Delete the queue file only after Buffer shows both posts as sent.

## Data rules (commenters will catch mistakes)
- Real numbers only, from an official or well known dataset. Write the source in the config.
- Never make up a number or fill one in from memory. Every point in the CSV is a real number from a source. Gaps between two real data points are drawn as a straight line.
- ESTIMATES (Carter, Dec 15: "feel free to estimate" for YouTube subscribers): allowed for topics marked EST in topics.md, only as the line between real counts. Need a real count for every name at least about once a year and the newest count from this month. Carter does not want a long disclaimer (Dec 15), so just put APPROXIMATE in the normal small gray note, for example "SUBSCRIBERS, APPROXIMATE". Numbers are still never invented. The final top 10 must be real current numbers, never an estimate. If sources disagree badly, skip it.
- Check the final top 10 and at least 3 points along the way against a second source before rendering.
- Include everyone who was EVER in the top 10 at any point, not only today's top 10 (about 15 to 60 names). Leaving one out makes the ranking wrong.
- If the count starts at a certain year, say so in the subtitle ("SINCE 2000").
- Avoid topics with little movement. The still command prints lead changes; a good one has several names moving through the top 10.
- ALWAYS PICTURES FOR CHANNELS AND COMPANIES (Carter, Dec 17: "you should always do that"): every chart about channels, companies, brands, apps or teams gets the real channel photo or logo for every name, like stats/configs/youtube_channels.json. Official channel photos from the channel page are allowed, even when a person is in the photo. Charts of people (richest, names) still follow the rule below.
- PICTURES (Carter, Dec 15, wants more of them): company, team and channel logos and flags can come from the internet through Chrome; save them in library/. Photos of real people are not pulled from the web: use a face only if Carter put the picture in library/ or C:\Users\creev\Downloads himself, and ask him for the ones you need by name. All names in one chart get a picture or none do. No pictures is fine, the bars use the full width.

## Making one
`python3 stats/race60.py stats/configs/NAME.json still 2 20 40 60 78` writes still.png (look at it, do not commit it).
`python3 stats/race60.py stats/configs/NAME.json stats/queue/NAME.mp4` renders 1080x1920, 60fps, 1:19.
Needs pycairo, pandas, scipy, numpy, pillow, ffmpeg and the Inter font.
CSV: first column = year (number), one column per name, blank until it starts. Put names in the order ties should break.
Config keys: title (2 to 3 words is best), subtitle, note (small gray line: what is counted), end_line (a question that starts an argument), csv, source.
Optional: prefix "$", suffix "M", decimals, divide, label_mode "cumulative" (for running totals where a row means END of that period), looks {"Name": [[from_year, "hexcolor", "library/path.png" or null]]} (color and logo can change over time).
Example: stats/configs/nfl_passing_tds.json.

> **TIKTOK ONLY FROM DEC 21, 2026 (Carter: Instagram doesn't pay, not worth the extra Buffer slot).** The Instagram channel was removed from Buffer. Make ONE post per video on the TikTok channel. Ignore every Instagram instruction below and never ask about Instagram again.

## Buffer (since Dec 15, 2026; Metricool is no longer used)
Organization 6b16a7860e3ffb97dc6d3969, Essentials plan, 5 channels.
- TikTok: channel 6b2159b6b77058c040d299c7. Its username is thebeastcanclip but the profile name is BeastlyStats with the BS logo. Checked Dec 15: it IS the right account.
- Instagram: channel 6b215a2eb77058c040d2a17f, beastlystats.
For each video: call upload_asset once with the raw link, then create_post twice with the same asset id, same dueAt (Eastern offset), same caption, schedulingType automatic, mode customScheduled. The Instagram one also needs metadata {"instagram":{"type":"reel","shouldShareToFeed":true}}. Confirm both show status scheduled.
If Buffer answers "Bad Gateway" or "Service Unavailable", the post may still have been made: list_posts for that channel first, and only retry if it is not there, so nothing posts twice.
Carter sometimes posts his own clips on these two accounts. Never touch them.
If Buffer fails, send Carter the MP4 and caption with SendUserFile and say why.
Caption: short question + 3 hashtags.
Data notes (Dec 15): stats/data/build_2026-12-15.py shows how the first five were built. Country flags as PNG are in library/flags_png (made from library/flags with cairosvg). Leave the unit off the bars if it is long (put it in the note), or the top bar's value runs off the screen. If names swap places too fast to read, start the chart later.
