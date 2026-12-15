# Beastly Stats daily run

Carter's bar chart race page (Dec 15 2026). One format, any topic, not only sports. No em dashes anywhere.

## The format is LOCKED
Carter, Dec 15: the NFL passing TD video is "actually perfect", and "let's not change the format ever". Never change the look, layout, sounds, pacing or length in race60.py. Only the data and the config change. Do not run experiments on this page.

## Daily
1 video a day, 5:00 PM Eastern. Posted through METRICOOL, not Buffer.
1. If topics.md has a READY video, use it. Otherwise take the next topic with data you can verify.
2. Get the data, write stats/data/NAME.csv and stats/configs/NAME.json, check stills, render, check 5 frames of the finished file.
3. Put it in stats/queue/, push, confirm the raw.githubusercontent.com link returns 200, schedule in Metricool.
4. Mark the topic USED with the date in topics.md and push. Delete the queue file only after Metricool shows it published.

## Data rules (commenters will catch mistakes)
- Real numbers only, from an official or well known dataset. Write the source in the config.
- Never guess, estimate or fill in numbers from memory. Gaps between two real data points are drawn as a straight line. If a topic has big gaps or sources disagree, skip it and take the next one.
- Check the final top 10 and at least 3 points along the way against a second source before rendering.
- Include everyone who was EVER in the top 10 at any point, not only today's top 10 (about 15 to 60 names). Leaving one out makes the ranking wrong.
- If the count starts at a certain year, say so in the subtitle ("SINCE 2000").
- Avoid topics with little movement. The still command prints lead changes; a good one has several names moving through the top 10.
- Logos only from library/. Never put a photo of a person from the web in a video. No icons is fine, the bars use the full width.

## Making one
`python3 stats/race60.py stats/configs/NAME.json still 2 20 40 60 78` writes still.png (look at it, do not commit it).
`python3 stats/race60.py stats/configs/NAME.json stats/queue/NAME.mp4` renders 1080x1920, 60fps, 1:19.
Needs pycairo, pandas, scipy, numpy, pillow, ffmpeg and the Inter font.
CSV: first column = year (number), one column per name, blank until it starts. Put names in the order ties should break.
Config keys: title (2 to 3 words is best), subtitle, note (small gray line: what is counted), end_line (a question that starts an argument), csv, source.
Optional: prefix "$", suffix "M", decimals, divide, label_mode "cumulative" (for running totals where a row means END of that period), looks {"Name": [[from_year, "hexcolor", "library/path.png" or null]]} (color and logo can change over time).
Example: stats/configs/nfl_passing_tds.json.

## Metricool
Find the Metricool tools with ToolSearch "metricool". Get the brand list first and use only the brand whose TikTok is Beastly Stats (renamed by Carter from his clipping account; handle not confirmed yet). If no brand clearly matches, do not post: send Carter the file and ask.
Create the post with autoPublish true, provider tiktok, media = the raw link, 5:00 PM America/New_York, then read it back to confirm. Never touch other posts or brands there.
If Metricool tools are missing or fail, send Carter the MP4 and caption with SendUserFile and say why. Do not use Buffer for this page.
Caption: short question + 3 hashtags.
