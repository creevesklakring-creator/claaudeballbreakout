# builds the Dec 26 Beastly Stats (written Dec 26 morning). Data in /tmp/st:
#   games.csv (raw.githubusercontent.com/nflverse/nfldata/master/data/games.csv, through Dec 25 2026)
#   pbp/pbp_YYYY.csv.gz (github.com/nflverse/nflverse-data/releases/download/pbp/play_by_play_YYYY.csv.gz)
#   stats_player_week_YYYY.csv (nflverse-data releases, stats_player), hot.csv (utdata hot-100-current.csv), rtb (komed3/rtb-api shallow clone)
import os,sys; os.chdir('/home/claude/claaudeballbreakout')
src=open('stats/data/build_2026-12-23.py').read(); exec(src[:src.index("part=sys.argv")])
part=sys.argv[1] if len(sys.argv)>1 else 'all'
if part in('qb','all'):
    # Starting QB wins. games.csv home_qb/away_qb alone is wrong in some games (week-17 rest games, e.g. Manning 168 vs official 170,
    # and a block of 2024 games: Daniels, Richardson, Young). So the starter = the passer on the team's FIRST dropback of the game (nflverse
    # play by play), if he is a QB; otherwise (trick plays, missing pbp) the games.csv QB. That gives Manning 170, Rivers 134 = official.
    src=open('stats/data/build_2026-12-20.py').read(); exec(src[src.index("LG=lambda"):src.index("# 1 points scored")])
    if not os.path.exists('/tmp/st/firstqb.csv'):
        out=[]
        for y in range(2000,2027):
            d=pd.read_csv(f'/tmp/st/pbp/pbp_{y}.csv.gz',usecols=['game_id','play_id','posteam','qb_dropback','passer_player_id','passer_player_name'],low_memory=False)
            out.append(d[(d.qb_dropback==1)&d.passer_player_id.notna()].sort_values(['game_id','play_id']).drop_duplicates(['game_id','posteam']))
        pd.concat(out).to_csv('/tmp/st/firstqb.csv',index=False)
    F=pd.read_csv('/tmp/st/firstqb.csv'); F['posteam']=F.posteam.replace(fx)
    P=pd.concat([pd.read_csv(f'/tmp/st/stats_player_week_{y}.csv',usecols=['player_id','player_display_name','position']) for y in range(2000,2027)]).drop_duplicates('player_id',keep='last').set_index('player_id')
    R=G[G.game_type=='REG'].copy(); R['p']=(R.season+R.week/np.where(R.season>=2021,18,17)).round(4); last=R.gameday.max(); print('last',last)
    rows=[]
    for s,o in (('home','away'),('away','home')):
        x=R[['game_id','p',s+'_team',s+'_score',o+'_score',s+'_qb_id',s+'_qb_name']].copy(); x.columns=['game_id','p','team','pf','pa','qid','qname']; rows.append(x)
    X=pd.concat(rows).merge(F.rename(columns={'posteam':'team'})[['game_id','team','passer_player_id']],on=['game_id','team'],how='left')
    ok=X.passer_player_id.notna()&(X.passer_player_id.map(P.position)=='QB')
    X['sid']=X.passer_player_id.where(ok,X.qid); X['name']=X.sid.map(P.player_display_name).fillna(X.qname)
    print('starter changed vs games.csv:',(X.sid!=X.qid).sum(),'of',len(X))
    W=X[X.pf>X.pa]
    Q=W.assign(v=1).pivot_table(index='p',columns='sid',values='v',aggfunc='sum').fillna(0).cumsum(); Q=Q[Q.index>=2003.0]; E=list(ever(Q)); Q=Q[E].astype(int)
    nm=X.drop_duplicates('sid',keep='last').set_index('sid').name; assert nm[E].is_unique
    L={}
    for q in E:
        g=X[X.sid==q].sort_values('p'); prev=None; o=[]
        for t,v in zip(g.team,g.p):
            if t!=prev: f=LG(t); assert os.path.exists(f),f; o.append([max(float(v),2003.0) if not o else float(v),col.get(f,'7C858C'),f]); prev=t
        L[nm[q]]=o
    Q.columns=[nm[c] for c in Q]
    save('nfl_qb_wins',Q,dict(title='MOST QB WINS',subtitle='STARTING QBs SINCE 2000',note='REGULAR SEASON WINS AS THE STARTER, THROUGH DEC 25, 2026',end_line='WILL ANYONE EVER CATCH BRADY?',label_mode='cumulative',source='nflverse play by play (QB on the first dropback) and game results, 2000 through Dec 25 2026; checked against official starter records (Brady 251, Brees 172, Manning 170 since 2000, Roethlisberger 165, Rivers 134)'),L)
    print(Q.iloc[-1].sort_values().tail(14))
    for y in (2010.,2015.,2020.):
        r=Q[Q.index<=y+1].iloc[-1]; print(y,r.sort_values().tail(6).to_dict())
