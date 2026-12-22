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
