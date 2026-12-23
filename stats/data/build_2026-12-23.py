# builds the Dec 23 Beastly Stats (written Dec 23 morning)
import os,sys; os.chdir('/home/claude/claaudeballbreakout')
src=open('stats/data/build_2026-12-20.py').read(); exec(src[:src.index("LG=lambda")])
FC.update({'Venezuela':'ve','United Arab Emirates':'ae','Uzbekistan':'uz','Lithuania':'lt','Slovakia':'sk','Bulgaria':'bg','Hungary':'hu','Romania':'ro','Armenia':'am','Slovenia':'si','Kazakhstan':'kz','Thailand':'th','Iran':'ir','Mexico':'mx','Brazil':'br','Saudi Arabia':'sa','Indonesia':'id','Turkey':'tr','Ukraine':'ua','Poland':'pl','Australia':'au','South Africa':'za','Taiwan':'tw','Italy':'it','Spain':'es','France':'fr','Canada':'ca','Russia':'ru','Japan':'jp','South Korea':'kr','United Kingdom':'gb','Germany':'de','India':'in','China':'cn','United States':'us'})
part=sys.argv[1] if len(sys.argv)>1 else 'all'
if part in('energy','all'):
    d=pd.read_csv('/tmp/st/en.csv',usecols=['country','year','iso_code','primary_energy_consumption']); d=d[d.iso_code.notna()&~d.iso_code.astype(str).str.startswith('OWID')]
    q=d[d.year>=1965].pivot(index='year',columns='country',values='primary_energy_consumption'); q.index=q.index.astype(float); q=q.where(q>0); q=q[q.notna().any(axis=1)]
    q=q[list(ever(q))]; print(q.index[-1],q.isna().sum()[lambda x:x>0].to_dict()); print('noflag',[x for x in q if x not in FC])
    q=q[[x for x in q if x in FC]]
    save('energy_use',q.round(0),dict(title='MOST ENERGY USED',subtitle='BY COUNTRY SINCE 1965',note='TERAWATT HOURS OF PRIMARY ENERGY A YEAR',end_line='WILL ANYONE CATCH CHINA?',source='Our World in Data energy dataset (Energy Institute Statistical Review), 1965 to '+str(int(q.index[-1]))),look(q.columns,q.index[0]))
    print(q.loc[[1965.,1990.,2010.,q.index[-1]]].T.sort_values(q.index[-1]).tail(12))
if part in('finance','all'):
    # richest in finance and investments: Forbes real-time (komed3/rtb-api), industry tag finance-investments; histories loaded to /tmp/st/fin.pkl ($B)
    # ends Dec 1 2026: Warren Buffett's real-time history in the dataset stops on Dec 1, and he is #1, so the chart stops there too
    D=pd.read_pickle('/tmp/st/fin.pkl'); D=D[(D.index>='2020-01-01')&(D.index<='2026-12-01')].interpolate(limit_area='inside',limit=80)
    M=D.groupby(D.index.to_period('M')).last(); M.index=[p.year+(p.month-.5)/12 for p in M.index]; M.index=[2020.0]+list(M.index[1:]); M=M.rename(index={M.index[-1]:2026.92})
    M=M[list(ever(M))]; M.columns=[json.load(open(f'/tmp/st/rtb/api/profile/{c}/info'))['name'] for c in M]
    save('richest_finance',M.round(3),dict(title='RICHEST IN FINANCE',subtitle='SINCE 2020',note='NET WORTH, FORBES FINANCE AND INVESTING ONLY',end_line='CAN ANYONE CATCH BUFFETT?',prefix='$',suffix='B',source='Forbes real-time billionaires (industry: finance and investments) via komed3/rtb-api, Jan 2020 to Dec 1 2026'))
    print(M.shape, list(M.columns)); print(M.iloc[-1].sort_values().tail(12).round(1))
if part in('nfl','all'):
    src=open('stats/data/build_2026-12-20.py').read(); exec(src[src.index("LG=lambda"):src.index("# 1 points scored")])
    R=G[(G.game_type=='REG')].copy(); R['p']=(R.season+R.week/np.where(R.season>=2021,18,17)).round(4); wk=int(R[R.season==2026].week.max()); print('last',R.gameday.max(),wk)
    hw=R.home_score>R.away_score; aw=R.away_score>R.home_score
    def wins(W,name,cfg,start=2003.0):
        Q=W.assign(v=1).pivot_table(index='p',columns='t',values='v',aggfunc='sum').fillna(0).cumsum(); Q=Q[Q.index>=start]; Q=Q[list(ever(Q))].astype(int)   # counts are since 2000; shown from 2003 so early ties don't crowd
        Lk={TN[t]:[[start,col.get(LG(t),'7C858C'),LG(t)]] for t in Q}; Q.columns=[TN[t] for t in Q]
        save(name,Q,dict(cfg,label_mode='cumulative'),Lk); print(Q.iloc[-1].sort_values().tail(12))
    # road wins: away team won (neutral-site games count for the listed away team, as in the official record book)
    wins(R[aw][['p','away_team']].set_axis(['p','t'],axis=1),'nfl_road_wins',dict(title='MOST ROAD WINS',subtitle='BY TEAM SINCE 2000',note=f'REGULAR SEASON AWAY WINS, THROUGH WEEK {wk}',end_line='WHO TRAVELS BEST?',source=f'nflverse game results, 2000 to 2026 Week {wk}'))
    dv=R.div_game==1
    wins(pd.concat([R[hw&dv][['p','home_team']].set_axis(['p','t'],axis=1),R[aw&dv][['p','away_team']].set_axis(['p','t'],axis=1)]),'nfl_division_wins',dict(title='MOST DIVISION WINS',subtitle='BY TEAM SINCE 2000',note=f'REGULAR SEASON WINS VS DIVISION RIVALS, THROUGH WEEK {wk}',end_line='WHO OWNS THEIR DIVISION?',source=f'nflverse game results (div_game flag), 2000 to 2026 Week {wk}'))
if part in('hot100','all'):
    # Billboard Hot 100 weekly charts (utdata/rwd-billboard-data, hot-100-current.csv), weeks at No. 1 credited to the LEAD artist, since Jan 2000
    h=pd.read_csv('/tmp/st/hot.csv'); h['chart_week']=pd.to_datetime(h.chart_week)
    n1=h[(h.current_week==1)&(h.chart_week>='2000-01-01')].copy()
    n1['lead']=n1.performer.str.replace('Lil Nas X','Lil Nas_X').str.split(r' Featuring | featuring | & | X | x | With | with |, | And ',regex=True).str[0].str.strip().str.replace('Lil Nas_X','Lil Nas X').str.replace('Beyonce','Beyonce')
    n1['p']=n1.chart_week.dt.year+(n1.chart_week.dt.dayofyear-1)/365.25
    Q=n1.assign(v=1).pivot_table(index='p',columns='lead',values='v',aggfunc='sum').fillna(0).cumsum()
    M=Q.groupby((Q.index*12).astype(int)).last(); M.index=M.index/12.0; M=M[M.index>=2001.0]; M=M[list(ever(M))].astype(int)
    print('last chart',n1.chart_week.max().date(),M.shape)
    save('hot100_no1_weeks',M,dict(title='MOST WEEKS AT NO. 1',subtitle='BILLBOARD HOT 100 SINCE 2000',note='WEEKS AT NO. 1 AS LEAD ARTIST, THROUGH DEC 26, 2026',end_line='WHO WILL CATCH TAYLOR?',label_mode='cumulative',source='Billboard Hot 100 weekly charts via utdata/rwd-billboard-data, Jan 2000 to chart dated Dec 26 2026; lead artist only'))
    print(M.iloc[-1].sort_values().tail(12))
