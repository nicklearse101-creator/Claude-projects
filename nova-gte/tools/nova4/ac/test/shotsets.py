F=dict(pos=(2.6,1.45,3.9),at=(0,.55,.35)); R=dict(pos=(-2.7,1.5,-3.9),at=(0,.6,-.3))
SETS={'first':[
 dict(n='a_front',pos=(2.7,1.35,4.0),at=(0,.58,.3),fov=34,wait=4,env=dict(sun=24)),
 dict(n='a_rear',pos=(-2.7,1.5,-4.1),at=(0,.62,-.3),fov=34),
 dict(n='a_side',pos=(6.2,1.1,0),at=(0,.62,0),fov=36),
 dict(n='a_behind',pos=(0,.7,-6.),at=(0,.55,0),fov=26),
 dict(n='a_cockpit',cam='cockpit',wait=2),
 dict(n='a_dials',pos=(-.262,1.02,.08),at=(-.232,.862,.60),fov=42,gas=.35,wait=3),
 dict(n='a_open',pos=(3.4,2.0,4.6),at=(0,.7,.1),fov=38,ex={0:True,1:True,2:True,3:True},wait=4),
 dict(n='a_open_rear',pos=(-3.0,1.7,-4.3),at=(0,.8,-.3),fov=38),
 dict(n='a_lights',pos=(-2.0,1.0,-3.6),at=(0,.7,-1.),fov=36,head=True,brake=1,sig=True,ex={0:False,1:False,2:False,3:False},wait=4)],
'second':[
 dict(n='b_front',pos=(2.7,1.3,4.0),at=(0,.58,.3),fov=34,wait=4,env=dict(sun=-48)),
 dict(n='b_front2',pos=(-2.6,1.2,3.9),at=(0,.58,.3),fov=34),
 dict(n='b_rear',pos=(-2.7,1.4,-4.1),at=(0,.62,-.3),fov=34),
 dict(n='b_rear2',pos=(2.7,1.4,-4.1),at=(0,.62,-.3),fov=34),
 dict(n='b_cockpit',cam='cockpit',wait=2),
 dict(n='b_dials',pos=(-.262,1.02,.10),at=(-.232,.862,.60),fov=38,wait=1.5),
 dict(n='b_open',pos=(-2.9,1.9,4.2),at=(0,.8,.2),fov=38,ex={0:True,1:True,2:True,3:True},wait=4),
 dict(n='b_engine',pos=(-.25,1.75,2.35),at=(0,.72,1.15),fov=44),
 dict(n='b_boot',pos=(-.8,1.5,-3.4),at=(0,.85,-1.),fov=38),
 dict(n='b_cabin',pos=(-2.1,1.25,.25),at=(0,.72,-.15),fov=48),
 dict(n='b_lights',pos=(-1.7,1.0,-3.2),at=(-.1,.7,-1.),fov=36,head=True,brake=1,sig=True,ex={0:False,1:False,2:False,3:False},wait=4),
 dict(n='b_nightr',pos=(-2.2,1.1,-3.8),at=(0,.7,-.5),fov=36,time=11,brake=0,sig=False,wait=4),
 dict(n='b_nightf',pos=(2.2,.9,3.9),at=(0,.6,.5),fov=36),
 dict(n='b_nightc',cam='cockpit',wait=2)]}
SETS['third']=[
 dict(n='c_rear2',pos=(2.7,1.4,-4.1),at=(0,.62,-.3),fov=30,wait=4,env=dict(sun=-48)),
 dict(n='c_side',pos=(-6.2,1.0,0),at=(0,.66,0),fov=36),
 dict(n='c_cockpit',cam='cockpit',wait=2),
 dict(n='c_dials',pos=(-.262,1.02,.10),at=(-.232,.862,.60),fov=36,wait=1.5),
 dict(n='c_wip0',pos=(0,1.7,3.2),at=(0,1.05,.5),fov=34,wip=2,wait=.45),
 dict(n='c_wip1',pos=(0,1.7,3.2),at=(0,1.05,.5),fov=34,wait=.35),
 dict(n='c_wip2',pos=(0,1.7,3.2),at=(0,1.05,.5),fov=34,wait=.35),
 dict(n='c_wip3',pos=(-.3,1.5,-3.6),at=(0,1.05,-1.2),fov=34,wait=.35),
 dict(n='c_wip4',pos=(-.3,1.5,-3.6),at=(0,1.05,-1.2),fov=34,wait=.45),
 dict(n='c_wheel',pos=(-2.0,.55,2.0),at=(-.75,.33,1.17),fov=34,wip=0),
 dict(n='c_lod9',pos=(-6.5,1.6,7.5),at=(0,.6,0),fov=16),
 dict(n='c_lod15',pos=(-10,2.2,11),at=(0,.6,0),fov=11),
 dict(n='c_lodB',pos=(-14,2.4,15),at=(0,.6,0),fov=8),
 dict(n='c_lodC',pos=(-40,5,42),at=(0,.6,0),fov=3.2),
 dict(n='c_lodD',pos=(-95,12,95),at=(0,.6,0),fov=1.8)]
SETS['fourth']=[
 dict(n='d_rear2',pos=(2.7,1.4,-4.1),at=(0,.62,-.3),fov=30,wait=4,env=dict(sun=-48)),
 dict(n='d_cockpit',cam='cockpit',wait=2),
 dict(n='d_wip0',pos=(0,1.7,3.2),at=(0,1.05,.5),fov=26,wip=2,wait=.45),
 dict(n='d_wip1',pos=(0,1.7,3.2),at=(0,1.05,.5),fov=26,wait=.25),
 dict(n='d_wip2',pos=(-1.6,1.5,1.6),at=(-.2,1.1,.4),fov=34,wait=.25),
 dict(n='d_wip3',pos=(-1.6,1.5,1.6),at=(-.2,1.1,.4),fov=34,wait=.3),
 dict(n='d_wheel',pos=(-2.0,.55,2.0),at=(-.75,.33,1.17),fov=34,wip=0),
 dict(n='d_front',pos=(-2.6,1.2,3.9),at=(0,.58,.3),fov=30),
 dict(n='d_drive',drive=True)]
SETS['ref']=[dict(n='ref_a',pos=(2.6,1.3,3.6),at=(0,.55,.2),fov=34,wait=3,env=dict(sun=-48))]
SETS['wip']=[dict(n='e_w%d'%i,pos=(0,1.7,3.2),at=(0,1.05,.5),fov=26,wait=.18 if i else 1.5,**({'wip':2} if not i else {}),**({'env':dict(sun=-48)} if not i else {})) for i in range(6)]
SETS['fifth']=[dict(n='f_sh0',cam='cockpit',wait=2,env=dict(sun=-48)),dict(n='f_sh1',cam='cockpit',shift=True,wait=1.0),dict(n='f_sh2',cam='cockpit',wait=.05),dict(n='f_sh3',cam='cockpit',wait=.05),dict(n='f_out',pos=(2.6,1.3,3.6),at=(0,.55,.2),fov=34,wait=2),dict(n='f_drive',drive=True)]
SETS['ref']=[dict(n='ref_c',cam='cockpit',wait=3,env=dict(sun=-48)),dict(n='ref_a',pos=(2.6,1.3,3.6),at=(0,.55,.2),fov=34,wait=2)]
SETS['straight']=[dict(n='g_a',pos=(2.6,1.3,3.6),at=(0,.55,.2),fov=34,wait=2,env=dict(sun=-20,track='ks_drag',layout='drag2000',spawn='START',mode='straight')),dict(n='g_drive',drive=True)]
SETS['turn']=[dict(n='h_a',pos=(2.6,1.3,3.6),at=(0,.55,.2),fov=34,wait=1,env=dict(sun=-20,track='ks_drag',layout='drag1000',spawn='START',mode='straight')),dict(n='h_drive',drive=True)]

def crashset(k):
    e=dict(sun=-20,track='driftplayground',layout='',spawn='START',mode='crash')
    return [dict(n='k%d_hit'%k,crash=k,env=e),dict(n='k%d_a'%k,pos=(2.3,1.25,3.6),at=(0,.55,.9),fov=34,wait=1.2),dict(n='k%d_b'%k,pos=(-2.3,1.25,3.6),at=(0,.55,.9),fov=34),dict(n='k%d_d'%k,pos=(-1.9,.95,2.7),at=(-.45,.6,1.4),fov=34),dict(n='k%d_c'%k,cam='cockpit',wait=1.5)]
for k in (14,27,43,64): SETS['crash%d'%k]=crashset(k)

SETS['probe']=[dict(n='p_a',pos=(2.3,1.25,3.6),at=(0,.55,.9),fov=34,wait=6,env=dict(sun=-48))]

SETS['synth']=[dict(n='y_side',pos=(-3.6,1.2,1.2),at=(-.4,.65,-.1),fov=34,wait=8,env=dict(sun=-48,hits='{ mend = 60, {t=4,x=-0.76,y=.55,z=.15,dx=1,dz=0.1,mph=29}, {t=4.6,x=.35,y=.5,z=-1.74,dx=0,dz=1,mph=36} }')),
 dict(n='y_side2',pos=(-2.2,1.1,1.9),at=(-.7,.75,.1),fov=34),dict(n='y_rear',pos=(2.0,1.2,-3.6),at=(.1,.65,-1.2),fov=34),dict(n='y_rear2',pos=(-2.0,1.2,-3.6),at=(-.1,.65,-1.2),fov=34),
 dict(n='y_top',pos=(-1.2,2.2,-3.2),at=(0,.7,-1.),fov=34)]

SETS['dark']=[dict(n='n_a',pos=(1.6,1.1,4.4),at=(0,.6,.6),fov=36,head=True,time=11,brake=1,wait=9,env=dict(sun=-48,hits='{ mend = 90, {t=4,x=-0.56,y=.45,z=1.72,dx=0.15,dz=-1,mph=27}, {t=4.5,x=.55,y=.5,z=-1.72,dx=0,dz=1,mph=24} }')),
 dict(n='n_b',pos=(-2.0,1.1,-3.8),at=(0,.7,-.5),fov=36,brake=1),dict(n='n_c',cam='cockpit',wait=1.5),dict(n='n_d',pos=(0,2.4,-5.),at=(0,.5,6.),fov=50)]
SETS['final']=[dict(n='v_front',pos=(-2.6,1.2,3.9),at=(0,.58,.3),fov=30,wait=4,env=dict(sun=-48)),dict(n='v_rear',pos=(-2.7,1.4,-4.1),at=(0,.62,-.3),fov=30),dict(n='v_cockpit',cam='cockpit',wait=1.5),
 dict(n='v_open',pos=(-2.9,1.9,4.2),at=(0,.8,.2),fov=34,ex={0:True,1:True,2:True,3:True},wait=4),
 dict(n='v_beam',pos=(0,2.4,-5.),at=(0,.5,6.),fov=50,ex={0:False,1:False,2:False,3:False},head=True,time=11,brake=1,wait=5)]

SETS['beam']=[dict(n='q_two',pos=(0,2.4,-5.),at=(0,.5,6.),fov=50,head=True,time=11,brake=1,wait=6,env=dict(sun=-48,hits='{ mend = 90, {t=17,x=-0.56,y=.45,z=1.72,dx=0.15,dz=-1,mph=27} }')),dict(n='q_one',pos=(0,2.4,-5.),at=(0,.5,6.),fov=50,wait=12)]
