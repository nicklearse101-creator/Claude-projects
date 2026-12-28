"""where the wheels point as the suspension moves: each hub held by its links, solved exactly. x inboard, y up, z forward (the game's file convention)"""
import re,sys,numpy as np
def rd(f):
    s={};c=None
    for l in open(f,encoding='latin1'):
        l=l.split(';')[0].strip()
        if l.startswith('['): c=l[1:-1]; s[c]={}
        elif '=' in l and c: k,v=l.split('=',1); s[c][k.strip()]=v.strip()
    return s
v3=lambda t:np.array([float(x) for x in t.split(',')])
def rot(w):
    a=np.linalg.norm(w)
    if a<1e-12: return np.eye(3)
    k=w/a;K=np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]]); return np.eye(3)+np.sin(a)*K+(1-np.cos(a))*K@K
def solve(S,trav,toe=None):
    S=dict(S); L=[]
    if S['TYPE']=='DWB':
        for c,t in (('WBCAR_TOP_FRONT','WBTYRE_TOP'),('WBCAR_TOP_REAR','WBTYRE_TOP'),('WBCAR_BOTTOM_FRONT','WBTYRE_BOTTOM'),('WBCAR_BOTTOM_REAR','WBTYRE_BOTTOM'),('WBCAR_STEER','WBTYRE_STEER')): L.append((v3(S[c]),v3(S[t])))
    else:
        for c,t in (('WBCAR_BOTTOM_FRONT','WBTYRE_BOTTOM'),('WBCAR_BOTTOM_REAR','WBTYRE_BOTTOM'),('WBCAR_STEER','WBTYRE_STEER')): L.append((v3(S[c]),v3(S[t])))
    len0=[np.linalg.norm(a-b) for a,b in L]; len0[-1]+=float(S['TOE_OUT']) if toe is None else toe
    q=np.zeros(6)
    def f(q):
        R=rot(q[3:]);P=q[:3]; r=[np.linalg.norm(a-(P+R@b))-l for (a,b),l in zip(L,len0)]
        if S['TYPE']!='DWB':   # strut: the car point stays on the line fixed to the hub
            sc,st=v3(S['STRUT_CAR']),v3(S['STRUT_TYRE']); d=(sc-st)/np.linalg.norm(sc-st); e=R.T@(sc-P)-st; u=np.cross(d,[0,0,1.]);u/=np.linalg.norm(u);w=np.cross(d,u); r+=[e@u,e@w]
        return np.array(r+[P[1]-trav])
    for _ in range(60):
        r=f(q)
        if np.abs(r).max()<1e-11: break
        J=np.array([(f(q+1e-6*np.eye(6)[i])-r)/1e-6 for i in range(6)]).T; q=q-np.linalg.lstsq(J,r,rcond=None)[0]
    R=rot(q[3:]); fw=R@np.array([0,0,1.]); ax=R@np.array([1.,0,0]); return np.degrees(np.arctan2(fw[0],fw[2])), np.degrees(np.arcsin(ax[1])), q[0]*1000,np.abs(f(q)).max()   # + = toe-in, camber change (+ = top out), sideways mm
if __name__=='__main__':
    for f in sys.argv[1:]:
        s=rd(f)
        for a in ('FRONT','REAR'):
            print(f[-60:],a); 
            for t in (-.06,-.03,0,.03,.06,.09,.11): r=solve(s[a],t); print('   up %4d mm  toe-in %6.2f deg  camber change %6.2f deg  sideways %5.1f mm  err %.0e'%(t*1000,*r))
