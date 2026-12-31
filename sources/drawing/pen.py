"""Nevisar version 10 "Merge": the clean structure of version 9 with the pen life of version 8. All skeletons are original drawings.
From 9: straight stems, level base line, Peyda-like construction, spacing. From 8: tilted pen dot, slanted stem tops,
round bowls that swell below and thin to a tip, sweeping tails. Units 1000 per em, baseline 0, y up. Left join x=0, right join x=adv."""
import numpy as np
from shapely.geometry import Polygon,LineString,MultiPoint,box
from shapely.ops import unary_union as U
from shapely import affinity as A
from scipy.interpolate import PchipInterpolator
T,AL,F=322,704,580
def weight(s):
    global V,H,h,DR,B,D,DH
    V,H,DR,B={'Regular':(80,76,54,0),'Bold':(124,112,73,1)}[s]; h=H/2; D=-166-10*B; DH=-240-22*B
weight('Regular')
def path(N,closed=False,k=.58):
    "straight runs; a third value rounds that corner over the given length"
    P=[np.array(p[:2],float) for p in N]; R=[p[2] if len(p)>2 else 0 for p in N]; n=len(P); o=[]
    for i in range(n):
        if (not closed and i in(0,n-1)) or R[i]==0: o.append(P[i][None]); continue
        a,b,c=P[i-1],P[i],P[(i+1)%n]; la,lc=np.hypot(*(a-b)),np.hypot(*(c-b))
        room=lambda j,l:l if (not closed and j in(0,n-1)) or R[j%n]==0 else l*R[i]/(R[i]+R[j%n])
        da=min(R[i],room((i-1)%n if closed else i-1,la)); dc=min(R[i],room((i+1)%n if closed else i+1,lc)); s=b+(a-b)/la*da; e=b+(c-b)/lc*dc; t=np.linspace(0,1,40)[:,None]
        o.append((1-t)**3*s+3*(1-t)**2*t*(s+(b-s)*k)+3*(1-t)*t*t*(e+(b-e)*k)+t**3*e)
    p=np.vstack(o); return p[np.r_[True,np.hypot(*np.diff(p,axis=0).T)>1e-6]]
def s(*N,t=1,closed=False,a=None,b=None):
    "pen line along N: uprights V thick, flats H thick. t = one thickness or a run of them along the line; a, b = 'r' for a slanted pen cut at that end"
    p=path(N,closed)*[1,V/H]
    if closed: q=Polygon(p).buffer(0); return A.scale(q.buffer(V*t/2,join_style=2,mitre_limit=3).difference(q.buffer(-V*t/2,join_style=2,mitre_limit=3)),1,H/V,origin=(0,0))
    ends=[]
    for cut,i,j in ((a,0,1),(b,-1,-2)):
        if cut: u=p[i]-p[j]; u/=np.hypot(*u); ends.append((np.array(N[i][:2],float),u*1.)); p[i]=p[i]+u*V*.32
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]
    if np.ndim(t)==0: g=LineString(p).buffer(V*t/2,cap_style=2,join_style=2,mitre_limit=3)
    else:
        x=np.unique(np.r_[d,np.linspace(0,d[-1],int(d[-1]/4)+2)]); q=np.c_[np.interp(x,d,p[:,0]),np.interp(x,d,p[:,1])]; w=PchipInterpolator(np.linspace(0,d[-1],len(t)),t)(x)*V/2
        e=np.diff(q,axis=0); ok=np.r_[True,np.hypot(*e.T)>1e-3]; q,w=q[ok],w[ok]; e=np.diff(q,axis=0); e/=np.hypot(*e.T)[:,None]; tn=np.vstack([e[:1],e[:-1]+e[1:],e[-1:]]); tn/=np.hypot(*tn.T)[:,None]; n=np.c_[-tn[:,1],tn[:,0]]*w[:,None]; o=[]
        sharp=[i for i in range(1,len(q)-1) if e[i-1]@e[i]<.94]
        for i in range(len(q)-1):
            if i in sharp or i+1 in sharp: m=np.array([-e[i][1],e[i][0]]); o.append(MultiPoint([q[i]+m*w[i],q[i]-m*w[i],q[i+1]+m*w[i+1],q[i+1]-m*w[i+1]]).convex_hull)
            else: o.append(MultiPoint([q[i]+n[i],q[i]-n[i],q[i+1]+n[i+1],q[i+1]-n[i+1]]).convex_hull)
        for i in sharp: o.append(LineString([q[i]-e[i-1]*3,q[i],q[i]+e[i]*3]).buffer(w[i],cap_style=2,join_style=2,mitre_limit=3))
        g=U(o)
    g=A.scale(g,1,H/V,origin=(0,0))
    for c0,u in ends: z=np.array([1,.26])*V*1.2; f=u*V*1.2; g=g.difference(Polygon([c0-z,c0+z,c0+z+f,c0-z+f]).buffer(0))
    return g
def bar(a,b): return box(a-(8 if a==0 else 0),0,b,H)
def loop(l,r,b,t,c=124): return s((l,b,c),(l,t,c),(r,t,c),(r,b,c),closed=True)
PEN=[[(619,1304),(648,1321),(689,1337),(689,1363)],[(689,1363),(689,1389),(666,1425),(647,1425)],[(647,1425),(632,1425),(601,1398),(574,1381)],[(574,1381),(588,1355),(603,1329),(619,1304)]]
def dot(x,y,k=1):
    "the pen dot of version 8: two sharp corners and one soft side"
    k=k*DR*1.06/60; t=np.linspace(0,1,24)[:-1,None]; o=[]
    for c in PEN: c=np.array(c,float); o.append((1-t)**3*c[0]+3*(1-t)**2*t*c[1]+3*(1-t)*t*t*c[2]+t**3*c[3])
    p=np.vstack(o)-(632,1365); return Polygon(np.c_[x+p[:,0]*k,y-p[:,1]*k])
def dots(n,x,y,up):
    e=DR*1.13
    if n==1: return dot(x,y)
    return U([dot(x-e,y),dot(x+e,y)]+([dot(x,y+up*DR*1.95)] if n==3 else []))
FI,FO=14,5
G={}
def put(n,sh,adv,up=None,dn=None):
    "up / dn: x of the dots and the edge they keep their distance from"
    g=U([q for q in sh if q]); e0=1 if g.bounds[0]<-5 else max(6,g.bounds[0]+8); e1=1 if g.bounds[2]>adv+5 else max(6,adv-g.bounds[2]+8)     # how far the soft corner reaches into a join
    g=g.buffer(FI,24).buffer(-FI-FO,24).buffer(FO,24)
    if n[-2:] in('.i','.m'): g=U([g.difference(box(-60,-20,e0,H+20)),box(-8,0,e0,H)])
    if n[-2:] in('.f','.m'): g=U([g.difference(box(adv-e1,-4,adv+60,H+4)),box(adv-e1,0,adv+8,H)])
    gap=46+4*B; G[n]=(g,adv,up and (up[0],up[1]+gap+DR),dn and (dn[0],dn[1]-gap-DR))
def draw():
    G.clear(); b=B; W=30*b
    r='r'; tip=[1,1,1.02,1.1,1.08,.86,.56]
    put('ا',[s((100,0),(100,AL),b=r)],202); put('ا.f',[s((230,h),(100,h,135),(100,AL),b=r)],224)
    boat=[(88+12*b,h,175),(88+12*b,T-32)]; bt=[1,1,1,1,1,.94,.6]
    put('ٮ',[s((722,T+4),(722,h,175),*boat,a=r,b=r,t=[.94]+bt)],810+12*b,(405,H+110),(405,0)); put('ٮ.f',[s((668,h),*boat,b=r,t=bt)],660,(380,H+110),(380,0))
    put('ٮ.i',[s((-8,h),(120,h,120),(120,T+4),b=r)],210+10*b,(118,T+8),(108,0)); put('ٮ.m',[bar(0,216),s((110,h),(110,T),b=r)],216,(110,T+6),(108,0))
    nr=520+W; bowl=[(nr,D,240),(90+10*b,D,240),(90+10*b,136)]; nd=(nr/2+45,H+50); nun=lambda y:s((nr,y),*bowl,a=r,b=r,t=tip)
    put('ں',[nun(T)],nr+90,nd); put('ں.f',[nun(T),bar(nr,nr+90)],nr+90,nd)
    yb=DH+16; ye=[.7,.96,1,1,1.04,1.08,1.08,.88,.56]
    put('ی',[s((578+W,T-4),(500,T+16,60),(388+10*b,T+6,140),(388+10*b,112,125),(602+W,50-8*b,125),(602+W,yb,150),(90+10*b,yb,240),(90+10*b,134),b=r,t=ye)],690+W,None,(334,yb-h))
    y2=-268-66*b
    put('ی.f',[s((690+W,h),(410,h,92),(410,-76-36*b,78),(608+W,-110-46*b,82),(608+W,y2,120),(90+10*b,y2,225),(90+10*b,74),b=r,t=[1,1,1,1,1,1.04,1.06,.88,.56])],692+W,None,(334,y2-h))
    roof=lambda x:s((x+80,T-82),(x+124,T+34,104),(x+340,T-12,120),(x+562,T-60),t=[.78,1,1,.98]); rx=lambda x:(x+446,T-32); lx=94+12*b
    low=[(lx,16,190),(lx,DH-4,215),(420,DH-6,160),(572,DH+30)]; lt=[1,1,1,1.06,1.06,.94,.62]
    put('ح',[roof(10),s(rx(10),*low,t=lt)],608,(330,T+44),(376+10*b,-8-6*b))
    put('ح.f',[roof(10),s(rx(10),*low,t=lt),s((660+W,h),(486+14*b,h,120),(486+14*b,T-46))],652+W,(330,T+44),(376+10*b,-8-6*b))
    put('ح.i',[roof(-30),s(rx(-30),(236,h,190),(-8,h))],568,(290,T+44),(290,0)); put('ح.m',[roof(-30),s(rx(-30),(200,h,190),(-8,h)),s((620+W,h),(446+14*b,h,120),(446+14*b,T-46))],612+W,(290,T+44),(290,0))
    put('د',[s((180,T+52),(346+W/2,h,190),(50,h),a=r,t=[.94,1,1,.98,.8])],420+W/2,(196,T+50)); put('د.f',[s((166,T+52),(322+W/2,h,170),(50,h),a=r,t=[.94,1,1,.98,.8]),bar(200,418+W/2)],418+W/2,(182,T+50))
    tail=lambda x:[(x,-86-6*b,190),(x-238-10*b,-180-14*b)]; tt=[1,1.02,1.04,.9,.52]
    put('ر',[s((266+W/2,T-16),*tail(266+W/2),a=r,t=tt)],352+W/2,(256,T-14)); put('ر.f',[s((266+W/2,T-16),*tail(266+W/2),a=r,t=tt),bar(266,362+W/2)],362+W/2,(256,T-14))
    wl,wr,wt=104+8*b,328+W,T-h+6
    put('و',[loop(wl,wr,h,wt),s((wr,wt-110),*tail(wr),t=tt)],wr+88+8*b); put('و.f',[loop(wl,wr,h,wt),s((wr,wt-110),*tail(wr),t=tt),bar(wr,wr+98)],wr+98)
    p=146+42*b; stem=lambda x,t=T:s((x,h),(x,t),b=r)
    put('س',[nun(T-30),bar(nr,nr+p),stem(nr+p,T-15),s((nr+p,h),(nr+2*p,h,115),(nr+2*p,T),b=r)],nr+2*p+88,(nr+p,T))
    put('س.f',[nun(T-30),bar(nr,nr+3*p-20),stem(nr+p,T-15),stem(nr+2*p)],nr+3*p-20,(nr+p,T))
    put('س.i',[bar(0,104+p),stem(104,T-30),stem(104+p,T-15),s((104+p,h),(104+2*p,h,115),(104+2*p,T),b=r)],104+2*p+88,(104+p,T)); put('س.m',[bar(0,3*p+46+16*b),stem(p*.8,T-30),stem(p*1.8,T-15),stem(p*2.8)],3*p+46+16*b,(p*1.8,T))
    lw=414+W; lp=lambda x:s((x,h),(x+170,wt+4,150),(x+lw,wt+4,165),(x+lw,h,165),closed=True); sx=nr+34+20*b
    put('ص',[nun(T-10),lp(sx),bar(nr,nr+80)],sx+lw+88,(sx+280,T)); put('ص.f',[nun(T-10),lp(sx),bar(nr,sx+lw+88)],sx+lw+90,(sx+280,T))
    put('ص.i',[bar(0,160),stem(106,T-10),lp(140+20*b)],140+20*b+lw+88,(420,T)); put('ص.m',[bar(0,140+20*b+lw+80),stem(106,T-10),lp(140+20*b)],140+20*b+lw+90,(420,T))
    for f,x in (('',96),('.f',96),('.i',110),('.m',110)):
        ad=x+8+lw+(88 if f in('','.i') else 92); left=x+6*b-V/2; put('ط'+f,[s((x+6*b,0),(x+6*b,AL),b=r),lp(x+8).intersection(box(left,-9,2000,900)),bar(0 if f in('.i','.m') else left,ad if f in('.f','.m') else x+60)],ad,(x+300,T))
    ay=T+92+26*b; am=132+6*b
    put('ع',[s((420+W/2,ay-14),(330,ay+6,60),(182,ay,150),(182,am,130),(452+W/2,am),t=[.7,.98,1,1,1,.8]),s((320,am),(lx,am-6,180),*low[1:],t=lt)],598,(290,ay+h))
    ai=T+22+16*b; put('ع.i',[s((412+W/2,ai-12),(320,ai+6,60),(150+8*b,ai,150),(150+8*b,h,130),(440+W/2,h),t=[.7,.98,1,1,1,1]),bar(0,260)],474+W/2,(276,T+46+16*b))
    tri=lambda x:s((x,h-6-20*b),(x-126-W*.9,T-h+12+34*b,100),(x+126+W*.9,T-h+12+34*b,100),closed=True,t=1-.12*b).intersection(box(-50,0,900,900))
    put('ع.m',[tri(222+W*.8),bar(0,444+W*1.6)],444+W*1.6,(222+W*.8,T+10+24*b)); put('ع.f',[tri(290+W/2),bar(250,490+W),s((300,h),(lx,h,150),(lx,DH-26,215),(420,DH-28,160),(572,DH+8),t=lt)],490+W,(290+W/2,T+10+24*b))
    eb,et=188+32*b,T+82+34*b; fl,fr=512-W/3,728+W/2
    put('ڡ',[loop(fl,fr,eb,et,118),s((fr,et-108),(fr,h,165),*boat,b=r,t=[1]+bt)],fr+86,((fl+fr)/2,et+h)); put('ڡ.f',[loop(430,648+W,h,wt),bar(400,738+W),s((600,h),*boat,b=r,t=bt)],738+W,(539+W/2,T))
    q8=318+W*.8
    put('ڡ.i',[loop(104,q8,eb,et,118),s((q8,et-108),(q8,h,165),(-8,h))],q8+88,(211+W*.4,et+h)); put('ڡ.m',[loop(100,320+W,h,wt),bar(0,420+W)],420+W,(210+W/2,T))
    qb=[loop(nr-220-W/2,nr,h,wt),s((nr,wt-110),*bowl,b=r,t=tip)]; put('ٯ',qb,nr+88,(nr-110-W/4,T)); put('ٯ.f',qb+[bar(nr,nr+96)],nr+96,(nr-110-W/4,T))
    at,ac=AL+14,AL-98-4*b; kt=[.8,1,1,1,1]
    gf=lambda x:s((x+162,at+110+34*b),(x-14,at+8+34*b),t=[.7,.84])
    for q in 'کگ':
        e=lambda x:gf(x) if q=='گ' else None
        put(q,[s((794,at),(596,ac,34),(752+W/3,236,190),(752+W/3,h,170),*boat,b=r,t=kt+[1,1,1,.94,.6]),e(596)],838+W/3)
        put(q+'.f',[s((678,at),(480,ac,34),(652,h,170),(780,h),t=kt),bar(320,780),s((700,h),*boat,b=r,t=bt),e(480)],780)
        put(q+'.i',[s((358,at),(160,ac,34),(316+W/3,236,190),(316+W/3,h,170),(-8,h),t=kt),e(160)],404+W/3); put(q+'.m',[s((288,at),(90,ac,34),(262,h,170),(390,h),t=kt),bar(0,390),e(90)],390)
    put('ل',[nun(AL)],nr+90); put('ل.f',[nun(AL),bar(nr,nr+90)],nr+90); put('ل.i',[s((-8,h),(120,h,120),(120,AL),b=r)],210+10*b); put('ل.m',[bar(0,216),s((110,h),(110,AL),b=r)],216)
    mt=T-h-16; mm=s((300,h),(106+8*b,h,150),(106+8*b,-244),b=r,t=[1,1,1,.92,.7])
    put('م',[loop(192,406+W,h,mt,116),mm],492+W); put('م.f',[loop(192,406+W,h,mt,116),mm,bar(300,498+W)],498+W)
    put('م.i',[loop(98,312+W,h,mt,116),bar(0,200)],398+W); put('م.m',[loop(94,308+W,h,mt,116),bar(0,402+W)],402+W)
    put('ه',[loop(98+8*b,328+W,h,wt+8,128),s((128,T+92+16*b),(212,T-28-24*b),t=[.86,1])],416+W,(210,T+60)); hs=290+W
    put('ه.f',[s((hs,h),(hs,T+94),b=r),s((hs,T-20-22*b),(98+8*b,T-62-10*b,115),(98+8*b,h,130),(hs,h)),bar(hs,hs+122)],hs+122)
    hr=514+W*1.5
    put('ه.i',[s((182,T+124+44*b),(340,T+84+38*b,80),(hr,T+36+30*b,165),(hr,h,150),(-8,h),t=[.82,1,1,1,1]),loop(156,366+W*.7,h,T-86-6*b,106)],hr+88)
    put('ه.m',[loop(104,326+W,h,wt),bar(0,494+W),s((104+4*b,h),(104+4*b,-150-34*b,115),(296+W,-150-34*b,110),(384+W,h))],494+W)
    xl=438+W; la=[s((xl,AL),(xl,h,175),(110,h),a=r),s((66,AL+40),(290,h),t=1).intersection(Polygon([(-50,0),(900,0),(900,AL+190),(-50,AL-32)]))]
    put('لا',la,xl+90); put('لا.f',la+[bar(xl-120,xl+90)],xl+90)
    for q,(z,n,up) in {'ب':('ٮ',1,-1),'پ':('ٮ',3,-1),'ت':('ٮ',2,1),'ث':('ٮ',3,1),'ن':('ں',1,1),'ج':('ح',1,-1),'چ':('ح',3,-1),'خ':('ح',1,1),'ذ':('د',1,1),'ز':('ر',1,1),'ژ':('ر',3,1),'ش':('س',3,1),'ض':('ص',1,1),'ظ':('ط',1,1),'غ':('ع',1,1),'ف':('ڡ',1,1),'ق':('ٯ',2,1)}.items():
        for f in('','.i','.m','.f'):
            y=z+f
            if q=='ن' and f in('.i','.m'): y='ٮ'+f
            if q=='ق' and f in('.i','.m'): y='ڡ'+f
            if y not in G: continue
            g,ad,u,d=G[y]; c=u if up>0 else d; k=dots(n,*c,up)
            if q in 'جچ' and f in('','.f'): top=(0 if f else 12); zz=(top-DH-h-24)/(4.07*DR) if q=='چ' else .96-.04*b; k=A.scale(k,zz,zz,origin=(c[0],c[1])); k=A.translate(k,0,((DH+h)/2 if q=='ج' else top-DR*1.06*zz)-c[1])
            G[q+f]=(U([g,k]),ad,u,d)
    for f in('.i','.m'): g,ad,u,d=G['ٮ'+f]; G['ی'+f]=(U([g,dots(2,*d,-1)]),ad,u,d)
    for q in 'پتثی':          # room for pairs of dots
        for f in('.i','.m'):
            g,ad,u,d=G[q+f]; e=22+20*b; G[q+f]=(U([A.translate(g,e),bar(0,60)]+([box(ad-20,0,ad+2*e+8,H)] if f=='.m' else [])),ad+(2*e if f=='.m' else e),u,d)
    c=130; m=AL+50+18*b; put('آ',[s((c,0),(c,AL-58),b=r),s((c-128,m-16),(c-62,m+40,70),(c+58,m-20,70),(c+128,m+36),t=[.5,.86,.86,.5])],260)
    # numbers
    f=F-h; st=s((88,F),(118,F-190,170),(118+4*b,0),a=r); clip=box(-90,0,900,F+60)
    put('۰',[loop(104,240+W*1.5,208-20*b,342+20*b,80)],344+W*1.5); put('۱',[st],210)
    j=F-196-10*b
    put('۲',[st,s((110,j),(322+W,j,150),(322+W,F),b=r,t=[1,1,1,.86])],408+W); put('۳',[st,s((110,j),(388+W*2.7,j,145),(388+W*2.7,F),b=r,t=[1,1,1,.86]),s((251+W*1.4,j),(251+W*1.4,F-14),b=r)],474+W*2.7)
    k=F-240-16*b; put('۴',[st,s((424+W*1.5,f-6),(330,f+6,60),(236+40*b,f,120),(236+40*b,k,110),(436+W*1.5,k),t=[.7,.98,1,1,1,.8]),s((110,k),(330,k))],472+W*1.5)
    put('۵',[s((254,f+24,150),(438+W/2,210,140),(438+W/2,h,116),(306,h,60),(254,h+76+10*b,26),(202,h,60),(70-W/2,h,116),(70-W/2,210,140),closed=True)],508)
    put('۶',[s((366+W/2,f-6),(270,f+6,60),(114,f,145),(114,k,130),(300,k),t=[.7,.98,1,1,1]),s((240,k),(388+W/2,k+4,34),(262,180,120),(216,-60)).intersection(clip)],432+W/2)
    v7=U([s((36,F+50),(182,240,190),(234,-50)),s((430,F+50),(284,240,190),(230,-50))]).intersection(box(-90,0,900,F))
    put('۷',[v7],464); put('۸',[A.scale(v7,1,-1,origin=(0,F/2))],464)
    put('۹',[loop(98+6*b,312+W,k,f,118),s((312+W,F-150),(312+W,220,170),(340+W,-40)).intersection(clip)],408+W)
    for q in '۰۱۲۳۴۵۶۷۸۹': g,ad,*_=G[q]; e=8; G[q]=(A.translate(g,e),ad+2*e,None,None); G[q+'.t']=(A.translate(g,(530-ad)/2),530,None,None)
    G['kash']=(bar(0,30+26*b).union(box(0,0,38+26*b,H)),30+26*b,None,None)
    # marks
    r=DR*1.03; cm=lambda y:[dot(100,y+r),s((82,y+r),(74,y+r+92,60),(160,y+r+136),t=[.86,.74,.4])]
    put('.',[dot(94,r)],188); put(':',[dot(94,r),dot(94,T-r)],188); put('،',cm(0),216); put('؛',cm(170+30*b)+[dot(100,r)],216); put('٫',cm(-50),200); put('٬',[A.rotate(A.translate(U(cm(0)),0,F-150),180,origin=(104,F-70))],200)
    put('!',[dot(100,r),s((100,2*r+60),(100,AL))],200); put('؟',[dot(210,r),s((376+W/2,AL-h-14),(280,AL-h+4,60),(92,AL-h,160),(92,AL-225,150),(210,AL-385,150),(210,2*r+56),t=[.7,1,1,1,1,1])],410+W/2)
    ch=lambda x:s((x+130,410),(x,235),(x+130,60),t=.8); put('«',[ch(66),ch(206+W/2)],400+W/2); put('»',[A.scale(U([ch(66),ch(206+W/2)]),-1,1,origin=(200+W/4,0))],400+W/2)
    pr=s((210,AL+30),(96,AL-110,190),(96,-10,190),(210,-150),t=.86); put('(',[pr],270); put(')',[A.scale(pr,-1,1,origin=(135,0))],270)
    put('-',[box(50,210,300,210+H)],350); put('/',[s((50,-80),(330,AL+20),t=.86)],380); put('ـ',[bar(0,200)],200)
    return G
