import numpy as np
G=[3.55,2.14,1.43,1.12,.89]; FD=3.74; R=.283
def run(lut,m=834+75+20,A=1.68,Cd=.37,lim=6200,mu=1.0,ws=.62,h=.50,wb=2.343,inertia=.12,shift=.45,launch=2500):
    r=np.array(sorted(lut)); T=lambda n:np.interp(n,r[:,0],r[:,1]); v=0;t=0;g=0;dt=.002;out={};x=0;sh=0
    while t<120:
        n=max(v/R*G[g]*FD*60/2/np.pi, launch if g==0 else 0)
        if sh>0: F=0;sh-=dt
        else: F=T(n)*G[g]*FD/R
        me=m+4*.85/R**2+(inertia*(G[g]*FD)**2/R**2 if n>launch else 0)
        drag=.5*1.225*Cd*A*v*v+m*9.81*(.013+2e-7*(v*3.6)**2)
        a=(F-drag)/me; Nf=m*9.81*ws-m*a*h/wb; F=min(F,mu*Nf); a=(F-drag)/me; v+=a*dt;t+=dt;x+=v*dt
        for k,s in (('0-30',13.41),('0-50',22.35),('0-60',26.82),('0-100k',27.78)):
            if v>=s and k not in out: out[k]=round(t,2)
        if x>=402.3 and 'qm' not in out: out['qm']=(round(t,2),round(v*2.237,1))
        if n>=lim-50 and g<4 and sh<=0: g+=1;sh=shift
        if a<.001 and sh<=0 and t>30 and g==4: break
    out['top mph']=round(v*2.237,1); return out
crank=[(500,55),(1000,90),(1500,103),(2000,115),(2500,125),(3000,132),(3500,135),(5000,135),(5500,128),(5600,126),(6000,118),(6200,110),(6500,0)]
print('GPT/old (crank numbers at the wheels)',run(crank))
new=[(0,30),(500,42),(1000,68),(1500,82),(2000,94),(2500,104),(3000,111),(3400,115),(4000,115),(4500,115),(5000,113),(5500,109),(5600,107.5),(6000,100),(6200,95),(6600,70),(7000,0)]
print('new',run(new)); print({n:round(T*n*2*np.pi/60/745.7,1) for n,T in new})
print('--- shapes: 0.87 of the crank figure, softer below 2500')
c=[(0,30),(500,46),(1000,74),(1500,88),(2000,101),(2500,111),(3000,118),(3400,120),(4000,119),(4500,118),(5000,116.5),(5500,111.5),(5600,109.6),(6000,102.6),(6200,95.7),(6600,70),(7000,0)]
f=[(0,28),(500,42),(1000,66),(1500,82),(2000,96),(2500,108),(3000,115.5),(3400,117.5),(4000,117),(4500,116.5),(5000,115.5),(5500,111.5),(5600,109.6),(6000,102.6),(6200,97),(6600,70),(7000,0)]
for n,l in (('c',c),('f',f)): print(n,run(l),run(l,shift=.35,launch=3200))
