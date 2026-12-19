# builds the Dec 19 five (written Dec 18)
import os; os.chdir('/home/claude/claaudeballbreakout')
src=open('stats/data/build_2026-12-16.py').read(); exec(src.split("A=pd.read_pickle")[0]); i=src.index('FC=dict('); exec(src[i:src.index("d=pd.read_csv('/tmp/st/owid-co2")])
LG=lambda t:f"library/nfl/logos/{'lar' if t in('LA','STL') else 'lac' if t=='SD' else 'lv' if t=='OAK' else t.lower()}.png"
col={}
for n in ('nfl_passing_tds','nfl_rushing_tds','nfl_receiving_tds','nfl_interceptions'):
    for l in json.load(open(f'stats/configs/{n}.json'))['looks'].values():
        for e in l:
            if e[2]: col[e[2]]=e[1]
cols=['player_id','player_display_name','position','season','week','season_type','team','receptions','def_sacks']
A=pd.concat([pd.read_csv(f'/tmp/st/stats_player_week_{y}.csv',usecols=lambda c:c in cols) for y in range(2000,2027)])
A=A[A.season_type=='REG']; A=A[~((A.season<2021)&(A.week>17))]; A=A[~((A.season==2026)&(A.week>14))]; A['p']=(A.season+A.week/np.where(A.season>=2021,18,17)).round(4)
def race(c,name,cfg,dec=0):
    B=A[A[c].fillna(0)!=0]
    W=B.pivot_table(index='p',columns='player_id',values=c,aggfunc='sum').fillna(0).cumsum(); nm=B.drop_duplicates('player_id',keep='last').set_index('player_id').player_display_name
    W=W[W.index>=2001.0]; E=ever(W); W=W[list(E)]; W=W.round(1) if dec else W.astype(int); L={}
    for p in E:
        g=B[B.player_id==p].sort_values('p'); prev=None; o=[]
        for t,v in zip(g.team,g.p):
            if t!=prev: f=LG(t); assert os.path.exists(f),f; o.append([float(v),col.get(f,'7C858C'),f]); prev=t
        L[nm[p]]=o
    assert nm[list(E)].is_unique; W.columns=[nm[x] for x in W]
    save(name,W,dict(cfg,subtitle='SINCE 2000',note='REGULAR SEASON ONLY, THROUGH WEEK 14',label_mode='cumulative',decimals=dec,source='nflverse weekly player stats, 2000 to 2026 Week 14; checked against career totals'),L)
    print(W.iloc[-1].sort_values().tail(12))
race('receptions','nfl_receptions',dict(title='MOST RECEPTIONS',end_line='WHO CATCHES LARRY FITZGERALD?'))
# sacks rejected Dec 18: nflverse half sacks do not match official totals (Ware 139 vs 138.5, Suggs 138 vs 139)
# world: oil and nuclear (Our World in Data energy data)
d=pd.read_csv('/tmp/st/en.csv',usecols=['country','year','iso_code','oil_consumption','coal_consumption']); d=d[d.iso_code.notna()&~d.iso_code.astype(str).str.startswith('OWID')]
for c,name,s,cfg in (('oil_consumption','oil_use',1965,dict(title='MOST OIL USED',subtitle='BY COUNTRY SINCE 1965',note='TERAWATT HOURS OF OIL A YEAR',end_line='WILL CHINA PASS THE U.S.?',source='Our World in Data energy dataset (Energy Institute Statistical Review), 1965 to 2025')),
                     ('coal_consumption','coal_use',1965,dict(title='MOST COAL BURNED',subtitle='BY COUNTRY SINCE 1965',note='TERAWATT HOURS OF COAL A YEAR',end_line='WILL INDIA EVER CATCH CHINA?',source='Our World in Data energy dataset (Energy Institute Statistical Review), 1965 to 2024'))):
    q=d[d.year>=s].pivot(index='year',columns='country',values=c); q.index=q.index.astype(float); q=q.dropna(how='all'); q=q[list(ever(q))]
    print(name,q.index[-1],sorted(q.columns)); print(q.isna().sum()[lambda x:x>0])
    miss=[x for x in q.columns if x not in FC]; print('noflag',miss)
    globals().setdefault('Q',{})[name]=(q,cfg)
FC.update({'Argentina':'ar','Netherlands':'nl','Finland':'fi','Belgium':'be','Vietnam':'vn','Czechia':'cz'})
for name,(q,cfg) in Q.items():
    q=q.where(q>0); q=q[list(ever(q.dropna(how='all',axis=1)))] if True else q
    q=q[[c for c in q if c not in ('Angola','Algeria')]]; q=q[list(ever(q))]
    if name=='oil_use': cfg['note']+=', NO SOVIET UNION DATA'
    if name=='coal_use': cfg['note']+=', NO SOVIET UNION DATA'
    save(name,q.round(1),cfg,look(q.columns,q.index[0]))
    print(q.iloc[-1].sort_values().tail(11).round(0))
# playoff wins by team since 2000
G=pd.read_csv('/tmp/st/games.csv'); G=G[(G.game_type!='REG')&G.season.between(2000,2025)&G.home_score.notna()]
G['w']=np.where(G.home_score>G.away_score,G.home_team,G.away_team); G['w']=G.w.replace({'SD':'LAC','STL':'LA','OAK':'LV'})
G['p']=G.season+1+np.select([G.game_type=='WC',G.game_type=='DIV',G.game_type=='CON'],[0.02,0.04,0.06],0.08)
Q2=G.pivot_table(index='p',columns='w',values='game_id',aggfunc='count').fillna(0).cumsum()
Q2=pd.concat([pd.DataFrame(0,index=[2001.0],columns=Q2.columns),Q2]); Q2=Q2[list(ever(Q2))].astype(int)
TN=dict(ARI='Cardinals',ATL='Falcons',BAL='Ravens',BUF='Bills',CAR='Panthers',CHI='Bears',CIN='Bengals',CLE='Browns',DAL='Cowboys',DEN='Broncos',DET='Lions',GB='Packers',HOU='Texans',IND='Colts',JAX='Jaguars',KC='Chiefs',LA='Rams',LAC='Chargers',LV='Raiders',MIA='Dolphins',MIN='Vikings',NE='Patriots',NO='Saints',NYG='Giants',NYJ='Jets',PHI='Eagles',PIT='Steelers',SEA='Seahawks',SF='49ers',TB='Buccaneers',TEN='Titans',WAS='Commanders')
Lk={TN[t]:[[2001.,col.get(LG(t),'7C858C'),LG(t)]] for t in Q2}; Q2.columns=[TN[t] for t in Q2]
save('nfl_playoff_wins',Q2,dict(title='MOST PLAYOFF WINS',subtitle='BY TEAM SINCE 2000',note='NFL PLAYOFF GAMES WON, 2000 TO 2025 SEASONS',end_line='WILL ANYONE CATCH THE PATRIOTS?',label_mode='cumulative',source='nflverse game results, playoffs of the 2000 to 2025 seasons; checked against team playoff records'),Lk)
print(Q2.iloc[-1].sort_values().tail(12))
# field goals made since 2000
A2=pd.concat([pd.read_csv(f'/tmp/st/stats_player_week_{y}.csv',usecols=lambda c:c in cols+['fg_made']) for y in range(2000,2027)])
A2=A2[A2.season_type=='REG']; A2=A2[~((A2.season<2021)&(A2.week>17))]; A2=A2[~((A2.season==2026)&(A2.week>14))]; A2['p']=(A2.season+A2.week/np.where(A2.season>=2021,18,17)).round(4)
A=A2; race('fg_made','nfl_field_goals',dict(title='MOST FIELD GOALS',end_line='WHO IS THE BEST KICKER EVER?'))
