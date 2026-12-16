import pandas as pd,json,numpy as np,os,subprocess,cairosvg
os.chdir('/home/claude/claaudeballbreakout')
def save(name,df,cfg,looks=None):
    df=df[df.iloc[-1].fillna(0).sort_values(ascending=False,kind='stable').index]; df.index.name='period'; df.to_csv(f'stats/data/{name}.csv')
    cfg['csv']=f'stats/data/{name}.csv'
    if looks: cfg['looks']={k:v for k,v in looks.items() if k in df.columns}
    json.dump(cfg,open(f'stats/configs/{name}.json','w'),indent=1); print(name,df.shape,df.index[0],df.index[-1]); print(df.iloc[-1].head(11).to_dict())
def ever(df,n=10): return set().union(*[set(r.dropna().nlargest(n).index) for _,r in df.iterrows()])
A=pd.read_pickle('/tmp/st/all.pkl'); A=A[~((A.season<2021)&(A.week>17))]; A['p']=(A.season+A.week/np.where(A.season>=2021,18,17)).round(4)
C=json.load(open('stats/configs/nfl_passing_tds.json')); R=json.load(open('stats/configs/nfl_rushing_tds.json')); col={}
for c in (C,R):
    for l in c['looks'].values():
        for e in l:
            if e[2]: col[e[2]]=e[1]
for c,name,cfg in (('receiving_tds','nfl_receiving_tds',dict(title='MOST RECEIVING TDs',end_line='WHO IS THE BEST EVER?')),('passing_interceptions','nfl_interceptions',dict(title='MOST INTERCEPTIONS',end_line='WHO THROWS THE NEXT ONE?'))):
    W=A.pivot_table(index='p',columns='player_id',values=c,aggfunc='sum').fillna(0).cumsum(); nm=A.drop_duplicates('player_id',keep='last').set_index('player_id').player_display_name
    # skip the first weeks of 2000, when dozens are tied on 1 or 2: the ranking is only meaningful once someone has a few
    E=ever(W); 
    W=W[list(E)]; W=pd.concat([pd.DataFrame(0,index=[2000.0],columns=W.columns),W]).astype(int); L={}
    for p in E:
        g=A[A.player_id==p].sort_values('p'); prev=None; o=[]
        for t,v in zip(g.team,g.p):
            if t!=prev: f=f"library/nfl/logos/{'lar' if t=='LA' else t.lower()}.png"; assert os.path.exists(f),f; o.append([float(v),col[f],f]); prev=t
        L[nm[p]]=o
    assert nm[list(E)].is_unique; W.columns=[nm[x] for x in W]
    save(name,W,dict(cfg,subtitle='SINCE 2000',note='REGULAR SEASON ONLY, THROUGH WEEK 14',label_mode='cumulative',source='nflverse weekly player stats, 2000 to 2026 Week 14; checked against career totals on Wikipedia'),L)
FC=dict(zip('United States,China,India,Japan,Germany,Brazil,Spain,Australia,Italy,South Korea,France,United Kingdom,Canada,Switzerland,Indonesia,Russia,Ukraine,Mexico,Iran,Saudi Arabia,South Africa,Poland,Hong Kong,Taiwan,Kazakhstan,Singapore,Sweden,Turkey,Thailand,Kuwait'.split(','),'us cn in jp de br es au it kr fr gb ca ch id ru ua mx ir sa za pl hk tw kz sg se tr th kw'.split()))
HUE={'us':'2648B0','cn':'C8102E','in':'E0700F','jp':'B0203F','de':'8A6A10','br':'2F8F3A','es':'C8541A','au':'1F3F8F','it':'2F7050','kr':'3F6FC0','fr':'2F5FC0','gb':'5F35A0','id':'B01010','ru':'4B62B0','mx':'007C58','ca':'D01C33','sa':'1E6A42','ir':'1E8A52','hk':'B0203F','tw':'1F5CB0','ch':'C8102E'}
def flag(c):
    f=f'library/flags_png/{c}.png'
    if not os.path.exists(f): cairosvg.svg2png(url=f'library/flags/{c}.svg',write_to=f,output_width=160)
    return f
look=lambda cs,s:{c:[[s,HUE.get(FC[c],'7C858C'),flag(FC[c])]] for c in cs}
d=pd.read_csv('/tmp/st/owid-co2-data.csv',usecols=['country','year','iso_code','co2']); d=d[d.iso_code.notna()&(d.year>=1960)&~d.iso_code.astype(str).str.startswith('OWID')]
q=d.pivot(index='year',columns='country',values='co2')/1000; q.index=q.index.astype(float); q=q[list(ever(q))]; print(q.isna().sum().sum(),sorted(q.columns))
save('co2',q.round(4),dict(title='MOST CO2',subtitle='BY COUNTRY SINCE 1960',note='BILLION TONNES A YEAR, FOSSIL FUELS AND CEMENT',end_line='WHO IS TO BLAME?',decimals=2,source='Our World in Data CO2 dataset (Global Carbon Project), 1960 to 2025. Soviet years use the Global Carbon Project split by today\'s countries'),look(q.columns,1960.))
# billionaires
ds={}
for c in subprocess.check_output(['git','-C','/tmp/st/rtb','ls-tree','--name-only','HEAD','api/stats/country/'],text=True).split():
    k=c.split('/')[-1]
    if k.startswith('_'): continue
    t=subprocess.check_output(['git','-C','/tmp/st/rtb','show','HEAD:'+c],text=True).split('\n'); ds[k]=pd.Series({pd.Timestamp(l.split()[0]):int(l.split()[1]) for l in t if l.strip()})
B=pd.DataFrame(ds).sort_index(); B.to_pickle('/tmp/st/bil.pkl'); print(B.shape,B.index[0],B.index[-1]); print(B.iloc[-1].nlargest(12)); print(B[['us','cn','in','de','ru','hk','gb','br','ca','it']].resample('QE').last().to_string())
exec(open('/tmp/st/b1.py').read().split("A=pd.read_pickle")[0])
src=open('/tmp/st/b1.py').read(); exec(src[src.index('FC=dict('):src.index("d=pd.read_csv('/tmp/st/owid-co2")])
B=pd.read_pickle('/tmp/st/bil.pkl'); B=B[B.index>='2020-01-01']
N={'us':'United States','cn':'China','in':'India','de':'Germany','ru':'Russia','it':'Italy','ca':'Canada','br':'Brazil','hk':'Hong Kong','tw':'Taiwan','gb':'United Kingdom','fr':'France','jp':'Japan','kr':'South Korea','ch':'Switzerland','au':'Australia','sg':'Singapore','se':'Sweden','es':'Spain','id':'Indonesia'}
M=B.ffill(limit=40).groupby(B.index.to_period('M')).last(); M.index=[p.year+(p.month-.5)/12 for p in M.index]; M.index=[2020.0]+list(M.index[1:-1])+[2026.66]
M=M[[c for c in M if c in ever(M)]]; print(M.columns.tolist(), M.isna().sum().sum()); M.columns=[N[c] for c in M]; M=M.interpolate(limit_area='inside')
save('billionaires_country',M,dict(title='MOST BILLIONAIRES',subtitle='BY COUNTRY SINCE 2020',note='FORBES REAL-TIME LIST, THROUGH AUGUST 2026',end_line='WHO PASSES CHINA FIRST?',source='Forbes real-time billionaires via komed3/rtb-api daily country counts, Jan 2020 to Aug 31 2026; checked against Forbes March 2026 and July 2026 counts'),look(M.columns,2020.))
print(M.iloc[::6].round(0).to_string())
src=open('/tmp/st/b1.py').read(); exec(src.split("A=pd.read_pickle")[0])
import datetime as D,re
R={}
for l in open('stats/data/youtube_source.txt'):
    y,m,d=map(int,l[:10].split('-')); k=round(y+(D.date(y,m,d).timetuple().tm_yday-.5)/365.25,3); R[k]={re.match(r'(.+) ([\d.]+)$',x.strip())[1]:float(x.strip().rsplit(' ',1)[1]) for x in l[11:].split(';')}
q=pd.DataFrame(R).T.sort_index(); E=ever(q); print(sorted(set(q.columns)-E)); q=q[[c for c in q if c in E]].interpolate(limit_area='inside').ffill()
q.index=[2015.24]+list(q.index[1:])
save('youtube_channels',q.round(2),dict(title='MOST SUBSCRIBED',subtitle='YOUTUBE CHANNELS SINCE 2015',note='MILLIONS OF SUBSCRIBERS, APPROXIMATE',end_line='WILL ANYONE EVER PASS MRBEAST?',suffix='M',source='Wikipedia, List of most-subscribed YouTube channels: the counts in the page as it stood at the end of each quarter, Mar 2015 to Dec 15 2026 (stats/data/youtube_source.txt). Artist channels use the VEVO count until YouTube merged them in 2018'))
