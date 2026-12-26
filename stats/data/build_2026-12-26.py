# builds the Dec 26 Beastly Stats (written Dec 26 morning). Data in /tmp/st:
#   games.csv (raw.githubusercontent.com/nflverse/nfldata/master/data/games.csv, through Dec 25 2026)
#   pbp/pbp_YYYY.csv.gz (github.com/nflverse/nflverse-data/releases/download/pbp/play_by_play_YYYY.csv.gz)
#   stats_player_week_YYYY.csv (nflverse-data releases, stats_player), hot.csv (utdata hot-100-current.csv), rtb (komed3/rtb-api shallow clone)
import os,sys; os.chdir('/home/claude/claaudeballbreakout')
src=open('stats/data/build_2026-12-23.py').read(); exec(src[:src.index("part=sys.argv")])
part=sys.argv[1] if len(sys.argv)>1 else 'all'
if part in('qb','all'):
    # Starting QB wins. games.csv home_qb/away_qb alone is wrong in some games (week-17 rest games, e.g. Manning 168 vs official 170,
    # and a block of 2024 games: Daniels, Richardson, Young). So the starter = the passer on the team's FIRST dropback of the game (nflverse
    # play by play), if he is a QB; otherwise (trick plays, missing pbp) the games.csv QB. That gives Manning 170, Rivers 134 = official.
    src=open('stats/data/build_2026-12-20.py').read(); exec(src[src.index("LG=lambda"):src.index("# 1 points scored")])
    if not os.path.exists('/tmp/st/firstqb.csv'):
        out=[]
        for y in range(2000,2027):
            d=pd.read_csv(f'/tmp/st/pbp/pbp_{y}.csv.gz',usecols=['game_id','play_id','posteam','qb_dropback','passer_player_id','passer_player_name'],low_memory=False)
            out.append(d[(d.qb_dropback==1)&d.passer_player_id.notna()].sort_values(['game_id','play_id']).drop_duplicates(['game_id','posteam']))
        pd.concat(out).to_csv('/tmp/st/firstqb.csv',index=False)
    F=pd.read_csv('/tmp/st/firstqb.csv'); F['posteam']=F.posteam.replace(fx)
    P=pd.concat([pd.read_csv(f'/tmp/st/stats_player_week_{y}.csv',usecols=['player_id','player_display_name','position']) for y in range(2000,2027)]).drop_duplicates('player_id',keep='last').set_index('player_id')
    R=G[G.game_type=='REG'].copy(); R['p']=(R.season+R.week/np.where(R.season>=2021,18,17)).round(4); last=R.gameday.max(); print('last',last)
    rows=[]
    for s,o in (('home','away'),('away','home')):
        x=R[['game_id','p',s+'_team',s+'_score',o+'_score',s+'_qb_id',s+'_qb_name']].copy(); x.columns=['game_id','p','team','pf','pa','qid','qname']; rows.append(x)
    X=pd.concat(rows).merge(F.rename(columns={'posteam':'team'})[['game_id','team','passer_player_id']],on=['game_id','team'],how='left')
    ok=X.passer_player_id.notna()&(X.passer_player_id.map(P.position)=='QB')
    X['sid']=X.passer_player_id.where(ok,X.qid); X['name']=X.sid.map(P.player_display_name).fillna(X.qname)
    print('starter changed vs games.csv:',(X.sid!=X.qid).sum(),'of',len(X))
    W=X[X.pf>X.pa]
    Q=W.assign(v=1).pivot_table(index='p',columns='sid',values='v',aggfunc='sum').fillna(0).cumsum(); Q=Q[Q.index>=2003.0]; E=list(ever(Q)); Q=Q[E].astype(int)
    nm=X.drop_duplicates('sid',keep='last').set_index('sid').name; assert nm[E].is_unique
    L={}
    for q in E:
        g=X[X.sid==q].sort_values('p'); prev=None; o=[]
        for t,v in zip(g.team,g.p):
            if t!=prev: f=LG(t); assert os.path.exists(f),f; o.append([max(float(v),2003.0) if not o else float(v),col.get(f,'7C858C'),f]); prev=t
        L[nm[q]]=o
    Q.columns=[nm[c] for c in Q]
    save('nfl_qb_wins',Q,dict(title='MOST QB WINS',subtitle='STARTING QBs SINCE 2000',note='REGULAR SEASON WINS AS THE STARTER, THROUGH DEC 25, 2026',end_line='WILL ANYONE EVER CATCH BRADY?',label_mode='cumulative',source='nflverse play by play (QB on the first dropback) and game results, 2000 through Dec 25 2026; checked against official starter records (Brady 251, Brees 172, Manning 170 since 2000, Roethlisberger 165, Rivers 134)'),L)
    print(Q.iloc[-1].sort_values().tail(14))
    for y in (2010.,2015.,2020.):
        r=Q[Q.index<=y+1].iloc[-1]; print(y,r.sort_values().tail(6).to_dict())
if part in('media','all'):
    # richest in media and entertainment: Forbes real-time (komed3/rtb-api), industry tag media-entertainment, net worth in $B, through Dec 26 2026
    Rr='/tmp/st/rtb/api/profile/'; ids=json.load(open('/tmp/st/rtb/api/filter/industry/media-entertainment'))+['dmitry-bukhman-1']; D={}; N={}
    for u in dict.fromkeys(ids):
        try: N[u]=json.load(open(Rr+u+'/info')); D[u]=pd.Series({pd.Timestamp(l.split()[0]):float(l.split()[2])/1000 for l in open(Rr+u+'/history') if l.strip()})
        except Exception as e: print('skip',u,e)
    D=pd.DataFrame(D).sort_index()
    D['dmitri-bukhman']=D['dmitri-bukhman'].fillna(D.pop('dmitry-bukhman-1'))   # Forbes moved Dmitri Bukhman (Playrix) to a new profile in Mar 2022: same person
    # Forbes split "David Thomson & family" (Thomson Reuters) on Mar 7 2025 into six heirs' profiles (first values Apr 2 2025).
    # Continue the same family fortune as the sum of those six (like the Aldi Nord split on Dec 24); the gap Mar 7 to Apr 1 is drawn as a straight line.
    TH=['david-thomson','peter-thomson','taylor-thomson','sherry-brydson','gaye-farncombe','linda-campbell']
    for u in TH[3:]:
        if u not in D: N[u]=json.load(open(Rr+u+'/info')); D[u]=pd.Series({pd.Timestamp(l.split()[0]):float(l.split()[2])/1000 for l in open(Rr+u+'/history') if l.strip()})
    D=D.sort_index(); fam=D['david-thomson'].where(D.index<'2025-03-07'); H=D[TH].ffill(limit=5); heirs=H[H.index>='2025-04-02'].sum(axis=1,min_count=6).reindex(D.index)
    D['thomson-family']=fam.fillna(heirs).where(lambda x:(x.index<'2025-03-07')|(x.index>='2025-04-02')); D=D.drop(columns=TH); N['thomson-family']={'name':'Thomson Family'}
    D=D[D.index>='2020-01-01']
    end={u:D[u].last_valid_index() for u in D}
    D=D.interpolate(limit_area='inside',limit=80)
    M=D.groupby(D.index.to_period('M')).last(); M.index=[2020.0]+[p.year+(p.month-.5)/12 for p in M.index][1:-1]+[2026.97]
    # deceased (Forbes marks them; their fortune leaves the list): bar goes to 0 the month after the last Forbes value, so no stale bar stays on the chart
    for u in D:
        if N[u].get('deceased') and end[u]<pd.Timestamp('2026-12-01'):
            k=[i for i,p in zip(M.index,D.groupby(D.index.to_period('M')).last().index) if p.to_timestamp()>end[u]]
            if k: M.loc[k[0],u]=0.0; M.loc[M.index>k[0],u]=np.nan; print('deceased',u,end[u].date())
    M=M[list(ever(M))]
    stale=[(u,end[u].date()) for u in M if end[u]<pd.Timestamp('2026-12-20') and not N[u].get('deceased')]; print('STALE',stale)
    print({c:(N[c]['name'],D[c].first_valid_index().date(),end[c].date()) for c in M})
    M.columns=[N[c]['name'].replace(' & family','') for c in M]
    save('richest_media',M.round(3),dict(title='RICHEST IN MEDIA',subtitle='MEDIA AND ENTERTAINMENT SINCE 2020',note='NET WORTH, FORBES MEDIA AND ENTERTAINMENT ONLY',end_line='WHO GOT RICHEST FROM ENTERTAINMENT?',prefix='$',suffix='B',source='Forbes real-time billionaires (industry: media and entertainment) via komed3/rtb-api, Jan 2020 to Dec 26 2026'))
    print(M.iloc[-1].sort_values().tail(12).round(1)); print(M.iloc[0].sort_values().tail(10).round(1))
    for y in (2021.0,2023.0,2025.0): print(y, M[M.index<=y+.1].iloc[-1].nlargest(6).round(1).to_dict())
if part in('scrimmage','all'):
    # scrimmage TDs = rushing TDs + receiving TDs, regular season, nflverse weekly player stats (stats_player_week_YYYY.csv), 2000 to 2026 Week 16 so far
    src=open('stats/data/build_2026-12-20.py').read(); exec(src[src.index("LG=lambda"):src.index("TN=dict")])
    A=pd.concat([pd.read_csv(f'/tmp/st/stats_player_week_{y}.csv',usecols=['player_id','player_display_name','season','week','season_type','team','rushing_tds','receiving_tds']) for y in range(2000,2027)])
    A=A[A.season_type=='REG']; A=A[~((A.season<2021)&(A.week>17))]; A['td']=A.rushing_tds.fillna(0)+A.receiving_tds.fillna(0); A['p']=(A.season+A.week/np.where(A.season>=2021,18,17)).round(4)
    W=A.pivot_table(index='p',columns='player_id',values='td',aggfunc='sum').fillna(0).cumsum(); W=W[W.index>=2002.0]; E=list(ever(W)); W=W[E].astype(int)
    nm=A.drop_duplicates('player_id',keep='last').set_index('player_id').player_display_name; assert nm[E].is_unique
    L={}
    for q in E:
        g=A[A.player_id==q].sort_values('p'); prev=None; o=[]
        for t,v in zip(g.team,g.p):
            if t!=prev: f=LG(t); assert os.path.exists(f),f; o.append([float(v),col.get(f,'7C858C'),f]); prev=t
        L[nm[q]]=o
    W.columns=[nm[c] for c in W]
    save('nfl_scrimmage_tds',W,dict(title='MOST TOUCHDOWNS',subtitle='RUSHING + RECEIVING SINCE 2000',note='REGULAR SEASON SCRIMMAGE TDs, THROUGH DEC 25, 2026',end_line='WHO SCORED THE MOST THIS CENTURY?',label_mode='cumulative',source='nflverse weekly player stats (rushing + receiving TDs), 2000 through Dec 25 2026; checked against career totals (Tomlinson 162, Peterson 126, Alexander 112, Fitzgerald 121, Gates 116, Moss 156 minus 28 before 2000)'),L)
    print(W.iloc[-1].sort_values().tail(12))
    for y in (2006.,2012.,2019.): print(y, W[W.index<=y].iloc[-1].nlargest(5).to_dict())
if part in('gdppc','all'):
    # GDP per person = World Bank GDP (current US$, datasets/gdp) / World Bank population (datasets/population), sovereign countries only, 1990 to 2024
    # (ends 2024: Liechtenstein has no 2025 GDP yet). Territories (Bermuda, Cayman, Isle of Man, Macao, Hong Kong...) and regions left out.
    g=pd.read_csv('/tmp/st/gdp.csv'); p=pd.read_csv('/tmp/st/pop.csv'); g.columns=p.columns=['c','k','y','v']
    m=g.merge(p,on=['c','k','y'],suffixes=('g','p')); m['pc']=m.vg/m.vp/1000
    NAMES=dict(MCO='Monaco',LIE='Liechtenstein',LUX='Luxembourg',IRL='Ireland',CHE='Switzerland',SGP='Singapore',NOR='Norway',USA='United States',ISL='Iceland',QAT='Qatar',DNK='Denmark',
               NLD='Netherlands',AUS='Australia',AUT='Austria',SWE='Sweden',FIN='Finland',DEU='Germany',CAN='Canada',JPN='Japan',ARE='United Arab Emirates',BEL='Belgium',FRA='France',GBR='United Kingdom',SMR='San Marino',AND='Andorra',ISR='Israel',BRN='Brunei',KWT='Kuwait',NZL='New Zealand',ITA='Italy')
    q=m[(m.y>=1990)&(m.y<=2024)&m.k.isin(NAMES)].pivot(index='y',columns='k',values='pc'); q.index=q.index.astype(float)
    # check: no country outside NAMES (other than territories/regions) would ever make the top 12
    TERR='BMU CYM CHI FRO IMN MAC HKG GRL PRI VIR ABW CUW SXM TCA GIB NCL PYF GUM MNP ASM VGB MAF NAC'.split()
    a=m[(m.y>=1990)&(m.y<=2024)&~m.k.isin(TERR)].pivot(index='y',columns='k',values='pc'); print('outside list:',set(ever(a,12))-set(NAMES))
    q=q[list(ever(q))]; print('gaps',q.isna().sum()[lambda s:s>0].to_dict())
    q.columns=[NAMES[c] for c in q]
    FC.update({'Monaco':'mc','Liechtenstein':'li','Luxembourg':'lu','Ireland':'ie','Iceland':'is','Qatar':'qa','Denmark':'dk','Norway':'no','Netherlands':'nl','Austria':'at','Finland':'fi','Belgium':'be','San Marino':'sm','Brunei':'bn','United Arab Emirates':'ae'})
    HUE.update({'mc':'C8102E','li':'2F4FA8','lu':'2FA0D8','ie':'1E8A52','is':'2F5FC0','qa':'8A1538','dk':'B0203F','no':'A0202F','nl':'E0700F','at':'C8541A','fi':'3F6FC0','sg':'D01C33','se':'1F6FB0','ae':'2F7050','be':'B88A10','sm':'5FA0D0','bn':'B8A010'})
    save('gdp_per_person',q.round(2),dict(title='RICHEST COUNTRIES',subtitle='GDP PER PERSON SINCE 1990',note='THOUSANDS OF U.S. DOLLARS PER PERSON, COUNTRIES ONLY (NO TERRITORIES)',end_line='IS YOUR COUNTRY ON HERE?',prefix='$',suffix='K',source='World Bank GDP (current US$) via datasets/gdp divided by World Bank population via datasets/population, 1990 to 2024; checked against IMF World Economic Outlook 2025 (Destatis table)'),look(q.columns,1990.))
    print(q.iloc[-1].sort_values().tail(12).round(1)); print(q.loc[[1990.,2000.,2010.]].T.round(1).sort_values(2000.).tail(10))
