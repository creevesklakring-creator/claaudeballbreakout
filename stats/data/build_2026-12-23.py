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
