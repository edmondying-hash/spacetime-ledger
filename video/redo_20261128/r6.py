"""E3 photon-in-lattice draft renderer, copied from /workspace/bcc4/r6.py.

Timing change only (Sec. 6.1): the leftover r6.py integrated the packet at
dx/dt = V and labelled tick = int(V*t), so the packet advanced 1.0 conventional
cell (a) per tick. The paper's realised c is about a/2 per tick, inside a
direction-dependent hop limit of one node per tick: c ≈ c0 (a/2)/τ.

The path, duration (38 s), camera and look are unchanged. The tick counter is
retimed so one tick corresponds to 0.5 conventional cell of path: tick = int(2*V*t).
A subtitle uses the approved wording. Watermark and dark style are kept.
"""
import numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, itertools, os, sys
from matplotlib.colors import hsv_to_rgb
from mpl_toolkits.mplot3d.art3d import Line3DCollection
from multiprocessing import Pool

OUT = os.path.dirname(os.path.abspath(__file__))
FRAMES = os.path.join(OUT, "frames")

FPS=15;T=38;NF=FPS*T;V=3.5;L=140;Y0=Z0=65.0;X0=5.0
# Path speed V is in conventional cells (a) per second and is unchanged,
# so the 38 s flight and bend timing match the original. CELLS_PER_TICK = 0.5
# retimes only the on-screen tick counter (was 1.0 cell/tick via tick=int(V*t)).
CELLS_PER_TICK = 0.5
TB=21.0;THM=np.radians(20);TE=30.0;K=2*np.pi/9;SIG=9.0
def theta(t):
    u=np.clip((t-TB)/(TE-TB),0,1); return THM*u*u*(3-2*u)
# integrate path (constant speed) — same as original r6.py
ts=np.linspace(0,T,20001);dt=ts[1]-ts[0];th=theta(ts)
PX=X0+np.concatenate([[0],np.cumsum(V*np.cos(th[:-1])*dt)]);PY=Y0+np.concatenate([[0],np.cumsum(V*np.sin(th[:-1])*dt)])
def pos(t):
    return np.interp(t,ts,PX),np.interp(t,ts,PY),theta(t)
xb,yb,_=pos(TB); MX,MY,_=pos((TB+TE)/2); MY+=15; MR=8   # loaded region
D8=np.array(list(itertools.product([-.5,.5],repeat=3)))
rng=np.random.default_rng(1);S=rng.uniform(0,L,(1800,3))
def tick_of(t):
    # cells travelled / 0.5 a per tick
    return int((V * t) / CELLS_PER_TICK)
def sphere(ax,c,r,col,al):
    u,v=np.mgrid[0:2*np.pi:24j,0:np.pi:12j]
    ax.plot_surface(c[0]+r*np.cos(u)*np.sin(v),c[1]+r*np.sin(u)*np.sin(v),c[2]+r*np.cos(v),color=col,alpha=al,linewidth=0,shade=True)
def frame(i):
    t=i/FPS; cx,cy,th=pos(t); bend=np.clip((t-TB+5)/(TE-TB+7),0,1);bend=bend*bend*(3-2*bend);bnd=np.clip((t-TB)/3,0,1)*np.exp(-.5*((cx-MX)/25)**2)
    fig=plt.figure(figsize=(19.2,10.8),dpi=100,facecolor='#0b0f1a')
    a=fig.add_axes([0.0,0.08,0.46,0.80],projection='3d',proj_type='persp',focal_length=0.6);a.set_facecolor('#0b0f1a')
    for s,e in itertools.combinations(np.array(list(itertools.product([0,L],repeat=3))),2):
        if np.sum(s!=e)==1: a.plot(*zip(s,e),color='#5b8cff',alpha=.5,lw=1)
    a.scatter(*S.T,s=2,c='#8fa8ff',alpha=.35,depthshade=True)
    m=ts<=t; a.plot(PX[m],PY[m],np.full(m.sum(),Z0),color='#ffd23f',alpha=.6,lw=1.5)
    if t>TB-3:
        al=min(1,(t-TB+3)/3)
        sphere(a,(MX,MY,Z0),MR,'#b06cff',.6*al);a.scatter([MX],[MY],[Z0],s=2500,c='#b06cff',alpha=.15*al,depthshade=False)
        a.text(MX,MY+10,Z0+14,'loaded region (mass)',color='#d9b8ff',fontsize=14,alpha=al)
        a.plot([xb,L],[Y0,Y0],[Z0,Z0],color='w',alpha=.25*al,ls='--',lw=1)
    a.scatter([cx],[cy],[Z0],s=500,c='#ffd23f',alpha=.25,depthshade=False);a.scatter([cx],[cy],[Z0],s=80,c='#fff3a0',depthshade=False)
    a.set_xlim(0,L);a.set_ylim(0,L);a.set_zlim(0,L);a.set_axis_off()
    a.view_init(25+8*np.sin(2*np.pi*t/T)+25*bend,-60+110*t/T)
    # zoom
    b=fig.add_axes([0.44,0.06,0.56,0.84],projection='3d',proj_type='persp',focal_length=0.7);b.set_facecolor('#0b0f1a')
    HX,HY,HZ=36,16,3
    w=np.clip((t-(TB-5))/4,0,1);w=w*w*(3-2*w); wx,wy=cx*(1-w)+104*w,cy*(1-w)+74.5*w
    xs=np.arange(np.floor(wx-HX),np.ceil(wx+HX)+1);ys=np.arange(np.floor(wy-HY),np.ceil(wy+HY)+1);zs=np.arange(Z0-HZ,Z0+HZ+1)
    C=np.array(np.meshgrid(xs,ys,zs,indexing='ij')).reshape(3,-1).T
    C=C[(np.abs(C[:,0]-wx)<=HX)&(np.abs(C[:,1]-wy)<=HY)]
    B=C+.5; B=B[(np.abs(B[:,0]-wx)<=HX)&(np.abs(B[:,1]-wy)<=HY)&(B[:,2]<Z0+HZ)]
    b.scatter(*C[::2].T,s=12,c='#6f8cff',alpha=.7,depthshade=True,edgecolors='none')
    b.scatter(*B[::2].T,s=12,c='#ff7ab6',alpha=.65,depthshade=True,edgecolors='none')
    # packet bonds
    dvec=np.array([np.cos(th),np.sin(th)]);nvec=np.array([-np.sin(th),np.cos(th)])
    Bp=B[np.abs(B[:,2]-Z0)<=1.6]
    segs_s=[];segs_e=[]
    for d in D8: segs_s.append(Bp);segs_e.append(Bp+d)
    Ss=np.vstack(segs_s);Se=np.vstack(segs_e);M=(Ss+Se)/2
    rel=M[:,:2]-[cx,cy]; s=rel@dvec; n=rel@nvec
    env=np.exp(-.5*(s/SIG)**2)*np.exp(-.5*(np.maximum(np.abs(n)-5,0)/1.2)**2)
    keep=env>0.03; Ss,Se,s,n,env=Ss[keep],Se[keep],s[keep],n[keep],env[keep]
    ph=K*(s+0.35*bnd*n); br=0.5+0.5*np.cos(ph)
    rgb=hsv_to_rgb(np.stack([(ph/(2*np.pi))%1,np.full_like(ph,.75),0.55+0.45*br],1))
    col=np.c_[rgb,np.clip(env*(0.15+0.85*br**1.5),0,1)]
    b.add_collection3d(Line3DCollection(np.stack([Ss,Se],1),colors=col,linewidths=0.6+2.2*env*br))
    mz=(ts<=t)&(np.abs(PX-wx)<HX)&(np.abs(PY-wy)<HY)
    b.plot(PX[mz],PY[mz],np.full(mz.sum(),Z0),color='#fff3a0',lw=2,alpha=.8)
    if bend>0:
        xr=np.linspace(max(xb,wx-HX),wx+HX,2); b.plot(xr,[Y0,Y0],[Z0,Z0],color='w',ls='--',lw=1.2,alpha=.5)
    LBL=False
    if abs(MX-wx)<HX+8:
        sphere(b,(MX,MY,Z0),MR,'#b06cff',.28)
        LBL=True
    b.set_xlim(wx-HX,wx+HX);b.set_ylim(wy-HY,wy+HY);b.set_zlim(Z0-HZ,Z0+HZ);b.set_axis_off()
    b.set_box_aspect((2*HX,2*HY,2*HZ*1.6)); b.view_init(30+6*np.sin(2*np.pi*t/T)+25*bend,-75+50*t/T)
    if LBL:
        from mpl_toolkits.mplot3d import proj3d
        X2,Y2,_=proj3d.proj_transform(MX,MY+MR+2,Z0+MR,b.get_proj())
        px_,py_=fig.transFigure.inverted().transform(b.transData.transform((X2,Y2)))
        fig.text(np.clip(px_,0.52,0.92),min(py_+0.03,0.77),'loaded region (mass)',color='#f0e0ff',fontsize=15,ha='center',zorder=50,
                 bbox=dict(boxstyle='round,pad=0.3',fc='#2a1846',ec='#b06cff',alpha=.9))
    f=lambda x,y,s,**k:fig.text(x,y,s,**{'color':'w',**k})
    f(.5,.94,'BCC lattice (illustrative)',ha='center',fontsize=30,weight='bold')
    # Approved wording (Sec. 6.1). No "one cell per tick".
    f(.5,.905,'at the realised light speed c, inside a direction-dependent hop limit of one node per tick',
      ha='center',fontsize=14,color='#9fb3ff',style='italic')
    f(.23,.86,'Full lattice (sparse sampling)',ha='center',fontsize=17,color='#9fb3ff')
    f(.72,.86,'Zoom: light as phase on lattice links',ha='center',fontsize=17,color='#9fb3ff')
    if bend>0:
        f(.72,.82,'Near the loaded region the near edge lags → front tilts → path bends',ha='center',fontsize=16,color='#e2c8ff',alpha=min(1,bend*4))
    if bend>0: f(.23,.12,"bend exaggerated (real: ~1.75 arcsec at the Sun's edge)",ha='center',fontsize=14,color='#d9b8ff',style='italic',alpha=min(1,bend*4))
    f(.03,.05,'●',fontsize=18,color='#6f8cff');f(.05,.05,'corner nodes',fontsize=16)
    f(.15,.05,'●',fontsize=18,color='#ff7ab6');f(.17,.05,'body-center nodes',fontsize=16)
    f(.30,.05,'━',fontsize=18,color='#ffd23f');f(.32,.05,'Photon: phase on active links (colour = phase)',fontsize=16)
    f(.66,.05,f'tick = {tick_of(t)}',fontsize=16)
    f(.97,.015,'Illustration of a proposed model',ha='right',fontsize=16,style='italic',color='#ffb36b')
    fig.savefig(os.path.join(FRAMES, f'{i:04d}.png'),facecolor=fig.get_facecolor());plt.close(fig)
if __name__=='__main__':
    os.makedirs(FRAMES, exist_ok=True)
    idx=[int(x) for x in sys.argv[1:]] or range(NF)
    nworkers=min(8, os.cpu_count() or 8)
    with Pool(nworkers) as p:p.map(frame,idx)
