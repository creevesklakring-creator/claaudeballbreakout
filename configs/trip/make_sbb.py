"""Builds every Sports Ball Breakout config for Carter's trip (Dec 29, 2026 to Jan 11, 2027), 7 a day.
Run from the repo root: python3 configs/trip/make_sbb.py  ->  configs/trip/sbb/<date>_s<N>_<name>.json + configs/trip/sbb_plan.json
Lines: Fox Sports CFP quarterfinal odds (DK, Dec 23) and ESPN / SportsBrackets Week 17 (Dec 22-24). Game winner = Vegas favorite,
except the choke video (Saints @ Falcons, Jan 1: Falcons lead then blow it, Carter's choke rule)."""
import json, os, copy
os.makedirs("configs/trip/sbb", exist_ok=True)
SLOTS = ["10:00", "12:00", "2:30", "4:30", "6:30", "8:30", "10:30"]
NBA, NFL, NL, FL, CL, SO = "library/nba/players/", "library/nfl/players/", "library/nba/logos/", "library/nfl/logos/", "library/cfb/logos/", "library/soccer/players/"
T_TURF = json.load(open("configs/d1225_t1_jokic_curry.json")); T_SW = json.load(open("configs/d1225_s2_sas_nyk.json"))
T_PUSH = json.load(open("configs/d1225_n6_ten_lv.json")); T_GG = json.load(open("configs/d1225_g3_ari_no.json"))
T_HP = json.load(open("configs/d1225_h5_nfl_xmas_hotpotato.json")); T_EX = json.load(open("configs/d1225_x8_rb_exit.json"))
T_T4 = json.load(open("configs/d1224_w8_nfl_xmas_turf4.json"))
SONGS = ["sfx_wood", "sfx_tap", "sfx_chime", "sfx_pop", "sfx_kalimba", "sfx_drop"]
NFLT = dict(ari="CARDINALS", atl="FALCONS", bal="RAVENS", buf="BILLS", car="PANTHERS", chi="BEARS", cin="BENGALS", cle="BROWNS", dal="COWBOYS", den="BRONCOS", det="LIONS", gb="PACKERS",
            hou="TEXANS", ind="COLTS", jax="JAGUARS", kc="CHIEFS", lac="CHARGERS", lar="RAMS", lv="RAIDERS", mia="DOLPHINS", min="VIKINGS", ne="PATRIOTS", no="SAINTS", nyg="GIANTS",
            nyj="JETS", phi="EAGLES", pit="STEELERS", sea="SEAHAWKS", sf="49ERS", tb="BUCCANEERS", ten="TITANS", was="COMMANDERS")
NBAT = dict(atl="HAWKS", bos="CELTICS", cle="CAVALIERS", den="NUGGETS", det="PISTONS", gsw="WARRIORS", hou="ROCKETS", ind="PACERS", lac="CLIPPERS", lal="LAKERS", mem="GRIZZLIES", mia="HEAT",
            mil="BUCKS", min="TIMBERWOLVES", nop="PELICANS", nyk="KNICKS", okc="THUNDER", orl="MAGIC", phi="76ERS", phx="SUNS", por="TRAIL BLAZERS", sac="KINGS", sas="SPURS", tor="RAPTORS", was="WIZARDS",
            dal="MAVERICKS", chi="BULLS", bkn="NETS", cha="HORNETS", utah="JAZZ")
CFB = dict(mia=("MIAMI", "#F47321"), utah=("UTAH", "#CC0000"), iowa=("IOWA", "#FFCD00"), nd=("NOTRE DAME", "#C99700"), byu=("BYU", "#0062B8"), uga=("GEORGIA", "#BA0C2F"),
           tex=("TEXAS", "#BF5700"), wake=("WAKE FOREST", "#9E7E38"))
def nfl_logo(t): return dict(kind="logo", name=NFLT[t], img=FL + t + ".png", color="#FFFFFF", win_text=NFLT[t] + " WIN!")
def nba_logo(t): return dict(kind="logo", name=NBAT[t], img=NL + t + ".png", color="#FFFFFF", win_text=NBAT[t] + " WIN!")
def cfb_logo(t):
    n, c = CFB[t]; return dict(kind="logo", name=n, img=CL + t + ".png", color="#FFFFFF", win_text=n + (" WINS!" if n in ("MIAMI", "UTAH", "IOWA", "NOTRE DAME", "BYU", "GEORGIA", "TEXAS", "WAKE FOREST") else " WIN!"))
def pl(f, name):   # f like "nfl:buf_josh-allen" / "nba:den_nikola-jokic" / "so:rma_vinicius-jr"
    lg, fn = f.split(":"); team = fn.split("_")[0]
    base = dict(nfl=NFL, nba=NBA, so=SO)[lg]; d = dict(kind="player", name=name, img=base + fn + ".png", color="#FFFFFF", win_text=name + " WINS!")
    if lg == "nfl": d["logo_bg"] = FL + team + ".png"
    if lg == "nba": d["logo_bg"] = NL + team + ".png"
    return d
P = {  # short names -> library file
 "ALLEN": "nfl:buf_josh-allen", "MAHOMES": "nfl:kc_patrick-mahomes", "LAMAR": "nfl:bal_lamar-jackson", "BURROW": "nfl:cin_joe-burrow", "HERBERT": "nfl:lac_justin-herbert", "STROUD": "nfl:hou_cj-stroud",
 "HURTS": "nfl:phi_jalen-hurts", "DANIELS": "nfl:was_jayden-daniels", "GOFF": "nfl:det_jared-goff", "LOVE": "nfl:gb_jordan-love", "LAWRENCE": "nfl:jax_trevor-lawrence", "NIX": "nfl:den_bo-nix",
 "PURDY": "nfl:sf_brock-purdy", "STAFFORD": "nfl:lar_matthew-stafford", "WARD": "nfl:ten_cam-ward",
 "BIJAN": "nfl:atl_bijan-robinson", "GIBBS": "nfl:det_jahmyr-gibbs", "HENRY": "nfl:bal_derrick-henry", "TAYLOR": "nfl:ind_jonathan-taylor", "COOK": "nfl:buf_james-cook", "JEANTY": "nfl:lv_ashton-jeanty",
 "CMC": "nfl:sf_christian-mccaffrey", "WALKER": "nfl:kc_kenneth-walker", "SKATTEBO": "nfl:nyg_cam-skattebo", "BUCKY": "nfl:tb_bucky-irving", "CHUBA": "nfl:car_chuba-hubbard",
 "CHASE": "nfl:cin_jamarr-chase", "JEFFERSON": "nfl:min_justin-jefferson", "LAMB": "nfl:dal_ceedee-lamb", "JSN": "nfl:sea_jaxon-smith-njigba", "NABERS": "nfl:nyg_malik-nabers",
 "LONDON": "nfl:atl_drake-london", "MCCONKEY": "nfl:lac_ladd-mcconkey", "EGBUKA": "nfl:tb_emeka-egbuka", "AMON-RA": "nfl:det_amon-ra-st-brown", "PICKENS": "nfl:dal_george-pickens",
 "HIGGINS": "nfl:cin_tee-higgins", "ODUNZE": "nfl:chi_rome-odunze", "GOLDEN": "nfl:gb_matthew-golden", "GODWIN": "nfl:tb_chris-godwin", "KUPP": "nfl:sea_cooper-kupp", "BURDEN": "nfl:chi_luther-burden",
 "BOWERS": "nfl:lv_brock-bowers", "KELCE": "nfl:kc_travis-kelce", "KITTLE": "nfl:sf_george-kittle", "LAPORTA": "nfl:det_sam-laporta", "MCBRIDE": "nfl:ari_trey-mcbride", "WARREN": "nfl:ind_tyler-warren",
 "PITTS": "nfl:atl_kyle-pitts", "KINCAID": "nfl:buf_dalton-kincaid", "LOVELAND": "nfl:chi_colston-loveland", "HOCKENSON": "nfl:min_tj-hockenson", "PARSONS": "nfl:gb_micah-parsons", "GARRETT": "nfl:lar_myles-garrett",
 "DART": "nfl:nyg_jaxson-dart",
 "LUKA": "nba:lal_luka-doncic", "JOKIC": "nba:den_nikola-jokic", "SHAI": "nba:okc_shai-gilgeous-alexander", "ANT": "nba:min_anthony-edwards", "GIANNIS": "nba:mia_giannis-antetokounmpo",
 "EMBIID": "nba:phi_joel-embiid", "CURRY": "nba:gsw_stephen-curry", "BRUNSON": "nba:nyk_jalen-brunson", "TATUM": "nba:bos_jayson-tatum", "JAYLEN BROWN": "nba:phi_jaylen-brown",
 "WEMBY": "nba:sas_victor-wembanyama", "CHET": "nba:okc_chet-holmgren", "CADE": "nba:det_cade-cunningham", "PAOLO": "nba:orl_paolo-banchero", "KD": "nba:hou_kevin-durant", "KAWHI": "nba:tor_kawhi-leonard",
 "BOOKER": "nba:phx_devin-booker", "KAT": "nba:nyk_karl-anthony-towns", "MITCHELL": "nba:cle_donovan-mitchell", "MAXEY": "nba:phi_tyrese-maxey", "JA": "nba:por_ja-morant", "SENGUN": "nba:hou_alperen-sengun",
 "ZION": "nba:nop_zion-williamson", "EDEY": "nba:mem_zach-edey", "CLINGAN": "nba:por_donovan-clingan", "FLAGG": "nba:dal_cooper-flagg", "LEBRON": "nba:phi_lebron-james", "BAM": "nba:mia_bam-adebayo",
 "GOBERT": "nba:min_rudy-gobert", "TRAE": "nba:was_trae-young", "SIAKAM": "nba:ind_pascal-siakam", "FRANZ": "nba:orl_franz-wagner",
}
def p(n): return pl(P[n], n)
out, plan = [], {}
def add(day, slot, kind, name, cfg, caption, winner):
    k = len([o for o in out if o[0] == day]); fn = f"configs/trip/sbb/{day}_s{k+1}_{name}.json"
    json.dump(cfg, open(fn, "w"), indent=1); out.append((day, slot, kind, fn, caption, winner))
def seed(): return 30000 + 100 * len(out)
def turf(day, a, b, title, caption, bg="court", win="any", logos=None):
    c = copy.deepcopy(T_TURF); L, R = (logos if logos else (p(a), p(b)))
    c.update(title=title, end_line=f"{L['name']} OR {R['name']}? COMMENT IT", left=L, right=R, bg=bg, winner=win, seed=seed(), song=SONGS[len(out) % 6])
    add(day, SLOTS[len([o for o in out if o[0] == day])], "turf", f"{L['name']}_{R['name']}".lower().replace(" ", "-"), c, caption, {"any": "fair run", "left": L["name"], "right": R["name"]}[win])
def sword(day, a, b, title, caption, bg="field", win=None):
    c = copy.deepcopy(T_SW); A, B = a, b
    if win == 0: A = dict(A, winner=True)
    if win == 1: B = dict(B, winner=True)
    c.update(title=title, end_line=f"{a['name']} OR {b['name']}? COMMENT IT", players=[A, B], bg=bg, seed=seed(), song=SONGS[len(out) % 6])
    add(day, SLOTS[len([o for o in out if o[0] == day])], "sword", f"{a['name']}_{b['name']}".lower().replace(" ", "-"), c, caption, [a["name"], b["name"]][win] if win is not None else "fair run")
def push(day, a, b, title, caption, win="any", choke=None):
    c = copy.deepcopy(T_PUSH); c.update(title=title, end_line=f"{a['name']} OR {b['name']}? COMMENT IT", left=a, right=b, winner=win, seed=seed(), song=SONGS[len(out) % 6])
    if choke: c["choke"] = choke; c["tries"] = 6000
    add(day, SLOTS[len([o for o in out if o[0] == day])], "push", f"{a['name']}_{b['name']}".lower().replace(" ", "-"), c, caption, {"any": "fair run", "left": a["name"], "right": b["name"]}[win] + (" (CHOKE: " + {"left": a, "right": b}[choke]["name"] + " blow the lead)" if choke else ""))
def goalgap(day, a, b, info, caption, win):
    c = copy.deepcopy(T_GG); w, l = win, 1 - win
    pats = [[[w], [l, w], [w], [l]], [[l], [w], [w, l], [w]], [[w], [l], [l, w], [w]], [[w, l], [w], [l], [w]]]
    c.update(info=info, end_line=f"{a['name']} OR {b['name']}? COMMENT IT", teams=[a, b], seed=seed(), goals=pats[len(out) % 4])
    add(day, SLOTS[len([o for o in out if o[0] == day])], "goalgap", f"{a['name']}_{b['name']}".lower().replace(" ", "-"), c, caption, [a["name"], b["name"]][win])
def hot(day, title, players, caption, end, not_winner=(), bg="field"):
    c = copy.deepcopy(T_HP); c.update(title=title, players=players, seed=seed(), end_line=end, bg=bg, tries=600)
    if not_winner: c["not_winner"] = list(not_winner)
    add(day, SLOTS[len([o for o in out if o[0] == day])], "hotpotato", title.split(":")[0].lower().replace(" ", "-")[:24], c, caption, "fair run" + (f" (not {', '.join(not_winner)})" if not_winner else ""))
def exitr(day, title, teams, caption, end, win_idx, bg="field"):
    c = copy.deepcopy(T_EX); t2 = [dict(t) for t in teams]
    for t in t2: t.pop("winner", None)
    t2[win_idx]["winner"] = True; c.update(title=title, teams=t2, seed=seed(), end_line=end, bg=bg)
    add(day, SLOTS[len([o for o in out if o[0] == day])], "exit", title.lower().replace(" ", "-").replace("?", "")[:24], c, caption, t2[win_idx]["name"] + " (random pick)")
def turf4(day, title, teams, caption, end, win_idx, bg="field"):
    c = copy.deepcopy(T_T4); t2 = [dict(t) for t in teams]
    for t in t2: t.pop("winner", None)
    t2[win_idx]["winner"] = True; c.update(title=title, teams=t2, seed=seed(), end_line=end, bg=bg, song=SONGS[len(out) % 6])
    add(day, SLOTS[len([o for o in out if o[0] == day])], "turf4", title.split(":")[0].lower().replace(" ", "-")[:24], c, caption, t2[win_idx]["name"])
import random
R = random.Random(1229)
def rnd(n): return R.randrange(n)
NB = lambda t: nfl_logo(t)
# ---------------- Dec 29 (Tue) ----------------
D = "2026-12-29"
goalgap(D, cfb_logo("mia"), cfb_logo("utah"), "MIAMI vs UTAH | FIESTA BOWL WED 7:30 ET", "Miami or Utah in the Fiesta Bowl? #cfb #collegefootball #cfp", 0)
turf(D, "LUKA", "JOKIC", "WHO'S BETTER?", "Luka or Jokic? Who's better? #nba #luka #jokic", win="left")
push(D, NB("bal"), NB("cin"), "RAVENS @ BENGALS | THU 8:15 ET", "Ravens @ Bengals on New Year's Eve. Who wins? #nfl #bengals #ravens", win="right")
hot(D, "CFP HOT POTATO: WHO SURVIVES?", [cfb_logo(t) for t in ["mia", "utah", "iowa", "nd", "byu", "uga", "tex", "wake"]], "College Football Playoff hot potato 💣 Who survives? #cfb #cfp #collegefootball", "WHO WINS THE TITLE? COMMENT IT", not_winner=["GEORGIA"])
turf(D, "BOWERS", "KELCE", "WHO'S THE BETTER TE?", "Bowers or Kelce? Who's the better TE? #nfl #raiders #chiefs", bg="field")
Q8 = ["ALLEN", "MAHOMES", "LAMAR", "BURROW", "HERBERT", "STROUD", "HURTS", "DANIELS"]
exitr(D, "WHICH QB SURVIVES?", [p(n) for n in Q8], "Which QB survives? #nfl #quarterback #nflfootball", "WHO'S THE BEST QB? COMMENT IT", rnd(8))
turf(D, "SHAI", "ANT", "WHO'S BETTER?", "Shai or Ant? Who's better? #nba #shai #anthonyedwards")
# ---------------- Dec 30 ----------------
D = "2026-12-30"
goalgap(D, cfb_logo("iowa"), cfb_logo("nd"), "IOWA vs NOTRE DAME | COTTON BOWL JAN 1 12 ET", "Iowa or Notre Dame in the Cotton Bowl? #cfb #notredame #iowa", 1)
turf(D, "BIJAN", "GIBBS", "WHO'S THE BETTER RB?", "Bijan or Gibbs? Who's the better RB? #nfl #falcons #lions", bg="field")
push(D, NB("was"), NB("jax"), "COMMANDERS @ JAGUARS | SAT 4:30 ET", "Commanders @ Jaguars Saturday. Who wins? #nfl #jaguars #commanders", win="right")
hot(D, "NBA BIGS HOT POTATO: WHO SURVIVES?", [p(n) for n in ["JOKIC", "WEMBY", "EMBIID", "KAT", "BAM", "SENGUN", "GOBERT", "CHET"]], "NBA bigs hot potato 💣 Who survives? #nba #jokic #wemby", "WHO'S THE BEST BIG MAN? COMMENT IT", bg="court")
turf(D, "JEFFERSON", "AMON-RA", "WHO'S THE BETTER WR?", "Jefferson or Amon-Ra? Who's the better WR? #nfl #vikings #lions", bg="field")
sword(D, p("PARSONS"), p("GARRETT"), "WHO'S THE BETTER PASS RUSHER?", "Parsons or Garrett? Who's the better pass rusher? #nfl #packers #rams")
turf(D, "GIANNIS", "EMBIID", "WHO'S BETTER?", "Giannis or Embiid? Who's better? #nba #giannis #embiid")
# ---------------- Dec 31 ----------------
D = "2026-12-31"
goalgap(D, cfb_logo("byu"), cfb_logo("uga"), "BYU vs GEORGIA | PEACH BOWL JAN 1 4 ET", "BYU or Georgia in the Peach Bowl? #cfb #georgia #byu", 1)
turf(D, "HERBERT", "STROUD", "WHO'S THE BETTER QB?", "Herbert or Stroud? Who's the better QB? #nfl #chargers #texans", bg="field")
push(D, NB("kc"), NB("lac"), "CHIEFS @ CHARGERS | SAT 8:00 ET", "Chiefs @ Chargers Saturday night. Who wins? #nfl #chiefs #chargers", win="left")
hot(D, "WR HOT POTATO: WHO SURVIVES?", [p(n) for n in ["CHASE", "JEFFERSON", "LAMB", "JSN", "NABERS", "LONDON", "MCCONKEY", "EGBUKA"]], "WR hot potato 💣 Which receiver survives? #nfl #wr #nflfootball", "WHO'S THE BEST WR? COMMENT IT")
turf(D, "CURRY", "BRUNSON", "WHO'S BETTER?", "Curry or Brunson? Who's better? #nba #stephcurry #jalenbrunson")
turf4(D, "NFC NORTH: WHO WINS?", [NB(t) for t in ["gb", "chi", "det", "min"]], "NFC North 4-way. Who wins? #nfl #bears #packers", "WHO WINS THE NFC NORTH? COMMENT IT", 1)
turf(D, "TATUM", "JAYLEN BROWN", "WHO'S BETTER?", "Tatum or Jaylen Brown? Who's better? #nba #celtics #jaylenbrown")
# ---------------- Jan 1 ----------------
D = "2027-01-01"
goalgap(D, cfb_logo("tex"), cfb_logo("wake"), "TEXAS vs WAKE FOREST | ROSE BOWL 8 ET", "Texas or Wake Forest in the Rose Bowl? #cfb #texas #rosebowl", 0)
turf(D, "HENRY", "TAYLOR", "WHO'S THE BETTER RB?", "Henry or Jonathan Taylor? Who's the better RB? #nfl #ravens #colts", bg="field")
push(D, NB("no"), NB("atl"), "SAINTS @ FALCONS | SUN 1:00 ET", "Saints @ Falcons Sunday. Who wins? #nfl #falcons #saints", win="left", choke="right")
hot(D, "TE HOT POTATO: WHO SURVIVES?", [p(n) for n in ["BOWERS", "KELCE", "KITTLE", "MCBRIDE", "LAPORTA", "WARREN", "PITTS", "LOVELAND"]], "TE hot potato 💣 Which tight end survives? #nfl #tightend #nflfootball", "WHO'S THE BEST TE? COMMENT IT")
turf(D, "WEMBY", "CHET", "WHO'S BETTER?", "Wemby or Chet? Who's better? #nba #wembanyama #chetholmgren")
sword(D, NB("pit"), NB("ten"), "STEELERS @ TITANS | SUN 1:00 ET", "Steelers @ Titans Sunday. Who wins? #nfl #steelers #titans", win=0)
turf(D, "GOFF", "LOVE", "WHO'S THE BETTER QB?", "Goff or Love? Who's the better QB? #nfl #lions #packers", bg="field")
# ---------------- Jan 2 ----------------
D = "2027-01-02"
goalgap(D, NB("nyg"), NB("dal"), "GIANTS @ COWBOYS | SUN 1:00 ET", "Giants @ Cowboys Sunday. Who wins? #nfl #cowboys #giants", 1)
turf(D, "NABERS", "MCCONKEY", "WHO'S THE BETTER WR?", "Nabers or McConkey? Who's the better WR? #nfl #giants #chargers", bg="field")
push(D, NB("ind"), NB("cle"), "COLTS @ BROWNS | SUN 1:00 ET", "Colts @ Browns Sunday. Who wins? #nfl #browns #colts", win="right")
hot(D, "YOUNG STARS HOT POTATO", [p(n) for n in ["JEANTY", "WARD", "WARREN", "LOVELAND", "SKATTEBO", "DART", "BURDEN", "EGBUKA"]], "NFL young stars hot potato 💣 Who survives? #nfl #rookies #nflfootball", "WHO'S THE NEXT SUPERSTAR? COMMENT IT")
turf(D, "CADE", "PAOLO", "WHO'S BETTER?", "Cade or Paolo? Who's better? #nba #pistons #magic")
sword(D, NB("lar"), NB("tb"), "RAMS @ BUCCANEERS | SUN 1:00 ET", "Rams @ Bucs Sunday. Who wins? #nfl #rams #buccaneers", win=0)
turf(D, None, None, "VIKINGS @ JETS | SUN 1:00 ET", "Vikings @ Jets Sunday. Who wins? #nfl #vikings #jets", bg="field", win="left", logos=(NB("min"), NB("nyj")))
# ---------------- Jan 3 (Sun) ----------------
D = "2027-01-03"
goalgap(D, NB("buf"), NB("mia"), "BILLS @ DOLPHINS | 1:00 ET TODAY", "Bills @ Dolphins today. Who wins? #nfl #bills #dolphins", 0)
turf(D, None, None, "LIONS @ BEARS | 4:25 ET TODAY", "Lions @ Bears today. Who wins? #nfl #bears #lions", bg="field", win="right", logos=(NB("det"), NB("chi")))
push(D, NB("den"), NB("ne"), "BRONCOS @ PATRIOTS | 8:20 ET TONIGHT", "Broncos @ Patriots tonight. Who wins? #nfl #broncos #patriots", win="left")
hot(D, "AFC HOT POTATO: WHO SURVIVES?", [NB(t) for t in ["buf", "den", "jax", "kc", "cin", "pit", "hou", "lac"]], "AFC hot potato 💣 Which team survives? #nfl #afc #nflplayoffs", "WHO WINS THE AFC? COMMENT IT")
turf(D, "LAMAR", "BURROW", "WHO'S THE BETTER QB?", "Lamar or Burrow? Who's the better QB? #nfl #ravens #bengals", bg="field")
sword(D, NB("hou"), NB("gb"), "TEXANS @ PACKERS | MON 8:15 ET", "Texans @ Packers Monday night. Who wins? #nfl #packers #texans", win=1)
turf(D, "JOKIC", "WEMBY", "WHO'S BETTER?", "Jokic or Wemby? Who's better? #nba #jokic #wembanyama")
# ---------------- Jan 4 to Jan 11: debates, royales, hot potato (no lines out yet) ----------------
def day(D, a1, a2, sw, pu, hp, t5, six, t7):
    turf(D, a1[0], a1[1], "WHO'S BETTER?", a1[2])
    sword(D, p(sw[0]), p(sw[1]), sw[3], sw[2])
    push(D, p(pu[0]), p(pu[1]), pu[3], pu[2])
    hot(D, hp[0], hp[1], hp[2], hp[3], bg=hp[4])
    turf(D, t5[0], t5[1], t5[3], t5[2], bg="field")
    six()
    turf(D, t7[0], t7[1], "WHO'S BETTER?", t7[2], bg=t7[3] if len(t7) > 3 else "court") if t7[0] in P else turf(D, None, None, "WHO'S BETTER?", t7[2], bg="field", logos=t7[4])
def so(f, n): return pl("so:" + f, n)
NBAE = ["bos", "nyk", "cle", "phi", "mil", "orl", "det", "mia"]; NBAW = ["okc", "den", "lal", "hou", "min", "gsw", "sas", "phx"]
D = "2027-01-04"
day(D, ("LUKA", "SHAI", "Luka or Shai? Who's better? #nba #luka #shai"), None, ("HURTS", "DANIELS", "Hurts or Daniels? Who's the better QB? #nfl #eagles #commanders", "WHO'S THE BETTER QB?"),
    ("CMC", "WALKER", "CMC or Kenneth Walker? Who's the better RB? #nfl #49ers #chiefs", "WHO'S THE BETTER RB?"),
    ("NBA GUARDS HOT POTATO", [p(n) for n in ["CURRY", "BRUNSON", "SHAI", "ANT", "MAXEY", "MITCHELL", "BOOKER", "JA"]], "NBA guards hot potato 💣 Who survives? #nba #stephcurry #shai", "WHO'S THE BEST GUARD? COMMENT IT", "court"),
    ("KITTLE", "LAPORTA", "Kittle or LaPorta? Who's the better TE? #nfl #49ers #lions", "WHO'S THE BETTER TE?"),
    lambda: exitr(D, "NBA EAST: ONLY ONE SURVIVES", [nba_logo(t) for t in NBAE], "NBA East royale. Who survives? #nba #knicks #celtics", "WHO WINS THE EAST? COMMENT IT", rnd(8), bg="court"),
    ("HAALAND", "MBAPPE", "Haaland or Mbappe? Who's better? #soccer #haaland #mbappe", "field", (so("mci_erling-haaland", "HAALAND"), so("rma_kylian-mbappe", "MBAPPE"))))
# fix the Luka pick (Carter: Luka wins his matchups)
c = json.load(open(out[-7][3])); c["winner"] = "left"; json.dump(c, open(out[-7][3], "w"), indent=1); out[-7] = out[-7][:5] + ("LUKA",)
D = "2027-01-05"
day(D, ("GIANNIS", "KD", "Giannis or KD? Who's better? #nba #giannis #kevindurant"), None, ("LONDON", "EGBUKA", "Drake London or Egbuka? Who's the better WR? #nfl #falcons #buccaneers", "WHO'S THE BETTER WR?"),
    ("SKATTEBO", "BUCKY", "Skattebo or Bucky Irving? Who's the better RB? #nfl #giants #buccaneers", "WHO'S THE BETTER RB?"),
    ("RB HOT POTATO: WHO SURVIVES?", [p(n) for n in ["BIJAN", "GIBBS", "HENRY", "TAYLOR", "COOK", "JEANTY", "CMC", "WALKER"]], "RB hot potato 💣 Which running back survives? #nfl #rb #fantasyfootball", "WHO'S THE BEST RB? COMMENT IT", "field"),
    ("MCBRIDE", "WARREN", "McBride or Tyler Warren? Who's the better TE? #nfl #cardinals #colts", "WHO'S THE BETTER TE?"),
    lambda: turf4(D, "NFC WEST: WHO WINS?", [NB(t) for t in ["sea", "lar", "sf", "ari"]], "NFC West 4-way. Who wins? #nfl #seahawks #49ers", "WHO WINS THE NFC WEST? COMMENT IT", rnd(3)),
    ("KAWHI", "BOOKER", "Kawhi or Booker? Who's better? #nba #kawhi #devinbooker"))
D = "2027-01-06"
day(D, ("EMBIID", "KAT", "Embiid or KAT? Who's better? #nba #embiid #knicks"), None, ("MAHOMES", "BURROW", "Mahomes or Burrow? Who's the better QB? #nfl #chiefs #bengals", "WHO'S THE BETTER QB?"),
    ("PICKENS", "HIGGINS", "Pickens or Tee Higgins? Who's the better WR? #nfl #cowboys #bengals", "WHO'S THE BETTER WR?"),
    ("NBA FORWARDS HOT POTATO", [p(n) for n in ["GIANNIS", "TATUM", "KD", "LEBRON", "JAYLEN BROWN", "SIAKAM", "PAOLO", "FRANZ"]], "NBA forwards hot potato 💣 Who survives? #nba #lebron #giannis", "WHO'S THE BEST FORWARD? COMMENT IT", "court"),
    ("PITTS", "KINCAID", "Pitts or Kincaid? Who's the better TE? #nfl #falcons #bills", "WHO'S THE BETTER TE?"),
    lambda: exitr(D, "NBA WEST: ONLY ONE SURVIVES", [nba_logo(t) for t in NBAW], "NBA West royale. Who survives? #nba #thunder #lakers", "WHO WINS THE WEST? COMMENT IT", rnd(8), bg="court"),
    ("YAMAL", "DEMBELE", "Yamal or Dembele? Who's better? #soccer #yamal #dembele", "field", (so("bar_lamine-yamal", "YAMAL"), so("psg_ousmane-dembele", "DEMBELE"))))
D = "2027-01-07"
day(D, ("ANT", "MITCHELL", "Ant or Donovan Mitchell? Who's better? #nba #anthonyedwards #cavs"), None, ("ODUNZE", "GOLDEN", "Odunze or Matthew Golden? Who's the better WR? #nfl #bears #packers", "WHO'S THE BETTER WR?"),
    ("LAWRENCE", "NIX", "Lawrence or Nix? Who's the better QB? #nfl #jaguars #broncos", "WHO'S THE BETTER QB?"),
    ("QB HOT POTATO: WHO SURVIVES?", [p(n) for n in ["ALLEN", "MAHOMES", "LAMAR", "BURROW", "HERBERT", "STROUD", "HURTS", "GOFF"]], "QB hot potato 💣 Which quarterback survives? #nfl #qb #nflfootball", "WHO'S THE BEST QB? COMMENT IT", "field"),
    ("LOVELAND", "HOCKENSON", "Loveland or Hockenson? Who's the better TE? #nfl #bears #vikings", "WHO'S THE BETTER TE?"),
    lambda: turf4(D, "AFC EAST: WHO WINS?", [NB(t) for t in ["buf", "mia", "ne", "nyj"]], "AFC East 4-way. Who wins? #nfl #bills #patriots", "WHO WINS THE AFC EAST? COMMENT IT", rnd(4)),
    ("CADE", "FLAGG", "Cade or Cooper Flagg? Who's better? #nba #pistons #cooperflagg"))
D = "2027-01-08"
day(D, ("MAXEY", "JA", "Maxey or Ja? Who's better? #nba #maxey #jamorant"), None, ("BIJAN", "CMC", "Bijan or CMC? Who's the better RB? #nfl #falcons #49ers", "WHO'S THE BETTER RB?"),
    ("GODWIN", "KUPP", "Godwin or Kupp? Who's the better WR? #nfl #buccaneers #seahawks", "WHO'S THE BETTER WR?"),
    ("SOCCER STARS HOT POTATO", [so(f, n) for f, n in [("intermiami_lionel-messi", "MESSI"), ("alnassr_cristiano-ronaldo", "RONALDO"), ("mci_erling-haaland", "HAALAND"), ("rma_kylian-mbappe", "MBAPPE"), ("bar_lamine-yamal", "YAMAL"), ("rma_vinicius-jr", "VINI JR"), ("rma_jude-bellingham", "BELLINGHAM"), ("psg_ousmane-dembele", "DEMBELE")]], "Soccer stars hot potato 💣 Who survives? #soccer #messi #ronaldo", "WHO'S THE BEST IN THE WORLD? COMMENT IT", "field"),
    ("ALLEN", "LAMAR", "Allen or Lamar? Who's the better QB? #nfl #bills #ravens", "WHO'S THE BETTER QB?"),
    lambda: exitr(D, "WHICH WR SURVIVES?", [p(n) for n in ["CHASE", "JEFFERSON", "LAMB", "JSN", "NABERS", "AMON-RA", "LONDON", "PICKENS"]], "Which WR survives? #nfl #wr #fantasyfootball", "WHO'S THE BEST WR? COMMENT IT", rnd(8)),
    ("SENGUN", "ZION", "Sengun or Zion? Who's better? #nba #sengun #zion"))
D = "2027-01-09"
day(D, ("SHAI", "WEMBY", "Shai or Wemby? Who's better? #nba #shai #wembanyama"), None, ("HERBERT", "MAHOMES", "Herbert or Mahomes? Who's the better QB? #nfl #chargers #chiefs", "WHO'S THE BETTER QB?"),
    ("JEANTY", "GIBBS", "Jeanty or Gibbs? Who's the better RB? #nfl #raiders #lions", "WHO'S THE BETTER RB?"),
    ("NFC HOT POTATO: WHO SURVIVES?", [NB(t) for t in ["sea", "lar", "sf", "det", "chi", "gb", "phi", "tb"]], "NFC hot potato 💣 Which team survives? #nfl #nfc #nflplayoffs", "WHO WINS THE NFC? COMMENT IT", "field"),
    ("CHASE", "NABERS", "Chase or Nabers? Who's the better WR? #nfl #bengals #giants", "WHO'S THE BETTER WR?"),
    lambda: turf4(D, "AFC NORTH: WHO WINS?", [NB(t) for t in ["bal", "cin", "cle", "pit"]], "AFC North 4-way. Who wins? #nfl #ravens #steelers", "WHO WINS THE AFC NORTH? COMMENT IT", rnd(4)),
    ("BELLINGHAM", "RICE", "Bellingham or Declan Rice? Who's better? #soccer #bellingham #declanrice", "field", (so("rma_jude-bellingham", "BELLINGHAM"), so("ars_declan-rice", "RICE"))))
D = "2027-01-10"
day(D, ("JOKIC", "EMBIID", "Jokic or Embiid? Who's better? #nba #jokic #embiid"), None, ("STROUD", "WARD", "Stroud or Cam Ward? Who's the better QB? #nfl #texans #titans", "WHO'S THE BETTER QB?"),
    ("HENRY", "BIJAN", "Henry or Bijan? Who's the better RB? #nfl #ravens #falcons", "WHO'S THE BETTER RB?"),
    ("NBA BIGS HOT POTATO 2", [p(n) for n in ["JOKIC", "WEMBY", "EMBIID", "KAT", "BAM", "SENGUN", "EDEY", "CHET"]], "NBA bigs hot potato 💣 Who survives? #nba #jokic #wemby", "WHO'S THE BEST BIG MAN? COMMENT IT", "court"),
    ("LAMB", "JSN", "Lamb or JSN? Who's the better WR? #nfl #cowboys #seahawks", "WHO'S THE BETTER WR?"),
    lambda: exitr(D, "WHICH TE SURVIVES?", [p(n) for n in ["BOWERS", "KELCE", "KITTLE", "MCBRIDE", "LAPORTA", "WARREN", "PITTS", "LOVELAND"]], "Which TE survives? #nfl #tightend #fantasyfootball", "WHO'S THE BEST TE? COMMENT IT", rnd(8)),
    ("EDEY", "CLINGAN", "Edey or Clingan? Who's better? #nba #zachedey #clingan"))
D = "2027-01-11"
day(D, ("TATUM", "GIANNIS", "Tatum or Giannis? Who's better? #nba #tatum #giannis"), None, ("PURDY", "STAFFORD", "Purdy or Stafford? Who's the better QB? #nfl #49ers #rams", "WHO'S THE BETTER QB?"),
    ("TAYLOR", "WALKER", "Jonathan Taylor or Kenneth Walker? Who's the better RB? #nfl #colts #chiefs", "WHO'S THE BETTER RB?"),
    ("WR HOT POTATO 2", [p(n) for n in ["CHASE", "JEFFERSON", "LAMB", "JSN", "NABERS", "AMON-RA", "PICKENS", "ODUNZE"]], "WR hot potato 💣 Which receiver survives? #nfl #wr #nflfootball", "WHO'S THE BEST WR? COMMENT IT", "field"),
    ("KELCE", "KITTLE", "Kelce or Kittle? Who's the better TE? #nfl #chiefs #49ers", "WHO'S THE BETTER TE?"),
    lambda: exitr(D, "WHICH RB SURVIVES?", [p(n) for n in ["BIJAN", "GIBBS", "HENRY", "TAYLOR", "COOK", "JEANTY", "CMC", "SKATTEBO"]], "Which RB survives? #nfl #rb #fantasyfootball", "WHO'S THE BEST RB? COMMENT IT", rnd(8)),
    ("VINI JR", "OLISE", "Vini Jr or Olise? Who's better? #soccer #vinijr #olise", "field", (so("rma_vinicius-jr", "VINI JR"), so("bay_michael-olise", "OLISE"))))
json.dump([dict(day=o[0], slot=o[1], kind=o[2], cfg=o[3], caption=o[4], winner=o[5]) for o in out], open("configs/trip/sbb_plan.json", "w"), indent=1)
print(len(out), "configs")
