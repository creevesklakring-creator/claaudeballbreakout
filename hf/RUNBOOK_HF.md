# Hypothetically Football + Hypothetically Basketball daily run

Carter's two cartoon "What if" pages. Each day: 2 football videos, 2 basketball videos, posted through Buffer.
No em dashes anywhere (scripts, captions, messages).

## 0. Setup (every fresh session)
The engine uses absolute paths under /home/claude. Copy it there first:
```
cp -r hf/engine/batch3 /home/claude/batch3
cp -r hf/engine/hf112 /home/claude/hf112
cp -r hf/engine/hf52 /home/claude/hf52
cp hf/engine/common.py hf/engine/asr.py hf/engine/prev.py /home/claude/
pip install --break-system-packages pocketsphinx pillow numpy
```
ffmpeg must be installed. Video number N = next unused number (check hf/state.json "last_n"; start at 174).

## 1. Slots and Buffer
- Buffer org "My organization" 6b16a7860e3ffb97dc6d3969, timezone America/New_York.
- @hypothetically.football channel 6b19b8af5ead0a865d73e4e0: 12:00 PM and 8:00 PM Eastern.
- @hypotheticallybasketball channel 6b19c3165ead0a865d748e91: 2:00 PM and 6:00 PM Eastern.
- Re-check ids with list_channels if a call fails. Free plan: max 10 scheduled posts PER CHANNEL at one time (checked Dec 13), so each HF page has its own 10.
- Post like RUNBOOK.md section 6: push MP4 to hf/queue/ on main, confirm the raw.githubusercontent.com link returns 200, then create_post with schedulingType "automatic", mode "customScheduled", dueAt with -05:00, assets=[{video:{url:<raw link>}}]. Confirm status scheduled.
- Since Dec 15, call Buffer `upload_asset` with the raw link first and attach assets=[{video:{id:<asset id>}}].
- Delete hf/queue files whose posts show sent.

## 1a. How many a day (ElevenLabs budget, Carter Dec 15: no overages)
- The account drops from Pro (600K credits) to Creator (121K credits) on January 1, 2027 and renews on the 1st. A script costs about 1 credit per character, about 1,300 each, so Creator covers about 90 scripts a month with a small cushion for re-takes.
- Through December 31, 2026: 2 a day on EACH page (4 total). Plenty of Pro credits are left (449,774 on Dec 15), and unused ones expire at the downgrade.
- From January 2027, every month: days 1 to 14 = 2 a day on EACH page (4 total). Day 15 to the end of the month = 1 a day on EACH page (2 total): football 12:00 PM, basketball 2:00 PM. That is at most 90 scripts, about 117K credits.
- Keep scripts at 1,300 characters or less. Check the credits left on the ElevenLabs page each run. If what is left will not cover the rest of the month, drop to 1 a day early. Never buy extra credits.
- A script voiced ahead in December costs nothing from a later month, so it can be used on top of this schedule.

## 1b. Hook bank (Carter writes the hooks, Dec 9)
- Hooks come from hf/hook_bank.md, in order: next 2 unused NFL, next 2 unused NBA. Mark each USED with the date. A hook marked MADE already has a video in hf/queue/: schedule that video, don't remake it.
- Voice timing (Dec 12): the aligner drifts 1 to 3 s on these scripts. Map each sentence start to ffmpeg silencedetect silence_end times (cross-check with asr.txt words) and write all of them into batch3/fix.json.
- When a sport has 4 or fewer unused hooks left (2 days), ask Carter in the morning message: "I need 6 NBA hooks and 6 NFL hooks." Ask every day until he sends them.
- When he sends hooks (in this session or any message), add them to hook_bank.md exactly as written (fix obvious name spellings only) and push.
- If a sport runs out anyway, write that day's hooks yourself in his style (section 3) and flag them as yours.

## 2. Morning message (the ONLY thing before Carter says POST)
Send ONE SendUserMessage (also PushNotification): today's 4 hooks from the bank (or yours if the bank ran dry), numbered, with sport, slot time and a caption for each. No scripts. End with "Reply POST to make and schedule all 4, or tell me what to change."
Wait. If he edits a hook, use his version exactly. Only after POST: write, voice, render, schedule.

## 3. Hooks (what works, from Carter + page stats Dec 9)
- Hooks matter most. Mix lanes; never let one liked example become everything.
- Lane A, gross body: a body part produces a food or fluid during the player's signature move, and teammates or fans use it (Luka's belly button leaks ranch for teammates' wings; Jokic third nipple on his back lactates on no-look passes; T.J. Hockenson's nipples make honey Justin Jefferson puts on cereal then chicken). Nipple hair, butt hair (CENSORED bar), sweat, lint, umbilical cords.
- Lane B, topical meme satire: a widely known public reputation everyone already jokes about (Pelosi insider trading was "gold"; Davis Mills as a CCP spy; Arch Manning nepo "Arch Smith" got 100K). Politics stays lighthearted and bipartisan, never dunks on one side. No abortion.
- Celebrity crossovers do well (James Charles, MrBeast).
- Avoid: re-skinning an old gross hook onto new names (Dec NBA remixes flopped at 150 to 300 views), generic "is this valid" premises.
- Hard no: sex or romance with real people, real minors, cussing, jokes built on race, ethnicity or religion stereotypes (Carter asked once for "Jewish stuff": declined).
- Pending idea from Carter (use first): #51 in idea_log.txt (Hockenson honey). Its MP3 may already exist in Downloads as Hockenson_Honey_vo.mp3.

## 4. Scripts
- Fact-check every person named: current team, jersey number, coach. If unsure of a number, leave it out of the script.
- One hook line, no title. Written as spoken: numbers spelled out, no abbreviations, records as "three and eight".
- 65 to 75 seconds of voiceover (about 210 to 240 words). Must clear 60 seconds.
- Get to the gross or absurd part in the first few seconds. Use callbacks. End on one question, no "comment below".
- Captions should provoke: "Would this make Arch Manning a FRAUD?" style, not "Is this valid?".

## 5. Voice (needs Carter's computer)
- ALWAYS the Liam voice ("Liam - Energetic, Social Media Creator", Eleven v4). Carter, Dec 20: "make sure you're always using the Liam voice." Check the voice name on the page before every Generate; if anything else is selected, switch to Liam first. Never use another voice, even if an older MP3 in Downloads used one.
- Open https://elevenlabs.io/app/speech-synthesis/text-to-speech in Claude in Chrome (new tab). Voice "Liam - Energetic, Social Media Creator", model Eleven v4 (should already be set). Paste ONE script (Ctrl+A then type), click Generate speech, wait, then click the download icon in the bottom player bar.
- The MP3 lands in Carter's Downloads folder. Read it from there with the mcp__remote-devices__ file tools (stage it into the workspace). Chrome cannot hand the file over directly: do not try base64 or other workarounds.
- If the Downloads folder or Chrome is not reachable: write the 4 scripts in one copyable block, send them to Carter, and ask him to upload the MP3s. Do not skip silently.

## 6. Render (per video, folder /home/claude/hfN)
- `mkdir hfN; cp hf112/*.ttf hfN/; for f in base4.py fixcaps.py parts.py: sed s/hf112/hfN/ hf112/$f > hfN/$f`
- vo.mp3 into hfN (trim any title read aloud). Write dur.txt (ffprobe duration), sil.txt (silencedetect noise=-35dB d=0.3, lines "silence_start: x"/"silence_end: x"), vo.raw (16k mono s16le), asr.txt (`python3 ../asr.py vo.raw`).
- Add the script to batch3/scripts.py as `S[N] = """..."""`. Align: `cd batch3; python3 align.py N > ../hfN/al.txt`. Check al.txt times against asr.txt word times. The aligner often drifts on long scripts: hardcoded times MUST go in batch3/fix.json as {"N": {"sentence_index": seconds}} because build3.py re-runs align() and ignores edits to al.txt.
- Write batch3/sN.py (scene file). Copy the pattern of recent ones (s170 to s172 for NBA, s173+ for NFL): T = lambda i: SENT[i][0]; CHARS via player()/coach()/civ(); SCENES list (k, t, title); BG dict; frame(t). Never name a variable `st`. Optional helpers: poo.py, lak.py.
- Build `cd hfN && python3 ../batch3/build3.py N`, preview `python3 ../prev.py N t1 t2 ...` (tile0.jpg), look at it, fix overlaps, then `bash batch3/rend.sh N Name` (writes Name.mp4 and done.flag).
- Re-encode for Buffer if over ~50MB.

## 7. Looks (Carter's hardest rule; redos cost him money)
- Before drawing anyone, write down race/ethnicity, skin tone, hair (color, style, length), facial hair. Search the web. If search is empty, use what you know (family background: the Porter brothers are mixed, Black father and white mother). Never default to white.
- Read hf/looks.md first and add every new person to it. BEFORE RENDERING: open each real person's headshot from library/{nfl,nba}/players (grab it from ESPN if missing), then put a preview tile next to it and compare hair color, hair length and shape, and facial hair. Default 'short' hair and invented mustaches are how the Dart/Skattebo video went wrong (Dec 10): Dart has wavy golden-brown medium hair, Skattebo has short dark-brown hair and a full beard.
- Mixed players get mixed skin tones. Players with dreads get dreads. Basketball players: sleeveless jerseys and shorts, bare arms and legs.
- No logos anywhere. Team colors and numbers only. Butts get CENSORED bars.
- Cartoon settings for each scene, not plain backgrounds. Opening scene must look clearly football or basketball.

## 8. Wrap up
- Send Carter the 4 MP4s (SendUserFile) with times and captions after scheduling, plus any looks you were unsure about.
- Log each video in hf/idea_log.txt as RENDERED with date; update hf/state.json last_n. Commit and push to main.
