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
