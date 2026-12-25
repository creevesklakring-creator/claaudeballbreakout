# builds the Beastly Stats topics for Carter's trip (Dec 29 2026 to Jan 11 2027), written Dec 25 2026.
# Data (all from GitHub, pulled Dec 25 2026 into /tmp/st/trip and /tmp/st/rtb):
#   komed3/rtb-api (Forbes real-time billionaires, git clone, latest 2026-12-25)      -> /tmp/st/rtb
#   nflverse/nfldata data/games.csv (through 2026 Week 15; one Week 16 game dropped)  -> /tmp/st/trip/games.csv
#   owid/co2-data owid-co2-data.csv, owid/energy-data owid-energy-data.csv            -> /tmp/st/trip/co2.csv, en.csv
#   utdata/rwd-billboard-data hot-100-current.csv, billboard-200-current.csv          -> /tmp/st/trip/hot.csv, b200.csv
# usage: python3 stats/data/build_trip.py PART   (money, nfl, pop, world)
import os,sys,json; os.chdir('/home/claude/claaudeballbreakout')
src=open('stats/data/build_2026-12-23.py').read(); exec(src[:src.index("part=sys.argv")])   # save(), ever(), FC flags, look(), HUE
import pandas as pd,numpy as np
T='/tmp/st/trip/'; part=sys.argv[1] if len(sys.argv)>1 else 'all'

# ---------------- money: Forbes real-time via rtb-api ----------------
Rr='/tmp/st/rtb/api/profile/'
def rload(ids):
    D={};N={}
    for u in ids:
        N[u]=json.load(open(Rr+u+'/info')); D[u]=pd.Series({pd.Timestamp(l.split()[0]):float(l.split()[2])/1000 for l in open(Rr+u+'/history') if l.strip()})
    return pd.DataFrame(D).sort_index(),N
def despike(s):
    # drop one-off glitches in the real-time feed (e.g. Harold Hamm $49B for one day in Nov 2022): a point more than 30% away from
    # the median of the 9 points around it is dropped; real jumps (IPOs) last and move the median with them
    s=s.dropna(); m=s.rolling(9,center=True,min_periods=3).median(); return s[((s/m-1).abs()<=.3)|(s<1)]
def rich(name,ids,cfg,merge={},drop=(),rename={},end=None,start='2020-01-01'):
    D,N=rload([u for u in ids if u not in drop]+[b for v in merge.values() for b in v if b not in ids])
    for a,bs in merge.items():                 # one fortune split over two profile ids (renames, family splits): continue a with b
        for b in bs: D[a]=D[a].fillna(D.pop(b))
    # automatic duplicate merge: Forbes sometimes keeps one person under two profile ids (andrew-and-nicola-forrest and andrew-forrest,
    # alexey-mordashov-family and alexey-mordashov). Same last name and one name's words a subset of the other's -> one person:
    # keep the profile with more data points and fill its gaps from the other
    import re
    tok=lambda n:set(re.sub(r'[^a-z ]','',n.lower().replace('&',' ').replace(' family','')).split())-{'and','jr','sr','ii','iii'}
    for a in sorted(D,key=lambda c:D[c].count()):
        for b in list(D):
            if b==a or a not in D: continue
            ta,tb=tok(N[a]['name']),tok(N[b]['name'])
            if (ta==tb and len(ta)>=2 or N[a]['name'].replace(' & family','').split()[-1].lower()==N[b]['name'].replace(' & family','').split()[-1].lower()) and (ta<=tb or tb<=ta) and min(len(ta),len(tb))>=2 and D[b].count()>=D[a].count() and (D[a].notna()&D[b].notna()).sum()<=.2*D[a].count():
                print('  MERGE',a,D[a].count(),'->',b,D[b].count()); D[b]=D[b].fillna(D.pop(a)); break
    D=pd.DataFrame({c:despike(D[c]) for c in D}).sort_index()
    if end: D=D[D.index<=end]
    last=D.index.max(); D=D[D.index>=start]
    # people who died go to 0 the day after their last real value (their fortune passed to heirs); people whose profile just stops
    # (still alive) are held at their last value by the renderer, and are checked by hand to be outside the final top 10
    for c in D:
        lv=D[c].last_valid_index()
        if lv is not None and lv<last-pd.Timedelta(days=60) and N[c].get('deceased'): D.loc[lv+pd.Timedelta(days=1),c]=0.0
        elif lv is not None and lv<last-pd.Timedelta(days=60): print('  HELD (profile stops, alive):',c,lv.date(),round(D[c][lv],1))
    D=D.sort_index().interpolate(limit_area='inside',limit=80)
    M=D.groupby(D.index.to_period('M')).last(); M.index=[p.year+(p.month-.5)/12 for p in M.index]; M.index=[float(M.index[0]-.5/12)]+list(M.index[1:-1])+[round(last.year+(last.dayofyear-.5)/366,3)]
    M=M[list(ever(M))]; info={c:(N[c]['name'],N[c].get('deceased'),D[c].first_valid_index().date(),D[c].last_valid_index().date()) for c in M}
    M.columns=[rename.get(c,N[c]['name'].replace(' & family','')) for c in M]
    assert M.columns.is_unique,M.columns
    save(name,M.round(3),dict(cfg,prefix='$',suffix='B'))
    for k,v in info.items(): print(' ',k,v)
    fin=M.ffill().iloc[-1].sort_values(ascending=False).head(10); st=[c for c in fin.index if pd.isna(M[c].iloc[-1]) and fin[c]>0]
    print('FINAL TOP 10:',fin.round(1).to_dict()); print('STALE IN FINAL TOP 10:' if st else 'final top 10 all live',st); return M
ind=lambda k:json.load(open('/tmp/st/rtb/api/filter/industry/'+k))
cty=lambda k:json.load(open('/tmp/st/rtb/api/filter/country/'+k))
SRC='Forbes real-time billionaires via komed3/rtb-api, Jan 2020 to Dec 25 2026'
if part in('money','all'):
    rich('richest_food',ind('food-beverage'),dict(title='RICHEST IN FOOD',subtitle='SINCE 2020',note='NET WORTH, FORBES FOOD AND DRINK ONLY',end_line='WHO PASSES ZHONG SHANSHAN?',source=SRC+' (industry: food and beverage)'))
    rich('richest_energy',ind('energy'),dict(title='RICHEST IN ENERGY',subtitle='SINCE 2020',note='NET WORTH, FORBES ENERGY ONLY',end_line='CAN ANYONE CATCH THE BATTERY KING?',source=SRC+' (industry: energy)'),drop=('leonid-fedun-family',))
    rich('richest_sports',ind('sports'),dict(title='RICHEST FROM SPORTS',subtitle='SINCE 2020',note='NET WORTH, FORTUNES FORBES FILES UNDER SPORTS',end_line='WHO PASSES KROENKE?',source=SRC+' (industry: sports)'))
    rich('richest_mining',ind('metals-mining'),dict(title='RICHEST IN MINING',subtitle='SINCE 2020',note='NET WORTH, FORBES METALS AND MINING ONLY',end_line='WHO DIGS UP THE MOST?',source=SRC+' (industry: metals and mining)'))
    # REJECTED: Rocco Commisso's profile stops, he would sit in the final top 10 on a stale value
    # rich('richest_telecom',ind('telecom'),dict(title='RICHEST IN TELECOM',subtitle='SINCE 2020',note='NET WORTH, FORBES TELECOM ONLY',end_line='CAN ANYONE CATCH SLIM?',source=SRC+' (industry: telecom)'))
    rich('richest_healthcare',ind('healthcare'),dict(title='RICHEST IN HEALTHCARE',subtitle='SINCE 2020',note='NET WORTH, FORBES HEALTHCARE ONLY',end_line='WHO IS NEXT?',source=SRC+' (industry: healthcare)'))
    # NOT USED: no second source found in time
    # rich('richest_real_estate',ind('real-estate'),dict(title='RICHEST IN REAL ESTATE',subtitle='SINCE 2020',note='NET WORTH, FORBES REAL ESTATE ONLY',end_line='WHO OWNS THE MOST?',source=SRC+' (industry: real estate)'))
    rich('richest_manufacturing',ind('manufacturing'),dict(title='RICHEST IN MANUFACTURING',subtitle='SINCE 2020',note='NET WORTH, FORBES MANUFACTURING ONLY',end_line='WHO IS NEXT?',source=SRC+' (industry: manufacturing)'))
    rich('richest_diversified',ind('diversified'),dict(title='RICHEST CONGLOMERATES',subtitle='SINCE 2020',note='NET WORTH, FORBES DIVERSIFIED ONLY',end_line='AMBANI OR ADANI?',source=SRC+' (industry: diversified)'))
    # NOT USED: Adelson leads the whole way (2 lead changes)
    # rich('richest_casinos',ind('gambling-casinos'),dict(title='RICHEST IN CASINOS',subtitle='SINCE 2020',note='NET WORTH, FORBES GAMBLING AND CASINOS ONLY',end_line='WHO HITS THE JACKPOT NEXT?',source=SRC+' (industry: gambling and casinos)'))
    # REJECTED: Kuehne's profile stops Aug 2026 but he is No. 1
    # rich('richest_logistics',ind('logistics'),dict(title='RICHEST IN SHIPPING',subtitle='SINCE 2020',note='NET WORTH, FORBES LOGISTICS ONLY',end_line='WHO IS NEXT?',source=SRC+' (industry: logistics)'))

# ---------------- sports: nflverse games.csv, regular season through 2026 Week 15 ----------------
if part in('nfl','all'):
    src=open('stats/data/build_2026-12-20.py').read(); exec(src[src.index("LG=lambda"):src.index("G=pd.read_csv")])   # LG, col, TN, fx
    G=pd.read_csv(T+'games.csv'); G=G[G.season.between(2000,2026)&G.home_score.notna()&~((G.season==2026)&(G.week>15))].copy()
    G['home_team']=G.home_team.replace(fx); G['away_team']=G.away_team.replace(fx)
    R=G[G.game_type=='REG'].copy(); R['p']=(R.season+R.week/np.where(R.season>=2021,18,17)).round(4); wk=int(R[R.season==2026].week.max()); print('last',R.gameday.max(),wk)
    hw=R.home_score>R.away_score; aw=R.away_score>R.home_score
    def tw(m): return pd.concat([R[hw&m][['p','home_team']].set_axis(['p','t'],axis=1),R[aw&m][['p','away_team']].set_axis(['p','t'],axis=1)])
    def race(W,name,cfg,start=2003.0,val=None):
        W=W.assign(v=1) if val is None else W.rename(columns={val:'v'})
        Q=W.pivot_table(index='p',columns='t',values='v',aggfunc='sum').fillna(0).cumsum(); Q=Q[Q.index>=start]; Q=Q[list(ever(Q))].astype(int)
        Lk={TN[t]:[[float(Q.index[0]),col.get(LG(t),'7C858C'),LG(t)]] for t in Q}; Q.columns=[TN[t] for t in Q]
        save(name,Q,dict(cfg,label_mode='cumulative'),Lk); print(Q.iloc[-1].sort_values().tail(12).to_dict()); return Q
    S=f'nflverse game results, 2000 to 2026 Week {wk}'
    race(tw(R.overtime==1),'nfl_overtime_wins',dict(title='MOST OVERTIME WINS',subtitle='BY TEAM SINCE 2000',note=f'REGULAR SEASON OVERTIME WINS, THROUGH WEEK {wk}',end_line='WHO IS CLUTCH IN OT?',source=S+' (overtime flag)'))
    race(tw((R.home_score==0)|(R.away_score==0)),'nfl_shutouts',dict(title='MOST SHUTOUT WINS',subtitle='BY TEAM SINCE 2000',note=f'REGULAR SEASON WINS ALLOWING 0 POINTS, THROUGH WEEK {wk}',end_line='WHO HAS THE BEST DEFENSE?',source=S),start=2004.0)
    F=pd.concat([R[R.home_score>=40][['p','home_team']].set_axis(['p','t'],axis=1),R[R.away_score>=40][['p','away_team']].set_axis(['p','t'],axis=1)])
    race(F,'nfl_40_point_games',dict(title='MOST 40 POINT GAMES',subtitle='BY TEAM SINCE 2000',note=f'REGULAR SEASON GAMES SCORING 40 OR MORE, THROUGH WEEK {wk}',end_line='WHO HAS THE BEST OFFENSE?',source=S))
    race(tw(R.weekday=='Monday'),'nfl_monday_wins',dict(title='MOST MONDAY NIGHT WINS',subtitle='BY TEAM SINCE 2000',note=f'REGULAR SEASON GAMES PLAYED ON A MONDAY, THROUGH WEEK {wk}',end_line='WHO OWNS MONDAY NIGHT?',source=S+' (game weekday)'),start=2004.0)
    race(tw(R.weekday=='Thursday'),'nfl_thursday_wins',dict(title='MOST THURSDAY WINS',subtitle='BY TEAM SINCE 2000',note=f'REGULAR SEASON GAMES PLAYED ON A THURSDAY, THROUGH WEEK {wk}',end_line='WHO SHOWS UP ON THURSDAY?',source=S+' (game weekday)'),start=2008.0)
    cold=R.temp<=32
    race(tw(cold),'nfl_freezing_wins',dict(title='MOST FREEZING GAME WINS',subtitle='BY TEAM SINCE 2000',note=f'REGULAR SEASON WINS AT 32 F OR COLDER AT KICKOFF, THROUGH WEEK {wk}',end_line='WHO OWNS THE COLD?',source=S+' (kickoff temperature, outdoor games)'),start=2004.0)
    # upset wins: won as the betting underdog (spread_line > 0 means the home team was favored)
    race(pd.concat([R[hw&(R.spread_line<0)][['p','home_team']].set_axis(['p','t'],axis=1),R[aw&(R.spread_line>0)][['p','away_team']].set_axis(['p','t'],axis=1)]),'nfl_upset_wins',dict(title='MOST UPSET WINS',subtitle='BY TEAM SINCE 2000',note=f'REGULAR SEASON WINS AS THE BETTING UNDERDOG, THROUGH WEEK {wk}',end_line='WHO IS THE BEST UNDERDOG?',source=S+' (closing point spread)'))
    # playoff points, 2000 to 2025 playoffs (period = season + 1.05, cumulative after each postseason)
    P=G[G.game_type!='REG']; pp=pd.concat([P[['season','home_team','home_score']].set_axis(['s','t','v'],axis=1),P[['season','away_team','away_score']].set_axis(['s','t','v'],axis=1)])
    pp=pp[pp.s<=2025]; pp['p']=(pp.s+1.05).astype(float)
    Q=race(pp[['p','t','v']],'nfl_playoff_points',dict(title='MOST PLAYOFF POINTS',subtitle='BY TEAM SINCE 2000',note='POINTS SCORED IN PLAYOFF GAMES, 2000 TO 2025 SEASONS',end_line='WHO CATCHES THE PATRIOTS?',source='nflverse game results, playoffs of the 2000 to 2025 seasons'),start=2001.05,val='v')

# ---------------- pop: Billboard Hot 100 and Billboard 200 (utdata/rwd-billboard-data), chart dated Dec 26 2026 ----------------
if part in('pop','all'):
    def lead(s): return s.str.replace('Lil Nas X','Lil Nas_X').str.replace('Tyler, The Creator','Tyler_The Creator').str.split(r' Featuring | featuring | & | X | x | With | with |, | And | Duet With ',regex=True).str[0].str.strip().str.replace('Lil Nas_X','Lil Nas X').str.replace('Tyler_The Creator','Tyler, The Creator')
    def chart(f):
        h=pd.read_csv(T+f); h['chart_week']=pd.to_datetime(h.chart_week); h=h[h.chart_week>='2000-01-01'].copy(); h['lead']=lead(h.performer)
        h['p']=h.chart_week.dt.year+(h.chart_week.dt.dayofyear-1)/365.25; return h
    def mrace(t,name,cfg,start=2001.0):
        Q=t.assign(v=1).pivot_table(index='p',columns='lead',values='v',aggfunc='sum').fillna(0).cumsum()
        M=Q.groupby((Q.index*12).astype(int)).last(); M.index=M.index/12.0; M=M[M.index>=start]; M=M[list(ever(M))].astype(int)
        save(name,M,dict(cfg,label_mode='cumulative')); print(M.iloc[-1].sort_values().tail(14).to_dict()); return M
    BB='Billboard {} weekly charts via utdata/rwd-billboard-data, Jan 2000 to chart dated Dec 26 2026; lead artist only'
    h=chart('hot.csv')
    mrace(h,'hot100_chart_weeks',dict(title='MOST WEEKS ON THE HOT 100',subtitle='AS LEAD ARTIST SINCE 2000',note='SONG WEEKS ON THE BILLBOARD HOT 100 AS LEAD ARTIST, THROUGH DEC 26, 2026',end_line='WHO RULES THE CHART?',source=BB.format('Hot 100')+'; every week each song spent on the chart'))
    n1=h[h.current_week==1].sort_values('chart_week').drop_duplicates(['title','performer'])
    mrace(n1,'hot100_no1_songs',dict(title='MOST NO. 1 SONGS',subtitle='AS LEAD ARTIST SINCE 2000',note='BILLBOARD HOT 100 NO. 1 HITS AS LEAD ARTIST, THROUGH DEC 26, 2026',end_line='WHO GETS THE NEXT NO. 1?',source=BB.format('Hot 100')+'; songs that reached No. 1 since Jan 2000'),start=2002.0)
    en=h.sort_values('chart_week').drop_duplicates(['title','performer'])
    mrace(en,'hot100_entries',dict(title='MOST HOT 100 SONGS',subtitle='AS LEAD ARTIST SINCE 2000',note='SONGS THAT MADE THE BILLBOARD HOT 100 AS LEAD ARTIST, THROUGH DEC 26, 2026',end_line='CAN ANYONE CATCH DRAKE?',source=BB.format('Hot 100')+'; songs that first charted since Jan 2000'))
    b=chart('b200.csv'); b=b[~b.performer.str.contains('Soundtrack|Various Artists|Cast',case=False)]
    # albums: every billed artist gets credit for a joint album (Billboard counts "Drake & 21 Savage" for both), features do not
    KEEP=('Mumford & Sons','Tom Petty & The Heartbreakers','Simon & Garfunkel','Brooks & Dunn','Big & Rich','Hootie & The Blowfish','Earth, Wind & Fire','Bob Seger & The Silver Bullet Band','Crosby, Stills, Nash & Young','Florence + The Machine','Dan + Shay','Mary Mary','Bruce Springsteen & The E Street Band','Marley & Me','Hall & Oates','Daryl Hall & John Oates','Tyler, The Creator','Kool & The Gang','Jay & The Americans','Sly & The Family Stone','Prince And The Revolution','Prince & The Revolution','Tom Petty And The Heartbreakers')
    def credits(x):
        x=x.replace('¥$: ','').replace('Jay Z Kanye West','JAY-Z & Kanye West').replace('/',' & ').replace('Jay-Z','JAY-Z').replace('Jay Z','JAY-Z').replace('Tyler, the Creator','Tyler, The Creator').replace('Beyoncé','Beyonce')
        x=x.split(' Featuring ')[0]
        if x in KEEP or any(k in x for k in KEEP): return [x]
        return [y.strip() for y in x.replace(' And ',' & ').split(' & ')]
    b['lead']=b.performer.map(credits); b=b.explode('lead')
    a1=b[b.current_week==1]
    mrace(a1,'b200_no1_weeks',dict(title='MOST WEEKS AT NO. 1',subtitle='BILLBOARD 200 ALBUMS SINCE 2000',note='WEEKS AT NO. 1 ON THE BILLBOARD 200, JOINT ALBUMS COUNT FOR BOTH, THROUGH DEC 26, 2026',end_line='WHO HAS THE BIGGEST ALBUMS?',source=BB.format('200')+'; joint albums credited to every billed artist (not features); soundtracks and various artists left out'),start=2002.0)
    mrace(a1.sort_values('chart_week').drop_duplicates(['title','performer','lead']),'b200_no1_albums',dict(title='MOST NO. 1 ALBUMS',subtitle='BILLBOARD 200 SINCE 2000',note='ALBUMS THAT REACHED NO. 1, JOINT ALBUMS COUNT FOR BOTH, THROUGH DEC 26, 2026',end_line='CAN ANYONE CATCH TAYLOR?',source=BB.format('200')+'; albums that reached No. 1 since Jan 2000; soundtracks and various artists left out'),start=2002.0)
    mrace(b,'b200_chart_weeks',dict(title='MOST ALBUM CHART WEEKS',subtitle='BILLBOARD 200 SINCE 2000',note='ALBUM WEEKS ON THE BILLBOARD 200, JOINT ALBUMS COUNT FOR BOTH, THROUGH DEC 26, 2026',end_line='WHO NEVER LEAVES THE CHART?',source=BB.format('200')+'; every week each album spent on the chart; soundtracks and various artists left out'))

# ---------------- world: Our World in Data (energy and CO2 datasets on GitHub) ----------------
if part in('world','all'):
    FC.update({'Qatar':'qa','Kuwait':'kw','Oman':'om','Bahrain':'bh','Trinidad and Tobago':'tt','Brunei':'bn','Luxembourg':'lu','Iceland':'is','Norway':'no','Libya':'ly','Iraq':'iq','Nigeria':'ng','Algeria':'dz','Angola':'ao','Colombia':'co','Turkmenistan':'tm','Azerbaijan':'az','Mongolia':'mn','Netherlands':'nl','Malaysia':'my','Egypt':'eg','Argentina':'ar','Pakistan':'pk','Bangladesh':'bd','Ethiopia':'et','Belgium':'be','Sweden':'se','Finland':'fi','Denmark':'dk','Chile':'cl','Greece':'gr','Israel':'il','Jordan':'jo','Hungary':'hu','Portugal':'pt','Estonia':'ee','Czechia':'cz','Austria':'at','New Zealand':'nz','Ireland':'ie','Singapore':'sg','Vietnam':'vn','Philippines':'ph','Uzbekistan':'uz','Kazakhstan':'kz','United Arab Emirates':'ae','Venezuela':'ve','Saudi Arabia':'sa','Ecuador':'ec','Gabon':'ga','Equatorial Guinea':'gq','Congo':'cg','Sudan':'sd','Syria':'sy','Yemen':'ye','Romania':'ro','Bulgaria':'bg','Slovakia':'sk','Serbia':'rs','Belarus':'by','Myanmar':'mm','Tanzania':'tz','Brazil':'br','Peru':'pe','Thailand':'th','Iran':'ir','Mexico':'mx','Indonesia':'id','Turkey':'tr','Ukraine':'ua','Poland':'pl','Australia':'au','South Africa':'za','Taiwan':'tw','Italy':'it','Spain':'es','France':'fr','Canada':'ca','Russia':'ru','Japan':'jp','South Korea':'kr','United Kingdom':'gb','Germany':'de','India':'in','China':'cn','United States':'us','Switzerland':'ch','North Korea':'kp','Zimbabwe':'zw','Colombia':'co','Vietnam':'vn'})
    EN=pd.read_csv(T+'en.csv'); CO=pd.read_csv(T+'co2.csv')
    def ow(d,col,name,start,cfg,popmin=None,end=None,dec=1,scale=1):
        d=d[d.iso_code.notna()&~d.iso_code.astype(str).str.startswith('OWID')]
        q=d[d.year>=start].pivot(index='year',columns='country',values=col)*scale; q.index=q.index.astype(float)
        if end: q=q[q.index<=end]
        q=q.where(q>0); q=q[q.notna().any(axis=1)]
        if popmin:   # only countries with at least popmin people in that year (keeps tiny states out of per-person charts)
            pp=d[d.year>=start].pivot(index='year',columns='country',values='population'); pp.index=pp.index.astype(float); q=q.where(pp.reindex_like(q)>=popmin)
        q=q[list(ever(q))]; miss=[x for x in q if x not in FC]; print(name,'last',q.index[-1],'noflag',miss,'nan last row',q.iloc[-1].isna().sum())
        q=q[[x for x in q if x in FC]]
        save(name,q.round(dec),dict(cfg,source=cfg['source']+f', {start} to {int(q.index[-1])}'),look(q.columns,q.index[0]))
        print(q.loc[[x for x in (float(start),2000.,2010.,q.index[-1]) if x in q.index]].T.sort_values(q.index[-1]).tail(12).round(1).to_string()); return q
    OE='Our World in Data energy dataset (Energy Institute Statistical Review)'
    ow(EN,'oil_production','oil_production',1985,dict(title='MOST OIL PRODUCED',subtitle='BY COUNTRY SINCE 1985',note='TERAWATT HOURS OF OIL A YEAR',end_line='CAN ANYONE CATCH THE USA?',source=OE))
    ow(EN,'gas_production','gas_production',1985,dict(title='MOST GAS PRODUCED',subtitle='BY COUNTRY SINCE 1985',note='TERAWATT HOURS OF NATURAL GAS A YEAR',end_line='USA OR RUSSIA?',source=OE))
    ow(EN,'coal_production','coal_production',1985,dict(title='MOST COAL MINED',subtitle='BY COUNTRY SINCE 1985',note='TERAWATT HOURS OF COAL A YEAR',end_line='WILL INDIA CATCH CHINA?',source=OE))
    # NOT USED: too close to renewable_power (USED Dec 24, 'MOST CLEAN POWER', China), checked anyway vs Ember 2025 shares
    # ow(EN,'low_carbon_electricity','low_carbon_power',1985,dict(title='MOST LOW CARBON POWER',subtitle='BY COUNTRY SINCE 1985',note='TERAWATT HOURS A YEAR FROM NUCLEAR AND RENEWABLES',end_line='CAN ANYONE CATCH CHINA?',source='Our World in Data energy dataset (Ember and Energy Institute)'))
    ow(EN,'fossil_electricity','fossil_power',1985,dict(title='MOST FOSSIL POWER',subtitle='BY COUNTRY SINCE 1985',note='TERAWATT HOURS A YEAR FROM COAL, GAS AND OIL',end_line='WHO BURNS THE MOST?',source='Our World in Data energy dataset (Ember and Energy Institute)'),end=2024)   # 2025 missing for Saudi Arabia, Indonesia, Ukraine
    ow(CO,'cumulative_co2','co2_all_time',1900,dict(title='MOST CO2 EVER',subtitle='ALL TIME, BY COUNTRY',note='BILLION TONNES OF CO2 EMITTED IN TOTAL SINCE 1750',end_line='WHO IS MOST TO BLAME?',decimals=0,source='Our World in Data CO2 dataset (Global Carbon Project), running total since 1750, shown from'),dec=1,scale=.001)
    # NOT USED: China leads the whole way (0 lead changes), and early years are estimates
    # ow(CO,'methane','methane',1990,dict(title='MOST METHANE',subtitle='BY COUNTRY SINCE 1990',note='MILLION TONNES OF CO2 EQUIVALENT A YEAR',end_line='WHO IS THE BIGGEST POLLUTER?',source='Our World in Data CO2 dataset (Jones et al. methane emissions)'))
    ow(CO,'co2_per_capita','co2_per_person',1960,dict(title='MOST CO2 PER PERSON',subtitle='BY COUNTRY SINCE 1960',note='TONNES A YEAR PER PERSON, COUNTRIES WITH 1 MILLION PEOPLE OR MORE',end_line='IS YOUR COUNTRY ON IT?',decimals=1,source='Our World in Data CO2 dataset (Global Carbon Project)'),popmin=1e6)
