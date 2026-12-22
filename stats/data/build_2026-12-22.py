# builds the Dec 22 Beastly Stats (written Dec 22 morning)
import os,sys; os.chdir('/home/claude/claaudeballbreakout')
src=open('stats/data/build_2026-12-20.py').read(); exec(src[:src.index("LG=lambda")])
FC.update({'Venezuela':'ve','United Arab Emirates':'ae','Uzbekistan':'uz','Lithuania':'lt','Slovakia':'sk','Bulgaria':'bg','Hungary':'hu','Romania':'ro','Armenia':'am','Slovenia':'si'})
part=sys.argv[1] if len(sys.argv)>1 else 'all'
if part in('nuclear','all'):
    d=pd.read_csv('/tmp/st/en.csv',usecols=['country','year','iso_code','nuclear_electricity']); d=d[d.iso_code.notna()&~d.iso_code.astype(str).str.startswith('OWID')]
    q=d[(d.year>=1985)&(d.year<=2024)].pivot(index='year',columns='country',values='nuclear_electricity'); q.index=q.index.astype(float); q=q.where(q>0); q=q[q.notna().any(axis=1)]
    q=q[list(ever(q))]; print(q.index[-1],q.isna().sum()[lambda x:x>0].to_dict()); print('noflag',[x for x in q if x not in FC])
    q=q[[x for x in q if x in FC]]
    q.loc[2024.,'Ukraine']=53.0   # Energoatom 2024 output, record 53 billion kWh (NV Business / Interfax-Ukraine); OWID has no 2023-24 value
    q.loc[2024.,'Germany']=0.0    # last reactors shut April 2023, no nuclear power in 2024
    save('nuclear_power',q.round(1),dict(title='MOST NUCLEAR POWER',subtitle='BY COUNTRY SINCE 1985',note='TERAWATT HOURS OF ELECTRICITY A YEAR',end_line='WILL CHINA PASS THE USA?',source='Our World in Data energy dataset (Ember and Energy Institute), 1985 to 2024; Ukraine 2024 from Energoatom (53 billion kWh)'),look(q.columns,q.index[0]))
    print(q.loc[[1990.,2000.,2010.,2024.]].T.sort_values(2024.).tail(12))
if part in('tech','all'):
    # richest people in tech: Forbes real-time (komed3/rtb-api), industry tag "technology"; profiles cloned to /tmp/st/rtb (pickle made by the loader in this file's history)
    D=pd.read_pickle('/tmp/st/tech.pkl'); nm=json.load(open('/tmp/st/techn.json'))
    for a,b in (('sergey-brin','sergey-jr-brin'),('jensen-huang','jensen-huang-1'),('colin-huang','colin-zheng-huang'),('mackenzie-scott','mackenzie-bezos')): D[a]=D[a].fillna(D[b]); D=D.drop(columns=b)
    D=D[D.index>='2020-01-01'].interpolate(limit_area='inside',limit=80); M=D.groupby(D.index.to_period('M')).last(); M.index=[p.year+(p.month-.5)/12 for p in M.index]
    M.index=[2020.0]+list(M.index[1:]); M=M.rename(index={M.index[-1]:2026.95})
    M=M[list(ever(M))]; M.columns=[nm[c][0] for c in M]
    save('richest_tech',M.round(3),dict(title='RICHEST IN TECH',subtitle='SINCE 2020',note='NET WORTH, FORBES TECH INDUSTRY ONLY',end_line='WHO PASSES BEZOS FIRST?',prefix='$',suffix='B',source='Forbes real-time billionaires (industry: technology) via komed3/rtb-api, Jan 2020 to Dec 22 2026'))
    print(M.iloc[-1].sort_values().tail(12).round(1))
if part in('nfl','all'):
    src=open('stats/data/build_2026-12-20.py').read(); exec(src[src.index("LG=lambda"):src.index("# 1 points scored")])
    R=G[(G.game_type=='REG')].copy(); R['p']=(R.season+R.week/np.where(R.season>=2021,18,17)).round(4); wk=int(R[R.season==2026].week.max()); print('last',R.gameday.max(),wk)
    hw=R.home_score>R.away_score; aw=R.away_score>R.home_score; m=(R.home_score-R.away_score).abs()
    def wins(mask,name,cfg):
        W=pd.concat([R[hw&mask][['p','home_team']].set_axis(['p','t'],axis=1),R[aw&mask][['p','away_team']].set_axis(['p','t'],axis=1)])
        Q=W.assign(v=1).pivot_table(index='p',columns='t',values='v',aggfunc='sum').fillna(0).cumsum(); Q=Q[Q.index>=2003.0]; Q=Q[list(ever(Q))].astype(int)   # counts are since 2000; the chart starts showing at the 2003 season so early ties don't crowd
        Lk={TN[t]:[[2003.,col.get(LG(t),'7C858C'),LG(t)]] for t in Q}; Q.columns=[TN[t] for t in Q]
        save(name,Q,dict(cfg,label_mode='cumulative'),Lk); print(Q.iloc[-1].sort_values().tail(12))
    pt=R.gametime.str.slice(0,2).astype(int)>=19
    wins(pt,'nfl_primetime_wins',dict(title='MOST PRIME TIME WINS',subtitle='BY TEAM SINCE 2000',note=f'REGULAR SEASON, KICKOFF 7 PM ET OR LATER, THROUGH WEEK {wk}',end_line='WHO OWNS THE NIGHT GAMES?',source=f'nflverse game results and kickoff times, 2000 to 2026 Week {wk}'))
    wins(m<=8,'nfl_one_score_wins',dict(title='MOST CLOSE GAME WINS',subtitle='BY TEAM SINCE 2000',note=f'REGULAR SEASON WINS BY 8 OR FEWER, THROUGH WEEK {wk}',end_line='WHICH TEAM IS THE MOST CLUTCH?',source=f'nflverse game results, 2000 to 2026 Week {wk}'))
