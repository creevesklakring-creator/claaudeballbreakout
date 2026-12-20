# builds the Dec 20 Beastly Stats (written Dec 20 morning)
import os; os.chdir('/home/claude/claaudeballbreakout')
src=open('stats/data/build_2026-12-16.py').read(); exec(src.split("A=pd.read_pickle")[0]); i=src.index('FC=dict('); exec(src[i:src.index("d=pd.read_csv('/tmp/st/owid-co2")])
FC.update({'Argentina':'ar','Netherlands':'nl','Finland':'fi','Belgium':'be','Vietnam':'vn','Czechia':'cz','Denmark':'dk','Portugal':'pt','Chile':'cl','Norway':'no','Philippines':'ph','Egypt':'eg','Pakistan':'pk','Malaysia':'my','Greece':'gr'})
LG=lambda t:f"library/nfl/logos/{'lar' if t in('LA','STL') else 'lac' if t=='SD' else 'lv' if t=='OAK' else t.lower()}.png"
col={}
for n in ('nfl_passing_tds','nfl_rushing_tds','nfl_receiving_tds','nfl_interceptions'):
    for l in json.load(open(f'stats/configs/{n}.json'))['looks'].values():
        for e in l:
            if e[2]: col[e[2]]=e[1]
TN=dict(ARI='Cardinals',ATL='Falcons',BAL='Ravens',BUF='Bills',CAR='Panthers',CHI='Bears',CIN='Bengals',CLE='Browns',DAL='Cowboys',DEN='Broncos',DET='Lions',GB='Packers',HOU='Texans',IND='Colts',JAX='Jaguars',KC='Chiefs',LA='Rams',LAC='Chargers',LV='Raiders',MIA='Dolphins',MIN='Vikings',NE='Patriots',NO='Saints',NYG='Giants',NYJ='Jets',PHI='Eagles',PIT='Steelers',SEA='Seahawks',SF='49ers',TB='Buccaneers',TEN='Titans',WAS='Commanders')
fx={'SD':'LAC','STL':'LA','OAK':'LV'}
G=pd.read_csv('/tmp/st/games.csv'); G=G[G.season.between(2000,2026)&G.home_score.notna()]
G['home_team']=G.home_team.replace(fx); G['away_team']=G.away_team.replace(fx)
# 1 points scored, regular season, through 2026 Week 15 games played so far
R=G[(G.game_type=='REG')]; R['p']=(R.season+R.week/np.where(R.season>=2021,18,17)).round(4)
pts=pd.concat([R[['p','home_team','home_score']].set_axis(['p','t','s'],axis=1),R[['p','away_team','away_score']].set_axis(['p','t','s'],axis=1)])
Q=pts.pivot_table(index='p',columns='t',values='s',aggfunc='sum').fillna(0).cumsum(); Q=Q[Q.index>=2001.0]; Q=Q[list(ever(Q))].astype(int)
print('last game',R.gameday.max(), R[R.season==2026].week.max())
Lk={TN[t]:[[2000.,col.get(LG(t),'7C858C'),LG(t)]] for t in Q}; Q.columns=[TN[t] for t in Q]
wk=int(R[R.season==2026].week.max())
save('nfl_team_points',Q,dict(title='MOST POINTS SCORED',subtitle='BY TEAM SINCE 2000',note=f'REGULAR SEASON ONLY, THROUGH WEEK {wk}',end_line='WHO CATCHES THE PATRIOTS?',label_mode='cumulative',source=f'nflverse game results, 2000 to 2026 Week {wk}'),Lk)
print(Q.iloc[-1].sort_values().tail(11))
# 2 playoff appearances by team since 2000 (2000 to 2025 seasons)
P=G[G.game_type!='REG']; ap=pd.concat([P[['season','home_team']].set_axis(['s','t'],axis=1),P[['season','away_team']].set_axis(['s','t'],axis=1)]).drop_duplicates()
ap=ap[ap.s<=2025]; A=ap.assign(v=1).pivot_table(index='s',columns='t',values='v',aggfunc='sum').fillna(0).cumsum(); A.index=(A.index+1.05).astype(float)
A=pd.concat([pd.DataFrame(0,index=[2001.0],columns=A.columns),A]); A=A[list(ever(A))].astype(int)
Lk={TN[t]:[[2001.,col.get(LG(t),'7C858C'),LG(t)]] for t in A}; A.columns=[TN[t] for t in A]
save('nfl_playoff_trips',A,dict(title='MOST PLAYOFF TRIPS',subtitle='BY TEAM SINCE 2000',note='SEASONS WITH A PLAYOFF GAME, 2000 TO 2025',end_line='WHICH TEAM IS NEXT?',label_mode='cumulative',source='nflverse game results, playoffs of the 2000 to 2025 seasons'),Lk)
print(A.iloc[-1].sort_values().tail(12))
# 3 wind and 4 electricity (Our World in Data energy)
d=pd.read_csv('/tmp/st/en.csv',usecols=['country','year','iso_code','wind_electricity','electricity_generation']); d=d[d.iso_code.notna()&~d.iso_code.astype(str).str.startswith('OWID')]
for c,name,s,cfg in (('wind_electricity','wind_power',2000,dict(title='MOST WIND POWER',subtitle='BY COUNTRY SINCE 2000',note='TERAWATT HOURS OF ELECTRICITY A YEAR',end_line='CAN ANYONE CATCH CHINA?',source='Our World in Data energy dataset (Ember and Energy Institute), 2000 to 2025')),
                     ('electricity_generation','electricity',1990,dict(title='MOST ELECTRICITY MADE',subtitle='BY COUNTRY SINCE 1990',note='TERAWATT HOURS A YEAR',end_line='WILL ANYONE CATCH CHINA?',source='Our World in Data energy dataset (Ember and Energy Institute), 1990 to 2025'))):
    q=d[d.year>=s].pivot(index='year',columns='country',values=c); q.index=q.index.astype(float); q=q.where(q>0)
    q=q[list(ever(q))]; print(name,q.index[-1],q.iloc[-1].isna().sum(),q.isna().sum()[lambda x:x>0].to_dict()); miss=[x for x in q if x not in FC]; print('noflag',miss)
    q=q[[x for x in q if x in FC]]
    save(name,q.round(1),cfg,look(q.columns,q.index[0])); print(q.iloc[-1].sort_values().tail(11).round(0))
