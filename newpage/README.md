# New sports page samples (Dec 21, 2026). NOT part of the daily run. Nothing here is posted until Carter picks formats.
No voiceover, every video over 1 minute, 1080x1920, 30 fps. Run from inside this folder.
- `SEED=1 python3 kick_vid.py out.mp4`: AI learns to kick a field goal. Real evolution training, new SEED = new video.
- `python3 land.py out.mp4`: NFL land grab map. Needs dl/games.csv (nflverse nfldata) and dl/package (npm us-atlas@3.0.1). Text for the ending is set by hand each week.
- `python3 quiz.py out.mp4`: guess the player. Check every career against nflverse WEEKLY rosters (the yearly file misses midseason moves, e.g. Cousins LV then MIN in 2026).
- `python3 strings.py find 0 80`, then `python3 strings.py out.mp4 SEED`: String Steal. Fair seeds, all teams can win.
