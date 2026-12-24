# builds the Dec 24 Beastly Stats (written Dec 24 morning). Data in /tmp/st: games.csv (nflverse nfldata), en.csv (OWID energy),
# hot.csv (utdata/rwd-billboard-data hot-100-current.csv), rtb (komed3/rtb-api shallow clone, latest 2026-12-24)
import os,sys; os.chdir('/home/claude/claaudeballbreakout')
src=open('stats/data/build_2026-12-23.py').read(); exec(src[:src.index("part=sys.argv")])
part=sys.argv[1] if len(sys.argv)>1 else 'all'
if part in('nfl','all'):
    src=open('stats/data/build_2026-12-20.py').read(); exec(src[src.index("LG=lambda"):src.index("# 1 points scored")])
    R=G[(G.game_type=='REG')].copy(); R['p']=(R.season+R.week/np.where(R.season>=2021,18,17)).round(4); wk=int(R[R.season==2026].week.max()); print('last',R.gameday.max(),wk)
    hw=R.home_score>R.away_score; aw=R.away_score>R.home_score
    def wins(W,name,cfg,start=2003.0):
        Q=W.assign(v=1).pivot_table(index='p',columns='t',values='v',aggfunc='sum').fillna(0).cumsum(); Q=Q[Q.index>=start]; Q=Q[list(ever(Q))].astype(int)
        Lk={TN[t]:[[start,col.get(LG(t),'7C858C'),LG(t)]] for t in Q}; Q.columns=[TN[t] for t in Q]
        save(name,Q,dict(cfg,label_mode='cumulative'),Lk); print(Q.iloc[-1].sort_values().tail(12)); return Q
    # home wins: home team won (neutral-site games count for the listed home team, as in the official record book)
    wins(R[hw][['p','home_team']].set_axis(['p','t'],axis=1),'nfl_home_wins',dict(title='MOST HOME WINS',subtitle='BY TEAM SINCE 2000',note=f'REGULAR SEASON HOME WINS, THROUGH WEEK {wk}',end_line='WHO HAS THE TOUGHEST STADIUM?',source=f'nflverse game results, 2000 to 2026 Week {wk}'))
    # December wins: regular season games played in December (Christmas week topic)
    dec=pd.to_datetime(R.gameday).dt.month==12
    wins(pd.concat([R[hw&dec][['p','home_team']].set_axis(['p','t'],axis=1),R[aw&dec][['p','away_team']].set_axis(['p','t'],axis=1)]),'nfl_december_wins',dict(title='MOST DECEMBER WINS',subtitle='BY TEAM SINCE 2000',note=f'REGULAR SEASON GAMES PLAYED IN DECEMBER, THROUGH WEEK {wk}',end_line='WHO GETS HOT IN DECEMBER?',source=f'nflverse game results, December games 2000 to 2026 Week {wk}'))
if part in('retail','all'):
    # richest in fashion and retail: Forbes real-time (komed3/rtb-api), industry tag fashion-retail, net worth in $B
    Rr='/tmp/st/rtb/api/profile/'; ids=json.load(open('/tmp/st/rtb/api/filter/industry/fashion-retail')); D={}; N={}
    for u in ids:
        try:
            N[u]=json.load(open(Rr+u+'/info')); D[u]=pd.Series({pd.Timestamp(l.split()[0]):float(l.split()[2])/1000 for l in open(Rr+u+'/history') if l.strip()})
        except Exception as e: pass
    # Forbes split the Aldi Nord heirs' joint profile in Feb 2023: continue the same fortune as the sum of the two new profiles
    for u in ('beate-heister','karl-albrecht-jr'): N[u]=json.load(open(Rr+u+'/info')); D[u]=pd.Series({pd.Timestamp(l.split()[0]):float(l.split()[2])/1000 for l in open(Rr+u+'/history') if l.strip()})
    D=pd.DataFrame(D).sort_index(); D['beate-heister-karl-albrecht-jr']=D['beate-heister-karl-albrecht-jr'].fillna(D.pop('beate-heister')+D.pop('karl-albrecht-jr'))
    D=D[D.index>='2020-01-01'].interpolate(limit_area='inside',limit=80)
    M=D.groupby(D.index.to_period('M')).last(); M.index=[2020.0]+[p.year+(p.month-.5)/12 for p in M.index][1:-1]+[2026.97]
    M=M[list(ever(M))]; print({c:(N[c]['name'],N[c].get('deceased'),D[c].first_valid_index().date(),D[c].last_valid_index().date()) for c in M})
    M.columns=[N[c]['name'].replace(' & family','').replace('Beate Heister & Karl Albrecht Jr.','Albrecht Family (Aldi Nord)') for c in M]
    save('richest_retail',M.round(3),dict(title='RICHEST IN RETAIL',subtitle='SINCE 2020',note='NET WORTH, FORBES FASHION AND RETAIL ONLY',end_line='ZARA OR WALMART, WHO FINISHES ON TOP?',prefix='$',suffix='B',source='Forbes real-time billionaires (industry: fashion and retail) via komed3/rtb-api, Jan 2020 to Dec 24 2026'))
    print(M.iloc[-1].sort_values().tail(12).round(1)); print(M.iloc[0].sort_values().tail(10).round(1))
if part in('top10','all'):
    # Billboard Hot 100: songs that reached the top 10, credited to the LEAD artist, counted from the week each first hit the top 10, since Jan 2000
    h=pd.read_csv('/tmp/st/hot.csv'); h['chart_week']=pd.to_datetime(h.chart_week)
    t=h[(h.current_week<=10)].sort_values('chart_week').drop_duplicates(['title','performer'])
    t=t[t.chart_week>='2000-01-01'].copy()
    t['lead']=t.performer.str.replace('Lil Nas X','Lil Nas_X').str.split(r' Featuring | featuring | & | X | x | With | with |, | And ',regex=True).str[0].str.strip().str.replace('Lil Nas_X','Lil Nas X')
    t['p']=t.chart_week.dt.year+(t.chart_week.dt.dayofyear-1)/365.25
    Q=t.assign(v=1).pivot_table(index='p',columns='lead',values='v',aggfunc='sum').fillna(0).cumsum()
    M=Q.groupby((Q.index*12).astype(int)).last(); M.index=M.index/12.0; M=M[M.index>=2001.0]; M=M[list(ever(M))].astype(int)
    print('last chart',h.chart_week.max().date(),M.shape)
    save('hot100_top10_hits',M,dict(title='MOST TOP 10 HITS',subtitle='AS LEAD ARTIST SINCE 2000',note='BILLBOARD HOT 100 SONGS THAT REACHED THE TOP 10 AS LEAD ARTIST, THROUGH DEC 26, 2026',end_line='CAN DRAKE CATCH TAYLOR?',label_mode='cumulative',source='Billboard Hot 100 weekly charts via utdata/rwd-billboard-data, Jan 2000 to chart dated Dec 26 2026; songs that first reached the top 10 since 2000, lead artist only'))
    print(M.iloc[-1].sort_values().tail(14))
if part in('renew','all'):
    d=pd.read_csv('/tmp/st/en.csv',usecols=['country','year','iso_code','renewables_electricity']); d=d[d.iso_code.notna()&~d.iso_code.astype(str).str.startswith('OWID')]
    q=d[d.year>=2000].pivot(index='year',columns='country',values='renewables_electricity'); q.index=q.index.astype(float); q=q.where(q>0); q=q[q.notna().any(axis=1)]
    q=q[list(ever(q))]; print(q.index[-1],q.isna().sum()[lambda x:x>0].to_dict()); print('noflag',[x for x in q if x not in FC])
    q=q[[x for x in q if x in FC]]
    save('renewable_power',q.round(1),dict(title='MOST CLEAN POWER',subtitle='BY COUNTRY SINCE 2000',note='TERAWATT HOURS A YEAR FROM HYDRO, WIND, SOLAR AND OTHER RENEWABLES',end_line='CAN ANYONE CATCH CHINA?',source='Our World in Data energy dataset (Ember and Energy Institute), renewable electricity, 2000 to '+str(int(q.index[-1]))),look(q.columns,q.index[0]))
    print(q.loc[[2000.,2010.,q.index[-1]]].T.sort_values(q.index[-1]).tail(12))
