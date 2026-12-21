# builds the Dec 21 Beastly Stats (written Dec 21 morning)
import os; os.chdir('/home/claude/claaudeballbreakout')
src=open('stats/data/build_2026-12-20.py').read(); exec(src[:src.index("# 1 points scored")])
R=G[(G.game_type=='REG')].copy(); R['p']=(R.season+R.week/np.where(R.season>=2021,18,17)).round(4)
wk=int(R[R.season==2026].week.max()); print('last game',R.gameday.max(),wk)
hw=R.home_score>R.away_score; aw=R.away_score>R.home_score
def race(kind):
    a=R[hw][['p',f'home_{kind}','home_team']].set_axis(['p','who','t'],axis=1); b=R[aw][['p',f'away_{kind}','away_team']].set_axis(['p','who','t'],axis=1)
    W=pd.concat([a,b]).sort_values('p'); return W
def looks_for(W,names):
    Lk={}
    for nm in names:
        w=W[W.who==nm]; last=None; L=[]
        for p,t in zip(w.p,w.t):
            if t!=last: L.append([float(p),col.get(LG(t),'7C858C'),LG(t)]); last=t
        Lk[nm]=L
    return Lk
# (QB wins dropped: nflverse starting-QB field misses some week-17 rest games, e.g. Manning 168 vs official 170, Rivers 133 vs 134)
# 2 head coach wins, regular season, since 2000
W=race('coach'); C=W.assign(v=1).pivot_table(index='p',columns='who',values='v',aggfunc='sum').fillna(0).cumsum(); C=C[C.index>=2000.5]; C=C[list(ever(C))].astype(int)
Lk=looks_for(W,C.columns); print(C.iloc[-1].sort_values().tail(12))
save('nfl_coach_wins',C,dict(title='MOST COACH WINS',subtitle='HEAD COACHES SINCE 2000',note='REGULAR SEASON ONLY, THROUGH DEC 20, 2026',end_line='CAN ANYONE CATCH ANDY REID?',label_mode='cumulative',source=f'nflverse game results (head coach), 2000 through Dec 20, 2026'),Lk)
# 3 hydro and 4 gas (Our World in Data energy)
d=pd.read_csv('/tmp/st/en.csv',usecols=['country','year','iso_code','hydro_electricity','gas_consumption']); d=d[d.iso_code.notna()&~d.iso_code.astype(str).str.startswith('OWID')]
FC.update({'Venezuela':'ve','United Arab Emirates':'ae','Uzbekistan':'uz'})
for c,name,s,cfg in (('hydro_electricity','hydro_power',1990,dict(title='MOST HYDRO POWER',subtitle='BY COUNTRY SINCE 1990',note='TERAWATT HOURS OF ELECTRICITY A YEAR',end_line='CAN ANYONE CATCH CHINA?',source='Our World in Data energy dataset (Ember and Energy Institute), 1990 to 2024')),
                     ('gas_consumption','gas_use',1990,dict(title='MOST NATURAL GAS USED',subtitle='BY COUNTRY SINCE 1990',note='TERAWATT HOURS OF ENERGY A YEAR',end_line='WILL ANYONE CATCH THE USA?',source='Our World in Data energy dataset (Energy Institute), 1990 to 2024'))):
    q=d[(d.year>=s)&(d.year<=2024)].pivot(index='year',columns='country',values=c); q.index=q.index.astype(float); q=q.where(q>0); q=q[q.notna().any(axis=1)]
    q=q[list(ever(q))]; print(name,q.index[-1],q.isna().sum()[lambda x:x>0].to_dict()); miss=[x for x in q if x not in FC]; print('noflag',miss)
    q=q[[x for x in q if x in FC]]
    save(name,q.round(1),cfg,look(q.columns,q.index[0])); print(q.iloc[-1].sort_values().tail(11).round(0))
