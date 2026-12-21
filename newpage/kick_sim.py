"""Real physics + real learning. Batch of kickers; genome of 14 numbers; nothing scripted."""
import numpy as np
DT=1/600.; G=9.81
TEE=.28; RB=.15; RF=.085; L=.95; L1=.46; L2=.50
YD=.9144
# genome (all in 0..1): hip angle keys x4, knee keys x4, key timing x2, plant offset, run speed, lean, stiffness
def dec(g):
    return dict(hip=-2.0+g[:,0:4]*4.2, knee=-2.3+g[:,4:8]*2.3, t1=.08+g[:,8]*.25, t2=.08+g[:,9]*.25,
                off=.05+g[:,10]*.85, vx=1.5+g[:,11]*5.0, lean=-.6+g[:,12]*1.0, st=.3+g[:,13]*.7)
def sim(g,dist_yd,rec=False,T=6.5):
    n=len(g);P=dec(g);D=dist_yd*YD
    px=-P['off']; phi=P['lean']*.6; dphi=P['vx']/L*.55
    a=P['hip'][:,0].copy();b=P['knee'][:,0].copy();da=np.zeros(n);db=np.zeros(n)
    B=np.zeros((n,2));B[:,1]=TEE;V=np.zeros((n,2));hit=np.zeros(n,bool);thit=np.full(n,9.)
    minf=np.full(n,9.);blocked=np.zeros(n,bool);good=np.zeros(n,bool);crossed=np.zeros(n,bool);hgt=np.full(n,-1.);stub=np.zeros(n,bool);down=np.zeros(n,bool)
    doink=np.zeros(n,bool);carry=np.full(n,np.nan);apex=np.zeros(n);v0=np.zeros((n,2)); pf=None; F=[];
    for k in range(int(T/DT)):
        t=k*DT
        if k<int(1.6/DT):
            tk=np.where(t<P['t1'],0,np.where(t<P['t1']+P['t2'],1,2)); ix=np.arange(n)
            ta=P['hip'][ix,tk+1];tb=P['knee'][ix,tk+1]
            ua=np.clip((ta-a)*900*P['st']-da*38,-520,520);ub=np.clip((tb-b)*900*P['st']-db*30,-620,620)
            da+=ua*DT;db+=(ub-.35*ua)*DT;da=np.clip(da,-17,17);db=np.clip(db,-26,26)
            a+=da*DT;b+=db*DT
            lim=b>.02;b=np.where(lim,.02,b);db=np.where(lim,np.minimum(db,0),db)
            lim=b<-2.4;b=np.where(lim,-2.4,b);db=np.where(lim,np.maximum(db,0),db)
            # body = inverted pendulum on the plant foot; swinging the leg pushes the body back
            dd=G/L*np.sin(phi)*.9-ua*.022-2.0*dphi-16*(phi-.10)*(np.abs(phi)<.5)
            dphi+=dd*DT;phi+=dphi*DT
            fl=np.abs(phi)>1.5;down|=fl;phi=np.clip(phi,-1.5,1.5);dphi=np.where(fl,0,dphi)
            hx=px+L*np.sin(phi);hy=L*np.cos(phi)+.03
            kx=hx+L1*np.sin(a);ky=hy-L1*np.cos(a);s=a+b
            fx=kx+L2*np.sin(s);fy=ky-L2*np.cos(s)
            und=(fy<RF)&~down
            stub|=(fy<RF-.07)&~hit
            fyc=np.maximum(fy,RF*.6)
            f=np.stack([fx,fyc],1)
            vf=(f-pf)/DT if pf is not None else np.zeros((n,2));pf=f
            vf=np.where(und[:,None],vf*.55,vf)
            # ball contact (foot against a drawn ball, circle on circle)
            d=B-f;r=np.hypot(d[:,0],d[:,1])+1e-9;m=d/r[:,None]
            minf=np.minimum(minf,np.where(hit,minf,r))
            rel=((vf-V)*m).sum(1);c=(r<RB+RF)&(rel>0)&~hit
            V=np.where(c[:,None],V+1.45*rel[:,None]*m,V);thit=np.where(c,t,thit);hit|=c;v0=np.where(c[:,None],V,v0)
        sp=np.hypot(V[:,0],V[:,1]);mv=hit
        A=-.0052*sp[:,None]*V;A[:,1]-=G
        V=np.where(mv[:,None],V+A*DT,V);ox=B[:,0].copy();B=B+V*DT
        gr=(B[:,1]<RB)&mv
        carry=np.where(gr&np.isnan(carry)&(t>thit+.02),B[:,0],carry);apex=np.maximum(apex,B[:,1])
        B[:,1]=np.where(gr,RB,B[:,1]);V[:,1]=np.where(gr&(V[:,1]<0),-.5*V[:,1],V[:,1]);V[:,0]=np.where(gr,V[:,0]*.93,V[:,0])
        # wall of defenders 7 yards out, 2.9 m of raised hands
        w=7*YD;bl=(ox<w-.2)&(B[:,0]>=w-.2)&(B[:,1]<2.9);blocked|=bl
        V[:,0]=np.where(bl,-.3*V[:,0],V[:,0]);B[:,0]=np.where(bl,w-.22,B[:,0])
        cr=(ox<D)&(B[:,0]>=D)&~crossed;hgt=np.where(cr,B[:,1],hgt)
        bar=cr&(np.abs(B[:,1]-3.05)<RB+.05);doink|=bar
        V[:,0]=np.where(bar&(B[:,1]<3.05),-.4*V[:,0],V[:,0]);V[:,1]=np.where(bar,np.abs(V[:,1])*.4*np.sign(B[:,1]-3.05),V[:,1])
        good|=cr&(B[:,1]>=3.05);crossed|=cr
        if rec and k%10==0:F.append((B[0].copy(),phi[0],a[0],b[0],hit[0],down[0]))
        if not rec and k>int(1.6/DT) and k%60==0 and (V[mv]**2).sum()<1:break
    # progress toward the posts at bar height, extrapolated from launch: score each attempt
    x=np.clip(B[:,0],-5,D)
    ca=np.clip(np.nan_to_num(carry,nan=D),-5,D+4)
    fit=np.where(hit,1+ca/YD/6+np.clip(apex,0,5)*.35+np.clip(x/YD,-5,20)*.01,-minf)+good*4+np.where(crossed,np.clip(hgt,0,5)*.2,0)-1.2*down
    return dict(fit=fit,v0=v0,carry=ca,good=good,hit=hit,blocked=blocked,hgt=hgt,x=B[:,0],stub=stub,down=down,doink=doink,thit=thit,F=F,px=-P['off'],vx=P['vx'])
def train(seed,levels=(20,30,40,50,60),pop=50,maxg=120):
    rng=np.random.default_rng(seed);mu=np.full(14,.5);sg=.33;C=np.full(14,.33)
    log=[];lv=0;att=0
    for ge in range(maxg):
        g=np.clip(mu+C*rng.normal(size=(pop,14)),0,1);r=sim(g,levels[lv])
        for i in range(pop):
            att+=1;log.append(dict(att=att,d=levels[lv],g=g[i],**{k:(r[k][i]).item() for k in('fit','carry','good','hit','blocked','hgt','x','stub','down','doink')}))
        e=g[np.argsort(-r['fit'])[:12]]
        mu=.35*mu+.65*e.mean(0);C=np.maximum(.4*C+.6*e.std(0),.035)
        rate=r['good'].mean()
        if rate>.5:
            if lv==len(levels)-1:
                if rate>.7:break
            else:lv+=1;C=np.maximum(C,.07)
    return log
if __name__=='__main__' and 1:
    import time,pickle,sys
    for s in range(1,7):
        t=time.time();l=train(s);
        byd={}
        for q in l:byd.setdefault(q['d'],[]).append(q)
        print(s,len(l),round(time.time()-t),{d:(v[0]['att'],next((q['att'] for q in v if q['good']),None),round(np.mean([q['good'] for q in v[-50:]]),2)) for d,v in byd.items()},[(q['hit'],round(q['x'],1),q['stub'],q['down']) for q in l[:8]],flush=True)
        pickle.dump(l,open(f'log{s}.pkl','wb'))
