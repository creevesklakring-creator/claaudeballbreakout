# builds the Dec 27 Beastly Stats (written Dec 27 morning). Data in /tmp/st:
#   games.csv (raw.githubusercontent.com/nflverse/nfldata/master/data/games.csv, through Dec 26 2026, Week 16 partly played)
#   stats_player_week_YYYY.csv (github.com/nflverse/nflverse-data/releases/download/stats_player/), pbp/pbp_YYYY.csv.gz (nflverse pbp)
#   hot.csv (utdata/rwd-billboard-data hot-100-current.csv), pop.csv (datasets/population, World Bank), rtb (komed3/rtb-api shallow clone)
# usage: python3 stats/data/build_2026-12-27.py PART
import os,sys; os.chdir('/home/claude/claaudeballbreakout')
src=open('stats/data/build_2026-12-23.py').read(); exec(src[:src.index("part=sys.argv")])   # save(), ever(), FC flags, look(), HUE
part=sys.argv[1] if len(sys.argv)>1 else 'all'
if part in('wins20','all'):
    # NFL regular season wins by team since the 2020 season, through the latest game in games.csv (Dec 26 2026)
    src=open('stats/data/build_2026-12-20.py').read(); exec(src[src.index("LG=lambda"):src.index("# 1 points scored")])
    R=G[(G.game_type=='REG')&(G.season>=2020)].copy(); R['p']=(R.season+R.week/np.where(R.season>=2021,18,17)).round(4); last=R.gameday.max(); print('last',last)
    W=pd.concat([R[R.home_score>R.away_score][['p','home_team']].set_axis(['p','t'],axis=1),R[R.away_score>R.home_score][['p','away_team']].set_axis(['p','t'],axis=1)])
    start=2020.5   # counts are since Week 1 of 2020; shown from mid 2020 so the opening ties do not crowd
    Q=W.assign(v=1).pivot_table(index='p',columns='t',values='v',aggfunc='sum').fillna(0).cumsum(); Q=Q[Q.index>=start]; Q=Q[list(ever(Q))].astype(int)
    Lk={TN[t]:[[start,col.get(LG(t),'7C858C'),LG(t)]] for t in Q}; Q.columns=[TN[t] for t in Q]
    save('nfl_wins_2020s',Q,dict(title='MOST NFL WINS',subtitle='BY TEAM SINCE 2020',note='REGULAR SEASON WINS, 2020 THROUGH DEC 26, 2026',end_line='IS THIS THE BILLS DECADE?',label_mode='cumulative',
         source='nflverse game results (nfldata games.csv), 2020 Week 1 through Dec 26 2026; checked against StatMuse wins since 2020 (all 16 top teams exact through Nov 2 2026), StatMuse since 2023 (exact), Chiefs 40 wins 2020-2022 (StatMuse), and Bleacher Report 2026 standings through Week 15 plus Week 16 results'),Lk)
    print(Q.iloc[-1].sort_values().tail(14))
    for y in (2021.,2023.,2025.): print(y, Q[Q.index<=y].iloc[-1].nlargest(6).to_dict())
if part in('kick','all'):
    # points by kickers (position K): FG x3 + extra points, plus the rare TD or 2-pt by a kicker (Feely, Sanders, Seder), so totals equal the
    # official scoring records. Regular season, nflverse weekly player stats 2000 to Dec 26 2026.
    src=open('stats/data/build_2026-12-20.py').read(); exec(src[src.index("LG=lambda"):src.index("TN=dict")])
    c=['player_id','player_display_name','position','season','week','season_type','team','fg_made','pat_made','rushing_tds','receiving_tds','special_teams_tds','fumble_recovery_tds','def_tds','rushing_2pt_conversions','receiving_2pt_conversions']
    A=pd.concat([pd.read_csv(f'/tmp/st/stats_player_week_{y}.csv',usecols=c) for y in range(2000,2027)]); A=A[A.season_type=='REG']; A=A[~((A.season<2021)&(A.week>17))]
    kid=set(A[A.position=='K'].player_id); A=A[A.player_id.isin(kid)].copy(); f=A.fillna(0)
    A['pts']=f.fg_made*3+f.pat_made+6*(f.rushing_tds+f.receiving_tds+f.special_teams_tds+f.fumble_recovery_tds+f.def_tds)+2*(f.rushing_2pt_conversions+f.receiving_2pt_conversions)
    A['p']=(A.season+A.week/np.where(A.season>=2021,18,17)).round(4)
    W=A.pivot_table(index='p',columns='player_id',values='pts',aggfunc='sum').fillna(0).cumsum(); W=W[W.index>=2002.0]; E=list(ever(W)); W=W[E].astype(int)
    nm=A.drop_duplicates('player_id',keep='last').set_index('player_id').player_display_name; assert nm[E].is_unique
    L={}
    for q in E:
        g=A[A.player_id==q].sort_values('p'); prev=None; o=[]
        for t,v in zip(g.team,g.p):
            if t!=prev: fl=LG(t); assert os.path.exists(fl),fl; o.append([float(v),col.get(fl,'7C858C'),fl]); prev=t
        L[nm[q]]=o
    W.columns=[nm[c] for c in W]
    save('nfl_kicker_points',W,dict(title='MOST KICKER POINTS',subtitle='NFL KICKERS SINCE 2000',note='REGULAR SEASON POINTS, THROUGH DEC 26, 2026',end_line='WHO IS THE BEST KICKER EVER?',label_mode='cumulative',
         source='nflverse weekly player stats (FG x3 + extra points, plus the rare kicker TD or 2-pt), 2000 through Dec 26 2026; checked against Pro Football Reference career points (Gould 1,961, Crosby 1,939, Janikowski 1,913, Prater 1,908, Folk 1,882, Gostkowski 1,875, Tucker 1,800, Bryant 1,758, Feely 1,451 all exact; Vinatieri 2,204 since 2000 = StatMuse season by season), StatMuse Akers 1,169 (2000-09) and 933 (2002-09), Gostkowski 1,262 (2010-19)'),L)
    print(W.iloc[-1].sort_values().tail(12))
    for y in (2006.,2012.,2019.): print(y, W[W.index<=y].iloc[-1].nlargest(5).to_dict())
if part in('china','all'):
    # richest Chinese citizens: Forbes real-time via komed3/rtb-api. The country filter file misses profiles Forbes retired, so every profile
    # with citizenship cn is used. Renamed profiles are joined (old id -> new id); reversed-name duplicates (Huateng Ma / Ma Huateng) are joined by rich()
    import glob
    src=open('stats/data/build_trip.py').read(); exec(src[src.index("Rr='/tmp/st/rtb"):src.index("if part in('money','all')")])
    PROV='Anhui Beijing Chongqing Fujian Gansu Guangdong Guangxi Guizhou Hainan Hebei Heilongjiang Henan Hubei Hunan Jiangsu Jiangxi Jilin Liaoning Mongolia Ningxia Qinghai Shaanxi Shandong Shanghai Shanxi Sichuan Tianjin Tibet Xinjiang Yunnan Zhejiang'.split()
    cn=[]
    for f in glob.glob(Rr+'*/info'):
        try: i=json.load(open(f))
        except Exception: continue
        r=i.get('residence') or {}
        # Chinese citizens, plus people Forbes lists as living in mainland China (Robin Zeng of CATL and Xu Hang are Hong Kong citizens in Ningde
        # and Shenzhen; Li Xiting is Singaporean in Shenzhen), like the Forbes China Rich List which counts mainland fortunes
        main=r.get('country')=='cn' or any(p in str(r.get('state','')) for p in PROV)
        if (i.get('citizenship')=='cn' or main) and os.path.exists(f[:-4]+'history'): cn.append(f.split('/')[-2])
    REN={'colin-huang':['colin-zheng-huang'],'william-ding':['william-lei-ding'],'eric-li':['li-shufu'],'richard-liu-1':['richard-qiangdong-liu']}
    M=rich('richest_china',sorted(set(cn)-{b for v in REN.values() for b in v}),dict(title='RICHEST IN CHINA',subtitle='SINCE 2020',note='NET WORTH, CHINESE CITIZENS AND MAINLAND RESIDENTS',end_line="WHO WILL BE CHINA'S RICHEST NEXT?",
      source='Forbes real-time billionaires (citizenship China, or residence in mainland China) via komed3/rtb-api, Jan 2020 to Dec 27 2026; checked against Forbes China Rich List 2026 (Oct 16 2026: Zhang Yiming 84.0, Zhong Shanshan 60.2, Liang Wenfeng 46.0, Chen Jianhua 25.2 No. 10)'),merge=REN)
    for y in (2020.5,2021.5,2023.2,2025.2,2026.2,2026.8): print(y, M[M.index<=y].iloc[-1].nlargest(10).round(1).to_dict())
if part in('popadd','all'):
    # people added since 1960: population in each year minus population in 1960, World Bank (datasets/population), countries only (iso codes that
    # OWID treats as countries, no regions or income groups), 1960 to 2025. Second source: UN World Population Prospects via OWID co2-data population column
    p=pd.read_csv('/tmp/st/pop.csv'); p.columns=['c','k','y','v']
    o=pd.read_csv('/tmp/st/co2.csv',usecols=['country','year','iso_code','population']); o=o[o.iso_code.notna()&~o.iso_code.str.startswith('OWID')]
    q=p[p.k.isin(set(o.iso_code))].pivot(index='y',columns='k',values='v'); q=(q-q.loc[1960])/1e6; q=q.loc[1961:]; q.index=q.index.astype(float)
    q=q[list(ever(q))]; print('gaps',q.isna().sum()[lambda s:s>0].to_dict())
    NM=dict(CHN='China',IND='India',IDN='Indonesia',BRA='Brazil',USA='United States',PAK='Pakistan',BGD='Bangladesh',MEX='Mexico',NGA='Nigeria',JPN='Japan',PHL='Philippines',ETH='Ethiopia',EGY='Egypt',COD='DR Congo',VNM='Vietnam',IRN='Iran',TUR='Turkey',RUS='Russia',THA='Thailand',DEU='Germany')
    print('names missing',[c for c in q if c not in NM]); q.columns=[NM[c] for c in q]
    FC.update({'Pakistan':'pk','Bangladesh':'bd','Nigeria':'ng','Philippines':'ph','Ethiopia':'et','Egypt':'eg','DR Congo':'cd','Vietnam':'vn','Iran':'ir','Turkey':'tr','Russia':'ru','Thailand':'th','Germany':'de'})
    HUE.update({'pk':'1E6A42','bd':'1E7A4A','ng':'1E8A52','ph':'2F4FA8','et':'2F8F3A','eg':'B0203F','cd':'2F7FC0','vn':'C8102E','tr':'C8102E','th':'2F3F8F'})
    save('population_added',q.round(1),dict(title='MOST PEOPLE ADDED',subtitle='BY COUNTRY SINCE 1960',note='MILLIONS OF PEOPLE ADDED SINCE 1960',end_line='WHO ADDS THE MOST NEXT?',suffix='M',
         source='World Bank population (datasets/population on GitHub), each year minus 1960, 1960 to 2025; checked against UN World Population Prospects (OWID co2-data population): same top 10 order in 1980, 2000, 2010, 2020 and 2024; China and USA a little higher in the UN numbers'),look(q.columns,1961.))
    print(q.iloc[-1].sort_values().tail(12))
# REJECTED Dec 27:
# - richest_under_40 (Forbes real-time via rtb-api): 244 profiles have no birth date, including Jack Clark (37 per Forbes Italia, Sep 2026, ~$37.6B,
#   would be in the final top 10), and Greg Brockman ($25.5B) has a history but no profile info at all. Ages cannot be checked cleanly for everyone.
# - hot100_top10_weeks (lead artist): no second source counts weeks in the top 10 by lead artist. Billboard only reports all-credit totals
#   (Drake's 400th top 10 week, June 2025, matches utdata all-credit song-weeks on the chart dated Jun 7 2025), not enough for a final top 10.
