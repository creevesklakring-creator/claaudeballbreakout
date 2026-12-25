"""Builds every Physics Pop Clash config for Carter's trip (Dec 29, 2026 to Jan 11, 2027), 7 a day.
Run from the repo root: python3 ppc/configs/trip/make_ppc.py -> ppc/configs/trip/cfg/<date>_s<N>_<name>.json + ppc/configs/trip/ppc_plan.json
Every day: 3+ logo/flag videos (slots 1, 3, 5), one country video with Israel (Israel wins about 2 of 3), one Netanyahu video (slot 6),
a rotating "new format" slot 4 (king of the circle / ring break / hot potato: no time to build 14 brand-new formats before the trip; told Carter).
Never: gods, idols, mythology, religion, word balls, swords or royales on real people, anything sexual."""
import json, os, copy, random
os.makedirs("ppc/configs/trip/cfg", exist_ok=True)
SLOTS = ["10:30", "12:30", "3:00", "5:00", "7:00", "9:00", "11:00"]
C = "ppc/configs/"
T = {k: json.load(open(C + f)) for k, f in dict(pop_turf="d1225_1_shopping_turf4.json", turf="d1225_2_speed_kai.json", exit_royale="d1225_3_countries_exit.json",
     sword="d1225_4_maul_dooku.json", king="d1225_5_soccer_king.json", royale="d1225_6_sneaker_royale.json", paint_war="d1225_7_netanyahu_mrbeast.json",
     push="d1225_9_badbunny_kendrick.json", hot="d1223_5_pixar_hotpotato.json", ring_break="d1224_5_spongebob_ringbreak.json").items()}
SONGS = ["sfx_wood", "sfx_tap", "sfx_chime", "sfx_pop", "sfx_kalimba", "sfx_drop"]
CMD = dict(pop_turf="python3 newpage/ppc.py pop_turf", turf="python3 newpage/ppc.py turf", exit_royale="python3 newpage/ppc.py exit_royale", sword="python3 newpage/ppc.py sword",
           king="python3 newpage/king_circle.py", royale="python3 newpage/ppc.py royale", paint_war="python3 newpage/ppc.py paint_war", push="python3 newpage/ppc.py push",
           hot="python3 newpage/hot_potato.py", ring_break="python3 newpage/ppc.py ring_break")
R = random.Random(1229)
def br(b, n, col): return dict(kind="brand", brand=b, name=n, color=col, win_text=f"{n} WINS!")
POP = "library/pop/"; PEO = "library/people/"
REAL = {"netanyahu", "steiney", "ishowspeed", "kai-cenat", "mrbeast", "drake", "kendrick-lamar", "lionel-messi", "cristiano-ronaldo", "erling-haaland", "kylian-mbappe", "lamine-yamal",
        "vinicius-jr", "jude-bellingham", "ousmane-dembele", "michael-olise", "declan-rice", "kevin-de-bruyne", "tom-holland", "andrew-garfield", "tobey-maguire", "chris-evans", "robert-downey-jr",
        "gordon-ramsay", "badbunny", "matt-lafleur"}
def fc(f, n, col):
    path = (PEO if f in ("chris-evans", "robert-downey-jr", "doctor-doom", "gordon-ramsay", "badbunny") else POP) + f + ".png"
    d = dict(kind="face", img=path, name=n, color=col, win_text=f"{n} WINS!")
    if f in REAL: d["real"] = True
    return d
def lg(f, n, col): return dict(kind="logo", img=POP + f + ".png", name=n, color=col, win_text=f"{n} WINS!")
def fl(code, n, col): return dict(kind="flag", code=code, name=n, color=col, win_text=f"{n} WINS!")
NET = fc("netanyahu", "NETANYAHU", "#2F6FD6")
out = []
def add(day, fmt, name, cfg, caption, winner, tags=()):
    k = len([o for o in out if o["day"] == day]); fn = f"ppc/configs/trip/cfg/{day}_s{k+1}_{name}.json"
    cfg["seed"] = 70000 + 100 * len(out); cfg.setdefault("bg", "plain")
    if "song" in cfg or fmt in ("turf", "pop_turf", "push"): cfg["song"] = SONGS[len(out) % 6]
    json.dump(cfg, open(fn, "w"), indent=1)
    out.append(dict(day=day, slot=SLOTS[k], kind=fmt, cmd=CMD[fmt], cfg=fn, caption=caption, winner=winner, file=f"ppc/queue/trip/{day}_s{k+1}_{name}.mp4", tags=list(tags)))
def one(day, fmt, a, b, title, caption, tags=(), win=None):
    c = copy.deepcopy(T[fmt]); c["title"] = title; c["end_line"] = f"{a['name']} OR {b['name']}? COMMENT IT"
    if fmt in ("turf", "push"): c.update(left=a, right=b, winner="any"); w = "fair run"
    elif fmt in ("paint_war", "ring_break"):
        side = win or R.choice(["left", "right"]); c.update(left=a, right=b, winner=side); w = (a if side == "left" else b)["name"] + " (random pick)"
        if fmt == "paint_war": c["tries"] = 400
    elif fmt == "sword": c.update(players=[a, b]); w = "fair run"
    if fmt == "ring_break": c["title"] = title.replace("WHO WINS?", "WHO BREAKS OUT?")
    add(day, fmt, f"{a['name']}_{b['name']}".lower().replace(" ", "-").replace("'", "").replace(".", ""), c, caption, w, tags)
def grp(day, fmt, title, items, caption, end, tags=(), win_idx=None, name=None):
    c = copy.deepcopy(T[fmt]); c["title"] = title; c["end_line"] = end; it = [dict(i) for i in items]
    for i in it: i.pop("winner", None)
    w = "fair run"
    if fmt in ("exit_royale",) or win_idx is not None:
        wi = win_idx if win_idx is not None else R.randrange(len(it)); it[wi]["winner"] = True; w = it[wi]["name"] + (" (set)" if win_idx is not None else " (random pick)")
    if fmt in ("pop_turf", "exit_royale"): c["teams"] = it
    else: c["players"] = it
    if fmt == "royale":
        c["rules"] = f"SAME HP FOR ALL {len(it)}  |  SWORD HIT = -5  |  LAST ONE STANDING WINS"
        for i in it: i.update(hp=100)
    add(day, fmt, name or title.split(":")[0].lower().replace(" ", "-").replace("?", "").replace("'", "")[:22], c, caption, w, tags)
# ---- building blocks ----
COUNTRY = [  # (title, flags, format)
    ("WHICH COUNTRY SURVIVES?", ["il", "us", "br", "fr", "de", "jp", "mx", "ca"], "exit_royale"),
    ("FLAG ROYALE: WHO SURVIVES?", ["il", "gb", "it", "es", "ar", "kr"], "royale"),
    ("WHICH COUNTRY WINS?", ["il", "us", "gb", "fr"], "pop_turf"),
    ("KING OF THE CIRCLE: COUNTRIES", ["il", "br", "jp", "au", "ca", "de"], "king"),
]
FLAGN = dict(il=("ISRAEL", "#2F6FD6"), us=("USA", "#C8102E"), br=("BRAZIL", "#2FA84F"), fr=("FRANCE", "#1E3FAF"), de=("GERMANY", "#FFCE00"), jp=("JAPAN", "#FFFFFF"), mx=("MEXICO", "#006847"),
             ca=("CANADA", "#E8112D"), gb=("UK", "#012169"), it=("ITALY", "#008C45"), es=("SPAIN", "#AA151B"), ar=("ARGENTINA", "#75AADB"), kr=("SOUTH KOREA", "#FFFFFF"), au=("AUSTRALIA", "#00843D"),
             nl=("NETHERLANDS", "#FF6F00"), pt=("PORTUGAL", "#006600"), ie=("IRELAND", "#169B62"), se=("SWEDEN", "#FECC00"), ch=("SWITZERLAND", "#D52B1E"), gr=("GREECE", "#0D5EAF"),
             ng=("NIGERIA", "#008751"), za=("SOUTH AFRICA", "#007749"), in_=("INDIA", "#FF9933"), no=("NORWAY", "#BA0C2F"))
def flags(codes): return [fl("in" if c == "in_" else c, *FLAGN[c]) for c in codes]
# 14 country videos: Israel required in 9 (about 2 of 3), fair/random in 5
CSETS = [["il", "us", "br", "fr", "de", "jp", "mx", "ca"], ["il", "gb", "it", "es", "ar", "kr"], ["il", "us", "gb", "fr"], ["il", "br", "jp", "au", "ca", "de"],
         ["il", "nl", "pt", "ie", "se", "ch", "gr", "no"], ["il", "mx", "ar", "br"], ["il", "in_", "kr", "jp", "au", "ng"], ["il", "us", "ca", "mx", "br", "ar", "gb", "fr"],
         ["il", "de", "it", "es"], ["il", "za", "ng", "gr", "pt", "nl"], ["il", "us", "jp", "kr", "au", "in_", "ca", "gb"], ["il", "fr", "it", "ch"], ["il", "se", "no", "ie", "nl", "de"], ["il", "us", "br", "ar", "fr", "gb", "es", "pt"]]
CFMT = ["exit_royale", "royale", "pop_turf", "king", "exit_royale", "pop_turf", "royale", "exit_royale", "pop_turf", "king", "exit_royale", "pop_turf", "royale", "exit_royale"]
ISRAEL_WINS = [True, True, False, True, True, False, True, True, True, False, True, False, True, False]   # 9 of 14
CTITLE = dict(exit_royale="WHICH COUNTRY SURVIVES?", royale="FLAG ROYALE: WHO SURVIVES?", pop_turf="WHICH COUNTRY WINS?", king="KING OF THE CIRCLE: COUNTRIES")
BR1 = [  # brand 1v1 (slot 1)
    (br("McDonald's", "MCDONALD'S", "#FFC72C"), br("Burger King", "BURGER KING", "#D62300"), "McDonald's or Burger King? #whowins #mcdonalds #burgerking", "turf"),
    (br("Nike", "NIKE", "#FF6F00"), br("Adidas", "ADIDAS", "#1E88E5"), "Nike or Adidas? #whowins #nike #adidas", "paint_war"),
    (br("Ferrari", "FERRARI", "#DC0000"), br("Lamborghini", "LAMBORGHINI", "#DDB321"), "Ferrari or Lamborghini? #whowins #ferrari #lamborghini", "turf"),
    (br("Netflix", "NETFLIX", "#E50914"), br("YouTube", "YOUTUBE", "#FFFFFF"), "Netflix or YouTube? #whowins #netflix #youtube", "ring_break"),
    (br("TikTok", "TIKTOK", "#25F4EE"), br("Instagram", "INSTAGRAM", "#E1306C"), "TikTok or Instagram? #whowins #tiktok #instagram", "turf"),
    (br("Spotify", "SPOTIFY", "#1DB954"), br("Apple Music", "APPLE MUSIC", "#FA243C"), "Spotify or Apple Music? #whowins #spotify #applemusic", "paint_war"),
    (br("Nvidia", "NVIDIA", "#76B900"), br("AMD", "AMD", "#ED1C24"), "Nvidia or AMD? #whowins #nvidia #amd", "turf"),
    (br("Uber", "UBER", "#FFFFFF"), br("Lyft", "LYFT", "#FF00BF"), "Uber or Lyft? #whowins #uber #lyft", "ring_break"),
    (br("Roblox", "ROBLOX", "#E2231A"), br("Fortnite", "FORTNITE", "#9D4DBB"), "Roblox or Fortnite? #whowins #roblox #fortnite", "turf"),
    (br("Visa", "VISA", "#1A1F71"), br("Mastercard", "MASTERCARD", "#FF5F00"), "Visa or Mastercard? #whowins #visa #mastercard", "paint_war"),
    (lg("marvel", "MARVEL", "#EC1D24"), lg("dc", "DC", "#0476F2"), "Marvel or DC? #whowins #marvel #dc", "turf"),
    (br("Toyota", "TOYOTA", "#EB0A1E"), br("Honda", "HONDA", "#1565C0"), "Toyota or Honda? #whowins #toyota #honda", "ring_break"),
    (br("Venmo", "VENMO", "#008CFF"), br("Cash App", "CASH APP", "#00D632"), "Venmo or Cash App? #whowins #venmo #cashapp", "turf"),
    (lg("real-madrid", "REAL MADRID", "#FEBE10"), lg("barcelona", "BARCELONA", "#A50044"), "Real Madrid or Barcelona? #whowins #realmadrid #barcelona", "paint_war"),
]
CH1 = [  # characters / people 1v1 (slot 2)
    (fc("darth-vader", "DARTH VADER", "#E53935"), fc("palpatine", "PALPATINE", "#7E57C2"), "Vader or Palpatine? #whowins #starwars #darthvader", "sword"),
    (fc("dwight", "DWIGHT", "#FFB300"), fc("michael", "MICHAEL", "#1E88E5"), "Dwight or Michael? #whowins #theoffice #dwightschrute", "turf"),
    (fc("spongebob", "SPONGEBOB", "#1E88E5"), fc("plankton", "PLANKTON", "#43A047"), "SpongeBob or Plankton? #whowins #spongebob #plankton", "push"),
    (fc("tobey-maguire", "TOBEY", "#E53935"), fc("andrew-garfield", "ANDREW", "#1E88E5"), "Tobey or Andrew? Best Spider-Man? #whowins #spiderman #tobeymaguire", "turf"),
    (fc("mike-wazowski", "MIKE", "#29B6F6"), fc("remy", "REMY", "#FF7043"), "Mike Wazowski or Remy? #whowins #pixar #monstersinc", "push"),
    (fc("general-grievous", "GRIEVOUS", "#FFC107"), fc("darth-maul", "DARTH MAUL", "#E53935"), "Grievous or Darth Maul? #whowins #starwars #darthmaul", "sword"),
    (fc("luna", "LUNA", "#7E57C2"), fc("ginny", "GINNY", "#E53935"), "Luna or Ginny? #whowins #harrypotter #lunalovegood", "turf"),
    (fc("erling-haaland", "HAALAND", "#6CABDD"), fc("kylian-mbappe", "MBAPPE", "#FEBE10"), "Haaland or Mbappe? #whowins #haaland #mbappe", "push"),
    (fc("patrick", "PATRICK", "#7CB342"), fc("mr-krabs", "MR. KRABS", "#1E88E5"), "Patrick or Mr. Krabs? #whowins #spongebob #patrick", "turf"),
    (fc("fruit-apple", "APPLE", "#43A047"), fc("fruit-banana", "BANANA", "#7E57C2"), "Apple or Banana? The fruit war 🍎🍌 #whowins #fruit #aifruit", "sword"),
    (fc("jim", "JIM", "#43A047"), fc("kevin", "KEVIN", "#FF7043"), "Jim or Kevin? #whowins #theoffice #kevinmalone", "push"),
    (fc("lionel-messi", "MESSI", "#75AADB"), fc("lamine-yamal", "YAMAL", "#A50044"), "Messi or Yamal? #whowins #messi #lamineyamal", "turf"),
    (fc("harry", "HARRY", "#E53935"), fc("neville", "NEVILLE", "#FFB300"), "Harry or Neville? #whowins #harrypotter #neville", "push"),
    (fc("buzz-lightyear", "BUZZ", "#9B5CFF"), fc("nemo", "NEMO", "#29B6F6"), "Buzz or Nemo? #whowins #pixar #toystory", "sword"),
]
EXP = [  # slot 4, the rotating "new format" slot
    ("king", "KING OF THE CIRCLE: OFFICE", [fc(f, n, c) for f, n, c in [("michael", "MICHAEL", "#1E88E5"), ("dwight", "DWIGHT", "#FFB300"), ("jim", "JIM", "#43A047"), ("pam", "PAM", "#EC407A"), ("kevin", "KEVIN", "#FF7043")]], "King of the Circle: The Office 👑 #whowins #theoffice #dwight", "WHO'S THE REAL BOSS? COMMENT IT"),
    ("hot", "SPIDER-MAN HOT POTATO", [fc(f, n, c) for f, n, c in [("tobey-maguire", "TOBEY", "#E53935"), ("andrew-garfield", "ANDREW", "#1E88E5"), ("tom-holland", "TOM HOLLAND", "#FFB300")]] , "Spider-Man hot potato 💣 Which one survives? #whowins #spiderman #tomholland", "WHO'S THE BEST SPIDER-MAN? COMMENT IT"),
    ("king", "KING OF THE CIRCLE: HOGWARTS", [fc(f, n, c) for f, n, c in [("harry", "HARRY", "#E53935"), ("hermione", "HERMIONE", "#EC407A"), ("ron", "RON", "#FF7043"), ("neville", "NEVILLE", "#FFB300"), ("luna", "LUNA", "#7E57C2"), ("ginny", "GINNY", "#43A047")]], "King of the Circle: Hogwarts 👑 #whowins #harrypotter #hogwarts", "WHO RULES HOGWARTS? COMMENT IT"),
    ("hot", "FRUIT HOT POTATO", [fc("fruit-" + f, f.upper(), c) for f, c in [("apple", "#43A047"), ("banana", "#7E57C2"), ("strawberry", "#29B6F6"), ("orange", "#1E88E5"), ("grape", "#FFB300"), ("watermelon", "#EC407A"), ("pineapple", "#E53935"), ("cherry", "#43A047")]], "Fruit hot potato 💣🍎 Which fruit survives? #whowins #fruit #aifruit", "WHAT'S THE BEST FRUIT? COMMENT IT"),
    ("king", "KING OF THE CIRCLE: STAR WARS", [fc(f, n, c) for f, n, c in [("darth-vader", "VADER", "#E53935"), ("palpatine", "PALPATINE", "#7E57C2"), ("darth-maul", "MAUL", "#FFC107"), ("count-dooku", "DOOKU", "#29B6F6"), ("general-grievous", "GRIEVOUS", "#43A047")]], "King of the Circle: Star Wars villains 👑 #whowins #starwars #darthvader", "WHO'S THE BEST VILLAIN? COMMENT IT"),
    ("hot", "STREAMER HOT POTATO", [fc(f, n, c) for f, n, c in [("mrbeast", "MRBEAST", "#29B6F6"), ("ishowspeed", "SPEED", "#E53935"), ("kai-cenat", "KAI CENAT", "#7E57C2")]], "Streamer hot potato 💣 Who survives? #whowins #mrbeast #ishowspeed", "WHO'S THE BEST STREAMER? COMMENT IT"),
    ("king", "KING OF THE CIRCLE: BIKINI BOTTOM", [fc(f, n, c) for f, n, c in [("spongebob", "SPONGEBOB", "#1E88E5"), ("patrick", "PATRICK", "#7CB342"), ("sandy", "SANDY", "#EC407A"), ("mr-krabs", "MR. KRABS", "#1E88E5"), ("plankton", "PLANKTON", "#FFB300")]], "King of the Circle: Bikini Bottom 👑 #whowins #spongebob #patrick", "WHO RULES BIKINI BOTTOM? COMMENT IT"),
    ("hot", "PIXAR HOT POTATO 2", [fc(f, n, c) for f, n, c in [("woody", "WOODY", "#E8B923"), ("buzz-lightyear", "BUZZ", "#9B5CFF"), ("mike-wazowski", "MIKE", "#29B6F6"), ("remy", "REMY", "#FF7043"), ("nemo", "NEMO", "#1E88E5")]], "Pixar hot potato 💣 Who survives? #whowins #pixar #toystory", "WHO'S THE BEST PIXAR CHARACTER? COMMENT IT"),
    ("king", "KING OF THE CIRCLE: SOCCER 2", [fc(f, n, c) for f, n, c in [("lionel-messi", "MESSI", "#75AADB"), ("cristiano-ronaldo", "RONALDO", "#E8112D"), ("lamine-yamal", "YAMAL", "#A50044"), ("ousmane-dembele", "DEMBELE", "#004170"), ("jude-bellingham", "BELLINGHAM", "#FFFFFF"), ("michael-olise", "OLISE", "#DC052D")]], "King of the Circle: soccer 👑 Who's the king? #whowins #soccer #messi", "WHO'S THE KING OF SOCCER? COMMENT IT"),
    ("hot", "RAPPER HOT POTATO", [fc(f, n, c) for f, n, c in [("drake", "DRAKE", "#FFB300"), ("kendrick-lamar", "KENDRICK", "#E53935"), ("badbunny", "BAD BUNNY", "#EC407A")]], "Rapper hot potato 💣 Who survives? #whowins #drake #kendricklamar", "WHO'S THE BEST? COMMENT IT"),
    ("king", "KING OF THE CIRCLE: FRUIT", [fc("fruit-" + f, f.upper(), c) for f, c in [("apple", "#43A047"), ("banana", "#7E57C2"), ("strawberry", "#29B6F6"), ("watermelon", "#EC407A"), ("pineapple", "#E53935"), ("grape", "#FFB300")]], "King of the Circle: fruit edition 👑🍉 #whowins #fruit #aifruit", "WHAT'S THE BEST FRUIT? COMMENT IT"),
    ("hot", "HOGWARTS HOT POTATO", [fc(f, n, c) for f, n, c in [("harry", "HARRY", "#E53935"), ("hermione", "HERMIONE", "#EC407A"), ("ron", "RON", "#FF7043"), ("neville", "NEVILLE", "#FFB300"), ("luna", "LUNA", "#7E57C2"), ("ginny", "GINNY", "#43A047")]], "Hogwarts hot potato 💣 Who survives? #whowins #harrypotter #hogwarts", "WHO'S THE BEST AT HOGWARTS? COMMENT IT"),
    ("king", "KING OF THE CIRCLE: PIXAR", [fc(f, n, c) for f, n, c in [("woody", "WOODY", "#E8B923"), ("buzz-lightyear", "BUZZ", "#9B5CFF"), ("mike-wazowski", "MIKE", "#29B6F6"), ("remy", "REMY", "#FF7043"), ("nemo", "NEMO", "#1E88E5")]], "King of the Circle: Pixar 👑 #whowins #pixar #toystory", "WHO'S THE BEST PIXAR CHARACTER? COMMENT IT"),
    ("hot", "OFFICE HOT POTATO", [fc(f, n, c) for f, n, c in [("michael", "MICHAEL", "#1E88E5"), ("dwight", "DWIGHT", "#FFB300"), ("jim", "JIM", "#43A047"), ("pam", "PAM", "#EC407A"), ("kevin", "KEVIN", "#FF7043")]], "Office hot potato 💣 Who survives? #whowins #theoffice #michaelscott", "WHO'S THE BEST CHARACTER? COMMENT IT"),
]
BRG = [  # brand groups (slot 5)
    ("royale", "SOCIAL APP ROYALE: WHO SURVIVES?", [br("TikTok", "TIKTOK", "#25F4EE"), br("Instagram", "INSTAGRAM", "#E1306C"), br("Snapchat", "SNAPCHAT", "#FFFC00"), br("YouTube", "YOUTUBE", "#FF0000"), br("X", "X", "#9E9E9E"), br("Discord", "DISCORD", "#5865F2")], "Social app royale 📱 Which app survives? #whowins #tiktok #instagram", "WHAT APP DO YOU USE MOST? COMMENT IT"),
    ("exit_royale", "WHICH CAR BRAND SURVIVES?", [br("Tesla", "TESLA", "#E82127"), br("BMW", "BMW", "#1C69D4"), br("Ferrari", "FERRARI", "#FFEB3B"), br("Porsche", "PORSCHE", "#B12B28"), br("Toyota", "TOYOTA", "#EB0A1E"), br("Ford", "FORD", "#1E88E5"), br("Audi", "AUDI", "#BDBDBD"), br("Lamborghini", "LAMBORGHINI", "#DDB321")], "Which car brand survives? 🚗 #whowins #cars #tesla", "WHAT'S YOUR DREAM CAR? COMMENT IT"),
    ("pop_turf", "WHICH STREAMING APP WINS?", [br("Netflix", "NETFLIX", "#E50914"), br("YouTube", "YOUTUBE", "#FFFFFF"), br("HBO Max", "HBO MAX", "#7E57C2"), br("Apple TV", "APPLE TV", "#9E9E9E")], "Which streaming app wins? 📺 #whowins #netflix #hbomax", "WHAT DO YOU WATCH MOST? COMMENT IT"),
    ("royale", "GAMING ROYALE: WHO SURVIVES?", [br("PlayStation", "PLAYSTATION", "#0070D1"), br("Xbox", "XBOX", "#107C10"), br("Steam", "STEAM", "#66C0F4"), br("Epic Games", "EPIC GAMES", "#BDBDBD"), br("Roblox", "ROBLOX", "#E2231A"), br("Minecraft", "MINECRAFT", "#62B47A")], "Gaming royale 🎮 Who survives? #whowins #gaming #playstation", "WHAT DO YOU PLAY ON? COMMENT IT"),
    ("exit_royale", "WHICH LEAGUE SURVIVES?", [br("NBA", "NBA", "#1D428A"), br("MLB", "MLB", "#E53935"), br("NHL", "NHL", "#BDBDBD"), br("UFC", "UFC", "#D20A0A"), br("Premier League", "PREMIER LEAGUE", "#7E57C2"), br("WWE", "WWE", "#FFB300")], "Which league survives? #whowins #nba #ufc", "WHAT'S THE BEST LEAGUE? COMMENT IT"),
    ("pop_turf", "WHICH AIRLINE WINS?", [br("Delta", "DELTA", "#C8102E"), br("United Airlines", "UNITED", "#1E88E5"), br("American Airlines", "AMERICAN", "#9E9E9E"), br("Southwest Airlines", "SOUTHWEST", "#FFBF27")], "Which airline wins? ✈️ #whowins #airlines #travel", "WHAT'S THE BEST AIRLINE? COMMENT IT"),
    ("royale", "TECH GIANT ROYALE", [br("Apple", "APPLE", "#BDBDBD"), br("Google", "GOOGLE", "#4285F4"), br("Amazon", "AMAZON", "#FF9900"), br("Nvidia", "NVIDIA", "#76B900"), br("Samsung", "SAMSUNG", "#1428A0"), br("Tesla", "TESLA", "#E82127")], "Tech giant royale 💻 Who survives? #whowins #apple #nvidia", "WHO WINS TECH? COMMENT IT"),
    ("pop_turf", "WHICH PAYMENT APP WINS?", [br("Venmo", "VENMO", "#008CFF"), br("Cash App", "CASH APP", "#00D632"), br("PayPal", "PAYPAL", "#FFB300"), br("Visa", "VISA", "#1A1F71")], "Which payment app wins? 💸 #whowins #venmo #cashapp", "WHAT DO YOU PAY WITH? COMMENT IT"),
    ("exit_royale", "WHICH FAST FOOD SURVIVES?", [br("McDonald's", "MCDONALD'S", "#FFC72C"), br("Burger King", "BURGER KING", "#D62300"), br("Taco Bell", "TACO BELL", "#A77BCA"), br("KFC", "KFC", "#FFFFFF"), br("Starbucks", "STARBUCKS", "#00704A")], "Which fast food survives? 🍔 #whowins #mcdonalds #tacobell", "WHAT'S YOUR GO-TO? COMMENT IT"),
    ("pop_turf", "WHICH MESSAGING APP WINS?", [br("WhatsApp", "WHATSAPP", "#25D366"), br("Telegram", "TELEGRAM", "#26A5E4"), br("Discord", "DISCORD", "#5865F2"), br("Snapchat", "SNAPCHAT", "#FFFC00")], "Which messaging app wins? 💬 #whowins #whatsapp #discord", "WHAT DO YOU TEXT ON? COMMENT IT"),
    ("royale", "SUPERCAR ROYALE: WHO SURVIVES?", [br("Ferrari", "FERRARI", "#DC0000"), br("Lamborghini", "LAMBORGHINI", "#DDB321"), br("Porsche", "PORSCHE", "#9E9E9E"), br("BMW", "BMW", "#1C69D4"), br("Audi", "AUDI", "#7E57C2"), br("Tesla", "TESLA", "#43A047")], "Supercar royale 🏎️ Who survives? #whowins #ferrari #lamborghini", "WHAT'S YOUR DREAM CAR? COMMENT IT"),
    ("pop_turf", "WHICH RIDE APP WINS?", [br("Uber", "UBER", "#FFFFFF"), br("Lyft", "LYFT", "#FF00BF"), br("DoorDash", "DOORDASH", "#FF3008"), br("Uber Eats", "UBER EATS", "#06C167")], "Which app wins? 🚗🍔 #whowins #uber #doordash", "WHAT DO YOU USE MOST? COMMENT IT"),
    ("exit_royale", "WHICH SPORTSWEAR SURVIVES?", [br("Nike", "NIKE", "#FF6F00"), br("Adidas", "ADIDAS", "#1E88E5"), br("Puma", "PUMA", "#43A047"), br("New Balance", "NEW BALANCE", "#CF0A2C"), br("Under Armour", "UNDER ARMOUR", "#9E9E9E"), br("Jordan", "JORDAN", "#8E24AA")], "Which sportswear brand survives? 👟 #whowins #nike #adidas", "WHAT DO YOU WEAR? COMMENT IT"),
    ("pop_turf", "WHICH STREAMING SITE WINS?", [br("Twitch", "TWITCH", "#9146FF"), br("Kick", "KICK", "#53FC18"), br("YouTube", "YOUTUBE", "#FF0000")], "Twitch, Kick or YouTube? 🎥 #whowins #twitch #kick", "WHERE DO YOU WATCH STREAMS? COMMENT IT"),
]
NETOPP = [("ishowspeed", "SPEED", "#E53935"), ("drake", "DRAKE", "#FFB300"), ("kendrick-lamar", "KENDRICK", "#FFD54F"), ("badbunny", "BAD BUNNY", "#FF4081"), ("chris-evans", "CHRIS EVANS", "#E53935"),
          ("robert-downey-jr", "RDJ", "#B71C1C"), ("lionel-messi", "MESSI", "#75AADB"), ("cristiano-ronaldo", "RONALDO", "#E8112D"), ("erling-haaland", "HAALAND", "#6CABDD"), ("kylian-mbappe", "MBAPPE", "#FEBE10"),
          ("tom-holland", "TOM HOLLAND", "#E53935"), ("vinicius-jr", "VINI JR", "#FEBE10"), ("jude-bellingham", "BELLINGHAM", "#FFFFFF"), ("andrew-garfield", "ANDREW GARFIELD", "#1E88E5")]
NFMT = ["turf", "paint_war", "push", "ring_break"]
CHG = [  # character groups (slot 7)
    ("pop_turf", "WHICH SPIDER-MAN WINS?", [fc("tobey-maguire", "TOBEY", "#E53935"), fc("andrew-garfield", "ANDREW", "#1E88E5"), fc("tom-holland", "TOM HOLLAND", "#FFB300")], "Which Spider-Man wins? 🕷️ #whowins #spiderman #tomholland", "WHO'S THE BEST SPIDER-MAN? COMMENT IT"),
    ("exit_royale", "WHICH VILLAIN SURVIVES?", [fc(f, n, c) for f, n, c in [("darth-vader", "VADER", "#E53935"), ("palpatine", "PALPATINE", "#7E57C2"), ("darth-maul", "MAUL", "#FFC107"), ("count-dooku", "DOOKU", "#29B6F6"), ("general-grievous", "GRIEVOUS", "#43A047"), ("doctor-doom", "DOOM", "#9E9E9E"), ("plankton", "PLANKTON", "#FF7043")]], "Which villain survives? 😈 #whowins #starwars #doctordoom", "WHO'S THE BEST VILLAIN? COMMENT IT"),
    ("royale", "FRUIT ROYALE: WHO SURVIVES?", [fc("fruit-" + f, f.upper(), c) for f, c in [("apple", "#43A047"), ("banana", "#7E57C2"), ("strawberry", "#29B6F6"), ("orange", "#1E88E5"), ("grape", "#FFB300"), ("watermelon", "#EC407A")]], "Fruit royale 🍓 Which fruit survives? #whowins #fruit #aifruit", "WHAT'S THE BEST FRUIT? COMMENT IT"),
    ("pop_turf", "WHICH STREAMER WINS?", [fc("mrbeast", "MRBEAST", "#29B6F6"), fc("ishowspeed", "SPEED", "#E53935"), fc("kai-cenat", "KAI CENAT", "#7E57C2")], "MrBeast, Speed or Kai? Who wins? #whowins #mrbeast #kaicenat", "WHO'S THE BEST STREAMER? COMMENT IT"),
    ("exit_royale", "WHO SURVIVES THE OFFICE?", [fc(f, n, c) for f, n, c in [("michael", "MICHAEL", "#1E88E5"), ("dwight", "DWIGHT", "#FFB300"), ("jim", "JIM", "#43A047"), ("pam", "PAM", "#EC407A"), ("kevin", "KEVIN", "#FF7043")]], "Who survives The Office? #whowins #theoffice #dwight", "WHO'S THE BEST CHARACTER? COMMENT IT"),
    ("pop_turf", "WHICH RAPPER WINS?", [fc("drake", "DRAKE", "#FFB300"), fc("kendrick-lamar", "KENDRICK", "#E53935"), fc("badbunny", "BAD BUNNY", "#EC407A")], "Drake, Kendrick or Bad Bunny? 🎤 #whowins #drake #badbunny", "WHO'S THE BEST? COMMENT IT"),
    ("exit_royale", "WHO SURVIVES HOGWARTS?", [fc(f, n, c) for f, n, c in [("harry", "HARRY", "#E53935"), ("hermione", "HERMIONE", "#EC407A"), ("ron", "RON", "#FF7043"), ("neville", "NEVILLE", "#FFB300"), ("luna", "LUNA", "#7E57C2"), ("ginny", "GINNY", "#43A047")]], "Who survives Hogwarts? ⚡ #whowins #harrypotter #hogwarts", "WHO'S THE BEST AT HOGWARTS? COMMENT IT"),
    ("pop_turf", "WHICH HOUSE WINS?", [lg(f, n, c) for f, n, c in [("gryffindor", "GRYFFINDOR", "#E53935"), ("slytherin", "SLYTHERIN", "#43A047"), ("ravenclaw", "RAVENCLAW", "#1E88E5"), ("hufflepuff", "HUFFLEPUFF", "#FFB300")]], "Which Hogwarts house wins? #whowins #harrypotter #gryffindor", "WHAT HOUSE ARE YOU IN? COMMENT IT"),
    ("royale", "SPONGEBOB ROYALE", [fc(f, n, c) for f, n, c in [("spongebob", "SPONGEBOB", "#1E88E5"), ("patrick", "PATRICK", "#7CB342"), ("sandy", "SANDY", "#EC407A"), ("mr-krabs", "MR. KRABS", "#1E88E5"), ("plankton", "PLANKTON", "#FFB300")]], "SpongeBob royale 🧽 Who survives? #whowins #spongebob #patrick", "WHO'S THE BEST? COMMENT IT"),
    ("exit_royale", "WHICH SOCCER STAR SURVIVES?", [fc(f, n, c) for f, n, c in [("lionel-messi", "MESSI", "#75AADB"), ("cristiano-ronaldo", "RONALDO", "#E8112D"), ("erling-haaland", "HAALAND", "#6CABDD"), ("kylian-mbappe", "MBAPPE", "#1E3FAF"), ("vinicius-jr", "VINI JR", "#FEBE10"), ("lamine-yamal", "YAMAL", "#A50044"), ("declan-rice", "RICE", "#EF0107"), ("kevin-de-bruyne", "DE BRUYNE", "#12A0D7")]], "Which soccer star survives? ⚽ #whowins #messi #ronaldo", "WHO'S THE BEST IN THE WORLD? COMMENT IT"),
    ("pop_turf", "WHICH JURASSIC WINS?", [lg("jurassic-park", "JURASSIC PARK", "#E53935"), lg("jurassic-world", "JURASSIC WORLD", "#1E88E5"), lg("marvel", "MARVEL", "#FFB300")], "Jurassic Park, Jurassic World or Marvel? #whowins #jurassicpark #marvel", "WHAT'S THE BEST FRANCHISE? COMMENT IT"),
    ("royale", "PIXAR ROYALE", [fc(f, n, c) for f, n, c in [("woody", "WOODY", "#E8B923"), ("buzz-lightyear", "BUZZ", "#9B5CFF"), ("mike-wazowski", "MIKE", "#29B6F6"), ("remy", "REMY", "#FF7043"), ("nemo", "NEMO", "#1E88E5")]], "Pixar royale ⚔️ Who survives? #whowins #pixar #toystory", "WHO'S THE BEST PIXAR CHARACTER? COMMENT IT"),
    ("pop_turf", "AVENGERS: WHO WINS?", [fc("chris-evans", "CHRIS EVANS", "#1E88E5"), fc("robert-downey-jr", "RDJ", "#E53935"), fc("doctor-doom", "DOCTOR DOOM", "#43A047")], "Chris Evans, RDJ or Doctor Doom? #whowins #avengers #doctordoom", "WHO WINS? COMMENT IT"),
    ("exit_royale", "WHICH FRUIT SURVIVES?", [fc("fruit-" + f, f.upper(), c) for f, c in [("apple", "#43A047"), ("banana", "#7E57C2"), ("strawberry", "#29B6F6"), ("orange", "#1E88E5"), ("grape", "#FFB300"), ("watermelon", "#EC407A"), ("pineapple", "#E53935"), ("cherry", "#43A047")]], "Which fruit survives? 🍒 #whowins #fruit #aifruit", "WHAT'S THE BEST FRUIT? COMMENT IT"),
]
import datetime
d0 = datetime.date(2026, 12, 29)
for i in range(14):
    D = str(d0 + datetime.timedelta(days=i))
    a, b, cap, f = BR1[i]; one(D, f, a, b, f"{a['name']} vs {b['name']}: WHO WINS?", cap, tags=["logo"])
    a, b, cap, f = CH1[i]; one(D, f, a, b, f"{a['name']} vs {b['name']}: WHO WINS?", cap)
    fm = CFMT[i]; fls = flags(CSETS[i])
    if fm == "royale": fls = fls[:6]
    if fm == "pop_turf": fls = fls[:4]
    grp(D, fm, CTITLE[fm], fls, "Which country wins? 🌍 #whowins #countries #flags", "WHICH COUNTRY SHOULD BE NEXT? COMMENT IT", tags=["flag", "israel"], win_idx=0 if ISRAEL_WINS[i] else (R.randrange(len(fls)) if fm == "exit_royale" else None), name=f"countries-{fm}")
    fm, title, items, cap, end = EXP[i]; grp(D, fm, title, items, cap, end, tags=["experiment"])
    fm, title, items, cap, end = BRG[i]; grp(D, fm, title, items, cap, end, tags=["logo"])
    f_, n_, c_ = NETOPP[i]; one(D, NFMT[i % 4], NET, fc(f_, n_, c_), f"NETANYAHU vs {n_}: WHO WINS?", f"Netanyahu or {n_.title()}? Who wins? #whowins #netanyahu #{n_.lower().replace(' ', '').replace('.', '')}", tags=["netanyahu"])
    fm, title, items, cap, end = CHG[i]; grp(D, fm, title, items, cap, end)
json.dump(out, open("ppc/configs/trip/ppc_plan.json", "w"), indent=1)
print(len(out), "configs")
# ---- reorder each day so the same format is never back to back (Carter's variety rule) ----
import itertools
final = []
for D in sorted(set(o["day"] for o in out)):
    items = [o for o in out if o["day"] == D]
    best = None
    for perm in itertools.permutations(range(7)):
        ks = [items[j]["kind"] for j in perm]
        if any(ks[x] == ks[x + 1] for x in range(6)): continue
        cost = sum(abs(j - x) for x, j in enumerate(perm))
        if best is None or cost < best[0]: best = (cost, perm)
    for x, j in enumerate(best[1]):
        o = dict(items[j]); old = o["cfg"]; base = old.split("/")[-1].split("_", 2)[2]
        o["slot"] = SLOTS[x]; o["cfg"] = f"ppc/configs/trip/cfg/{D}_s{x+1}_{base}"; o["file"] = f"ppc/queue/trip/{D}_s{x+1}_{base[:-5]}.mp4"
        o["_tmp"] = old; final.append(o)
data = {o["_tmp"]: open(o["_tmp"]).read() for o in final}
for f in data: os.remove(f)
for o in final: open(o["cfg"], "w").write(data.pop(o["_tmp"])); o.pop("_tmp")
json.dump(final, open("ppc/configs/trip/ppc_plan.json", "w"), indent=1)
print("reordered")
