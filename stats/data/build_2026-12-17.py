import os; os.chdir('/home/claude/claaudeballbreakout')
src=open('stats/data/build_2026-12-16.py').read(); exec(src.split("A=pd.read_pickle")[0]); i=src.index('FC=dict('); exec(src[i:src.index("d=pd.read_csv('/tmp/st/owid-co2")])
LG=lambda t:f"library/nfl/logos/{'lar' if t in('LA','STL') else 'lac' if t=='SD' else 'lv' if t=='OAK' else t.lower()}.png"
col={}
for n in ('nfl_passing_tds','nfl_rushing_tds','nfl_receiving_tds'):
    for l in json.load(open(f'stats/configs/{n}.json'))['looks'].values():
        for e in l:
            if e[2]: col[e[2]]=e[1]
# 1 QB rushing TDs
A=pd.concat([pd.read_csv(f'/tmp/st/stats_player_week_{y}.csv',usecols=['player_id','player_display_name','position','season','week','season_type','team','rushing_tds']) for y in range(2000,2027)])
A=A[(A.season_type=='REG')&(A.position=='QB')]; A=A[~((A.season<2021)&(A.week>17))]; print('max wk',A[A.season==2026].week.max()); A=A[~((A.season==2026)&(A.week>14))]; A['p']=(A.season+A.week/np.where(A.season>=2021,18,17)).round(4)
W=A.pivot_table(index='p',columns='player_id',values='rushing_tds',aggfunc='sum').fillna(0).cumsum(); nm=A.drop_duplicates('player_id',keep='last').set_index('player_id').player_display_name
W=W[W.index>=2001.0]; E=ever(W); W=W[list(E)].astype(int); L={}
for p in E:
    g=A[A.player_id==p].sort_values('p'); prev=None; o=[]
    for t,v in zip(g.team,g.p):
        if t!=prev: f=LG(t); assert os.path.exists(f),f; o.append([float(v),col[f],f]); prev=t
    L[nm[p]]=o
assert nm[list(E)].is_unique,nm[list(E)].value_counts().head(); W.columns=[nm[x] for x in W]
save('nfl_qb_rushing_tds',W,dict(title='MOST RUSHING TDs',subtitle='BY A QUARTERBACK SINCE 2000',note='REGULAR SEASON ONLY, THROUGH WEEK 14',end_line='WILL ANYONE CATCH JOSH ALLEN?',label_mode='cumulative',source='nflverse weekly player stats, 2000 to 2026 Week 14, position QB; checked against career totals on Wikipedia'),L)
print(W.loc[[x for x in W.index if x in (2005.0,2010.0,2015.0,2020.0)]].T.sort_values(2015.0).tail(12))
# 2 NFL wins by team
G=pd.read_csv('/tmp/st/games.csv'); G=G[(G.game_type=='REG')&G.season.between(2000,2026)&G.home_score.notna()&G.away_score.notna()]; G=G[~((G.season==2026)&(G.week>14))]
G['w']=np.where(G.home_score>G.away_score,G.home_team,np.where(G.away_score>G.home_score,G.away_team,None)); fx={'SD':'LAC','STL':'LA','OAK':'LV'}; G['w']=G.w.replace(fx); G['p']=(G.season+G.week/np.where(G.season>=2021,18,17)).round(4)
Q=G[G.w.notna()].pivot_table(index='p',columns='w',values='game_id',aggfunc='count').fillna(0).cumsum(); Q=Q[Q.index>=2001.0]
TN=dict(ARI='Cardinals',ATL='Falcons',BAL='Ravens',BUF='Bills',CAR='Panthers',CHI='Bears',CIN='Bengals',CLE='Browns',DAL='Cowboys',DEN='Broncos',DET='Lions',GB='Packers',HOU='Texans',IND='Colts',JAX='Jaguars',KC='Chiefs',LA='Rams',LAC='Chargers',LV='Raiders',MIA='Dolphins',MIN='Vikings',NE='Patriots',NO='Saints',NYG='Giants',NYJ='Jets',PHI='Eagles',PIT='Steelers',SEA='Seahawks',SF='49ers',TB='Buccaneers',TEN='Titans',WAS='Commanders')
Q=Q[list(ever(Q))].astype(int); Lk={TN[t]:[[2000.,col.get(LG(t),'7C858C'),LG(t)]] for t in Q}; Q.columns=[TN[t] for t in Q]
save('nfl_team_wins',Q,dict(title='MOST NFL WINS',subtitle='BY TEAM SINCE 2000',note='REGULAR SEASON ONLY, THROUGH WEEK 14',end_line='WHO CATCHES THE PATRIOTS FIRST?',label_mode='cumulative',source='nflverse game results, 2000 to 2026 Week 14'),Lk)
# 3 GDP
P=pd.read_csv('/tmp/st/gdp.csv'); P.columns=['c','k','y','v']; e=pd.read_csv('/tmp/st/en.csv',usecols=['country','iso_code']).drop_duplicates(); real=set(e[e.iso_code.notna()&~e.iso_code.astype(str).str.startswith('OWID')].iso_code)
q=P[P.k.isin(real)].pivot(index='y',columns='c',values='v')/1e12; q=q.rename(columns={'Russian Federation':'Russia','Korea, Rep.':'South Korea','Iran, Islamic Rep.':'Iran','Turkiye':'Turkey','Hong Kong SAR, China':'Hong Kong'}); q.index=q.index.astype(float); q=q[q.index>=1960]; q=q[list(ever(q))]; print(sorted(q.columns),q.isna().sum()[lambda s:s>0])
FC.update({'Argentina':'ar','Netherlands':'nl'})
save('gdp',q.round(4),dict(title='BIGGEST ECONOMIES',subtitle='BY GDP SINCE 1960',note='TRILLIONS OF U.S. DOLLARS, NO SOVIET UNION DATA',end_line='WILL CHINA EVER PASS THE U.S.?',prefix='$',suffix='T',decimals=2,source='World Bank GDP in current U.S. dollars via datasets/gdp, 1960 to 2025. Russia starts in 1988, no Soviet Union data'),look(q.columns,1960.))
print(q.loc[[1960.,1980.,2000.,2020.,2025.]].T.sort_values(2025.).tail(12).round(2))
import json,pandas as pd,os
os.chdir('/home/claude/claaudeballbreakout'); R='/tmp/st/rtb/api/profile/'
D={};N={};miss=[]
for u in json.load(open('/tmp/st/woman.json')):
    try:
        N[u]=json.load(open(R+u+'/info')); D[u]=pd.Series({pd.Timestamp(l.split()[0]):float(l.split()[2])/1000 for l in open(R+u+'/history') if l.strip()})
    except Exception as e: miss.append((u,str(e)[:40]))
print(len(D),miss[:8]); D=pd.DataFrame(D).sort_index(); D=D[D.index>='2020-01-01']; D.to_pickle('/tmp/st/wd.pkl')
print(D.index[0],D.index[-1],len(D)); json.dump({u:[N[u]['name'],N[u].get('gender'),N[u].get('family'),N[u].get('deceased')] for u in D},open('/tmp/st/wn.json','w'))
M=D.groupby(D.index.to_period('M')).last(); E=set().union(*[set(r.dropna().nlargest(10).index) for _,r in M.iterrows()]); print(len(E))
for u in E: print(u,N[u]['name'],N[u].get('gender'),N[u].get('deceased'),D[u].first_valid_index().date(),D[u].last_valid_index().date(),int(D[u].loc[D[u].first_valid_index():D[u].last_valid_index()].isna().sum()))
print(D.iloc[-1].nlargest(14)); print(M.iloc[0].nlargest(12)); print(M.loc['2024-12'].nlargest(11))
import os; os.chdir('/home/claude/claaudeballbreakout')
exec(open('stats/data/build_2026-12-16.py').read().split("A=pd.read_pickle")[0])
D=pd.read_pickle('/tmp/st/wd.pkl'); nm=json.load(open('/tmp/st/wn.json'))
D['mackenzie-scott']=D['mackenzie-scott'].fillna(D['mackenzie-bezos']); D=D.drop(columns='mackenzie-bezos')   # one person, two Forbes profiles
D.loc[D.index<'2024-03-30','elaine-marshall']=np.nan   # Forbes did not list her from July 2021 to March 2024
D=D.interpolate(limit_area='inside',limit=130); M=D.groupby(D.index.to_period('M')).last(); M.index=[2020.0]+[p.year+(p.month-.5)/12 for p in M.index][1:-1]+[2026.96]
M=M[list(ever(M))]; M.columns=[nm[c][0].replace(' & family','').replace('Francoise','Françoise').replace('Charlene de Carvalho-Heineken','Charlene de Carvalho') for c in M]
save('richest_women',M.round(3),dict(title='RICHEST WOMEN',subtitle='SINCE 2020',note='NET WORTH, FORBES REAL-TIME ESTIMATES',end_line='WHO IS NUMBER ONE NEXT?',prefix='$',suffix='B',source='Forbes real-time billionaires via komed3/rtb-api, Jan 2020 to Dec 17 2026; final top 10 order checked on forbes.com Dec 17 2026'))
