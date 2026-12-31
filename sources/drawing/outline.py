"""Clean outlines: fits few cubic curves, with nodes at corners and extremes, to a drawn shape."""
import numpy as np
def _bez(b,t): t=t[:,None]; u=1-t; return u**3*b[0]+3*u*u*t*b[1]+3*u*t*t*b[2]+t**3*b[3]
def _fit1(p,t1,t2):
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; t=d/d[-1]; c=d[-1]
    for _ in range(12):
        u=1-t; b1=3*u*u*t; b2=3*u*t*t; base=p[0]*(u**3+b1)[:,None]+p[-1]*(b2+t**3)[:,None]; a1=t1*b1[:,None]; a2=t2*b2[:,None]; r=p-base
        M=np.array([[np.sum(a1*a1),np.sum(a1*a2)],[np.sum(a1*a2),np.sum(a2*a2)]]); y=np.array([np.sum(a1*r),np.sum(a2*r)])
        try: al=np.linalg.solve(M,y)
        except np.linalg.LinAlgError: al=np.array([c/3,c/3])
        if al.min()<c*.04 or al.max()>c*1.3: al=np.array([c/3,c/3])
        b=np.array([p[0],p[0]+t1*al[0],p[-1]+t2*al[1],p[-1]]); q=_bez(b,t); e=q-p
        d1=3*((1-t)**2)[:,None]*(b[1]-b[0])+6*((1-t)*t)[:,None]*(b[2]-b[1])+3*(t**2)[:,None]*(b[3]-b[2]); d2=6*(1-t)[:,None]*(b[2]-2*b[1]+b[0])+6*t[:,None]*(b[3]-2*b[2]+b[1])
        den=np.sum(d1*d1+e*d2,1); t=np.clip(np.where(abs(den)>1e-9,t-np.sum(e*d1,1)/np.where(abs(den)>1e-9,den,1),t),0,1); t[0]=0; t[-1]=1
    return b,np.hypot(*(q-p).T)
def _unit(v): return v/max(np.hypot(*v),1e-9)
def _run(p,t1,t2,tol,out,depth=0):
    c=p[-1]-p[0]; L=np.hypot(*c)
    if len(p)<4 or (L>0 and np.max(abs((p-p[0])@np.array([-c[1],c[0]])/L))<.45): out.append(('L',p[-1])); return
    b,e=_fit1(p,t1,t2)
    if e.max()<tol or depth>4 or len(p)<9: out.append(('C',b[1],b[2],b[3])); return
    i=int(np.clip(np.argmax(e),len(p)//4,3*len(p)//4)); w=min(5,i,len(p)-1-i); tm=_unit(p[i+w]-p[i-w]); _run(p[:i+1],t1,-tm,tol,out,depth+1); _run(p[i:],tm,t2,tol,out,depth+1)
def fit(ring,tol=.9,step=3.):
    "closed ring of points -> (start, [('L',p)|('C',a,b,p)])"
    P=np.array(ring)[:-1]; Q=np.vstack([P,P[:1]]); seg=np.hypot(*np.diff(Q,axis=0).T); keep=seg>1e-6; Q=np.vstack([Q[:-1][keep],Q[:1]]); d=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))]
    at=lambda x:np.c_[np.interp(x%d[-1],d,Q[:,0]),np.interp(x%d[-1],d,Q[:,1])]
    # corners: true points of the drawing where the direction changes at once
    def turn(x,w):
        a,b,c=at(np.array([x-w]))[0],at(np.array([x]))[0],at(np.array([x+w]))[0]; u,v=_unit(b-a),_unit(c-b); return abs(np.degrees(np.arctan2(u[0]*v[1]-u[1]*v[0],u@v)))
    cand=[(turn(x,5),x) for x in d[:-1] if turn(x,5)>24 and turn(x,1.2)>15]; cor=[]
    for a,x in sorted(cand,reverse=True):
        if all(min(abs(x-y),d[-1]-abs(x-y))>7 for y in cor): cor.append(x)
    cor.sort(); smooth=not cor
    if smooth: cor=[d[np.argmin(Q[:-1,0])]]
    out=[]; start=at(np.array([cor[0]]))[0]
    for i,a in enumerate(cor):
        b=cor[i+1] if i+1<len(cor) else cor[0]+d[-1]; n=max(4,int((b-a)/step)+1); p=at(np.linspace(a,b,n)); 
        if i+1==len(cor): p[-1]=start
        k=min(3,n-1); t0=np.array([0,-1.]) if False else _unit(p[k]-p[0]); t9=_unit(p[-1-k]-p[-1])
        if n>8:     # better end directions: follow the bend
            t0=_unit(2*_unit(p[2]-p[0])-_unit(p[4]-p[2])); t9=_unit(2*_unit(p[-3]-p[-1])-_unit(p[-5]-p[-3]))
        if smooth: s=np.sign(p[2][1]-p[0][1]); t0=np.array([0,s]); t9=np.array([0,-s])
        cut=[]
        for ax in (0,1):
            v=p[:,ax]; g=np.sign(np.where(abs(np.diff(v))<.02,0,np.diff(v))); nz=[j for j in range(len(g)) if g[j]]
            for x,y in zip(nz,nz[1:]):
                if g[x]!=g[y]: cut.append(((x+1+y)//2 if y>x+1 else y,ax))
                elif False: pass
        cut=sorted(c for c in cut if 4<=c[0]<=n-5); cc=[]
        for c in cut:
            if not cc or c[0]-cc[-1][0]>=5: cc.append(c)
        prev,tp=0,t0
        for j,ax in cc:
            v=p[j+1]-p[j-1]; t=np.array([0,np.sign(v[1])]) if ax==0 else np.array([np.sign(v[0]),0]); _run(p[prev:j+1],tp,-t,tol,out); prev,tp=j,t
        _run(p[prev:],tp,t9,tol,out)
    return start,out
def draw(shape,pen,K,sign):
    "send a shape to a font pen; returns lowest x and number of nodes"
    from shapely.geometry.polygon import orient
    xs=[]; n=0; R=lambda p:(round(float(p[0])*K),round(float(p[1])*K))
    for q in getattr(shape,'geoms',[shape]):
        q=orient(q,sign)
        for r in [q.exterior,*q.interiors]:
            st,o=fit(list(r.coords)); xs.append(np.array(r.coords)[:,0].min()*K); pen.moveTo(R(st)); last=R(st)
            for i,c in enumerate(o):
                e=R(c[-1]); n+=1
                if c[0]=='L':
                    if e!=last and not(i==len(o)-1 and e==R(st)): pen.lineTo(e)
                else: pen.curveTo(R(c[1]),R(c[2]),e)
                last=e
            pen.closePath()
    return round(min(xs)),n
