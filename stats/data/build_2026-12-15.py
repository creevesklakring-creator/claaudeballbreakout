import pandas as pd,json,numpy as np,os,cairosvg
S='/tmp/claude-0/st/'
def save(name,df,cfg,looks=None):
    df=df[df.iloc[-1].fillna(0).sort_values(ascending=False,kind='stable').index]; df.index.name='period'; df.to_csv(f'stats/data/{name}.csv')
    cfg['csv']=f'stats/data/{name}.csv'
    if looks: cfg['looks']={k:v for k,v in looks.items() if k in df.columns}
    json.dump(cfg,open(f'stats/configs/{name}.json','w'),indent=1); print(name,df.shape,df.index[0],df.index[-1])
def ever(df,n=10): return set().union(*[set(r.dropna().nlargest(n).index) for _,r in df.iterrows()])
# 1 wealth
D=pd.read_pickle(S+'wealth.pkl'); nm=json.load(open(S+'wn.json')); D['sergey-brin']=D['sergey-brin'].fillna(D['sergey-jr-brin']); D=D.drop(columns='sergey-jr-brin')
D=D[D.index>='2020-01-01'].interpolate(limit_area='inside',limit=80); M=D.groupby(D.index.to_period('M')).last(); M.index=[p.year+(p.month-.5)/12 for p in M.index]
M=M/1000; M.index=[2020.0]+list(M.index[1:]); M=M.rename(index={M.index[-1]:2026.95}); M.loc[2026.95,[c for c in M if pd.isna(D[c].iloc[-1])]]=0
M=M[list(ever(M))]; M.columns=[nm[c].replace(' & family','').replace(' Helu','').replace('Francoise','Françoise') for c in M]
save('richest_people',M.round(3),dict(title='RICHEST PEOPLE',subtitle='SINCE 2020',note='NET WORTH, FORBES REAL-TIME ESTIMATES',end_line='WILL ELON HIT $1 TRILLION?',prefix='$',suffix='B',source='Forbes real-time billionaires via komed3/rtb-api, Jan 2020 to Dec 12 2026; final order checked on forbes.com Dec 15 2026'))
# 2 girl names
N=pd.read_csv('/mnt/user-data/uploads/Downloads/ssa_names_dec15.csv')
for sx,nme,t in(('F','girl_names','TOP GIRL NAMES'),('M','boy_names','TOP BOY NAMES')):
    q=N[N.sex==sx].drop(columns='sex').set_index('name').T; q.index=q.index.astype(int).astype(float); q=q[q.index>=1950]; q=q[list(ever(q))]
    save(nme,q,dict(title=t,subtitle='SINCE 1950',note='U.S. BABIES GIVEN EACH NAME THAT YEAR',end_line='IS YOUR NAME ON HERE?',source='Social Security Administration national names file (names.zip), births 1950 to 2025'))
# 3 rushing TDs
A=pd.read_pickle(S+'rtd.pkl'); A['rushing_tds']=A.rushing_tds.fillna(0); A['p']=A.season+A.week/np.where(A.season>=2021,18,17); A=A[~((A.season<2021)&(A.week>17))]; A['p']=A.p.round(4)
W=A.pivot_table(index='p',columns='player_id',values='rushing_tds',aggfunc='sum').fillna(0).cumsum(); nmz=A.drop_duplicates('player_id',keep='last').set_index('player_id').player_display_name
E=ever(W); W=W[list(E)]; z=pd.DataFrame(0,index=[2000.0],columns=W.columns); W=pd.concat([z,W]).astype(int)
C=json.load(open('stats/configs/nfl_passing_tds.json')); col={}
for l in C['looks'].values():
    for e in l:
        if e[2]: col[e[2]]=e[1]
L={}
for p in E:
    g=A[(A.player_id==p)].sort_values('p'); prev=None; o=[]
    for t,v in zip(g.team,g.p):
        if t!=prev: f=f"library/nfl/logos/{'lar' if t=='LA' else t.lower()}.png"; o.append([float(v),col[f],f]); prev=t
    L[nmz[p]]=o
assert nmz[list(E)].is_unique; W.columns=[nmz[c] for c in W]
save('nfl_rushing_tds',W,dict(title='MOST RUSHING TDs',subtitle='SINCE 2000',note='REGULAR SEASON ONLY, THROUGH WEEK 14',end_line='WILL HENRY PASS LT?',label_mode='cumulative',source='nflverse weekly player stats, 2000 to 2026 Week 14; checked against career totals on Wikipedia'),L)
# flags
os.makedirs('library/flags_png',exist_ok=True)
def flag(c):
    f=f'library/flags_png/{c}.png'
    if not os.path.exists(f): cairosvg.svg2png(url=f'library/flags/{c}.svg',write_to=f,output_width=160)
    return f
FC=dict(zip('United States,China,India,Japan,Germany,Brazil,Spain,Australia,Italy,South Korea,France,United Kingdom,Czechia,Mexico,Turkey,Vietnam,Netherlands,Canada,Belgium,Portugal,Switzerland,Indonesia,Pakistan,Bangladesh,Nigeria,Russia,Ukraine,Ethiopia,Greece,Austria,Luxembourg'.split(','),'us cn in jp de br es au it kr fr gb cz mx tr vn nl ca be pt ch id pk bd ng ru ua et gr at lu'.split()))
HUE={'us':'2648B0','cn':'C8102E','in':'E0700F','jp':'B0203F','de':'8A6A10','br':'2F8F3A','es':'C8541A','au':'1F3F8F','it':'2F7050','kr':'3F6FC0','fr':'2F5FC0','gb':'5F35A0','id':'B01010','pk':'1E6A42','bd':'0A6A50','ng':'1E8A52','ru':'4B62B0','mx':'007C58','vn':'D01C33'}
look=lambda cs,s:{c:[[s,HUE.get(FC[c],'7C858C'),flag(FC[c])]] for c in cs}
# 4 population
P=pd.read_csv(S+'pop.csv').rename(columns={'Country Name':'c','Country Code':'k'}); iso={x.upper() for x in []}
e=pd.read_csv(S+'en.csv',usecols=['country','iso_code']).drop_duplicates(); real=set(e[e.iso_code.notna()&~e.iso_code.astype(str).str.startswith('OWID')].iso_code)
q=P[P.k.isin(real)].pivot(index='Year',columns='c',values='Value').rename(columns={'Russian Federation':'Russia'})/1e6; q.index=q.index.astype(float); q=q[list(ever(q))]
save('population',q.round(3),dict(title='MOST PEOPLE',subtitle='BY COUNTRY SINCE 1960',note='POPULATION, WORLD BANK DATA',end_line='WHO MAKES THE TOP 10 NEXT?',suffix='M',source='World Bank population via datasets/population, 1960 to 2025'),look(q.columns,1960.))
# 5 solar
e=pd.read_csv(S+'en.csv'); e=e[e.iso_code.notna()&~e.iso_code.astype(str).str.startswith('OWID')]; s=e.pivot(index='year',columns='country',values='solar_electricity').loc[2008:2025]; s.index=s.index.astype(float); s=s[list(ever(s))]; print(s.isna().sum().sum(),list(s.columns))
save('solar_power',s,dict(title='MOST SOLAR POWER',subtitle='BY COUNTRY SINCE 2008',note='TERAWATT-HOURS MADE PER YEAR',end_line='CAN ANYONE CATCH CHINA?',decimals=1,source='Our World in Data energy dataset (Ember, Energy Institute), 2008 to 2025; 2025 checked against Ember table'),look(s.columns,2008.))
