"""Latin letters, figures and signs of Nevisar, drawn with the same pen as the Persian (pen.py)."""
import pen
from pen import *
CAP,XH,ASC,DSC=616,462,692,-176
def draw():
    V,H,h,DR,b=pen.V,pen.H,pen.h,pen.DR,pen.B; v=V/2; w=26*b; L=58+v; l0=40+v; G=pen.G; P=pen.put; r='r'; A_={}     # A_: anchors
    xt,xb=XH-h+6,h-6; ct,cb=CAP-h+6,h-6; full=box(-300,-400,2000,1200)
    def put(n,sh,adv,top=None,base=None): P(n,sh,adv); A_[n]=(adv/2 if top is None else top, adv/2 if base is None else base)
    jt,jb=XH-h,h; st=lambda x,t,y=0,cut=r:s((x,y),(x,t-(.26*v if cut else 0)),b=cut)     # jt, jb: level parts that meet a stem
    lo_=lambda a,c:box(min(a,c),0,max(a,c),H*.6); hi_=lambda a,c:box(min(a,c),XH-H*.6,max(a,c),XH)     # level shoulders between a stem and a bowl
    side=lambda g,x0,y0,x1,y1,k:g.difference(Polygon([(x0-(x1-x0)*4,y0-(y1-y0)*4),(x1+(x1-x0)*4,y1+(y1-y0)*4),(x1+(x1-x0)*4+k*2000,y1+(y1-y0)*4),(x0-(x1-x0)*4+k*2000,y0-(y1-y0)*4)]).buffer(0))     # keep a leg on one side of the line it grows from
    O=lambda l,r_,y0=xb,y1=xt,c=190:loop(l,r_,y0,y1,c)
    def dg(x0,y0,x1,y1,lo=None,hi=None,t=1):
        "straight slanting stroke with level ends"
        lo,hi=min(y0,y1) if lo is None else lo,max(y0,y1) if hi is None else hi; d=np.array([x1-x0,y1-y0],float); d*=90/np.hypot(*d); return s((x0-d[0],y0-d[1]),(x1+d[0],y1+d[1]),t=t).intersection(box(-400,lo,2400,hi))
    hb=lambda a,c,y,t=H:box(a,y-t/2,c,y+t/2)
    R=l0+292+w; ad=R+v+40
    # lowercase
    put('o',[O(l0,R)],ad); mb=L+144+w/2; md=l0+144+w/2; put('b',[lo_(L,mb),hi_(L+v-2,mb),st(L,ASC),O(L,L+288+w,jb,jt)],L+288+w+v+40); put('p',[lo_(L,mb),hi_(L+v-2,mb),st(L,XH,DSC),O(L,L+288+w,jb,jt)],L+288+w+v+40)
    rr=l0+288+w; put('d',[lo_(md,rr),hi_(md,rr),O(l0,rr,jb,jt),st(rr,ASC)],rr+v+58,rr/2+20); put('q',[O(l0,rr,jb,jt),st(rr,XH,DSC,None),lo_(md,rr),hi_(md,rr)],rr+v+58)
    ra=l0+262+w; put('a',[s((l0+16,XH-h-58),(l0+52,xt+8*b,110),(ra,xt+8*b,165),(ra,0),t=[.84-.12*b,1-.14*b,1-.08*b,1,1]),s((ra,262-14*b),(l0,262-14*b,118),(l0,jb-8*b,118),(ra-20,jb-8*b,130),(ra,120),t=1-.17*b),lo_((l0+ra)/2,ra)],ra+v+56,(l0+ra)/2+6)
    rc=l0+262+w; c=lambda R_,t,k:s((R_,t-k),(R_-46,t,120),(l0,t,200),(l0,cb,200),(R_-46,cb,120),(R_,cb+k),t=[.84,1,1,1,1,.84])
    put('c',[c(rc,xt,64)],rc+58,(l0+rc)/2+14); m=XH/2-6
    put('e',[s((l0,m),(R-4,m),(R-4,xt,175),(l0,xt,190),(l0,xb,190),(R-40,xb,120),(R-4,h+50),t=[1,1,1,1,1,1,.84])],R+v+34)
    put('f',[s((L+176,ASC-h+4),(L+20,ASC-h+4,130),(L+20,0),t=[.88,1,1,1]),hb(L-66,L+146,XH-h)],L+158)
    put('g',[O(l0,rr,jb,jt),lo_(md,rr),hi_(md,rr),s((rr,XH),(rr,DSC+h,160),(l0+24,DSC+h+6),t=[1,1,1,.84])],rr+v+58)
    arch=lambda x0,x1,cut=None:s((x0,XH-190),(x0,jt,160),(x1,jt,165),(x1,0),t=[.6,.96,1,1,1])
    n=L+268+w; an=L+134+w/2; put('n',[hi_(L+v-2,an),st(L,XH),arch(L,n)],n+v+56); put('h',[hi_(L+v-2,an),st(L,ASC),arch(L,n)],n+v+56,L); put('m',[hi_(L+v-2,L+116+w/2),st(L,XH),arch(L,L+232+w),arch(L+232+w,L+464+2*w)],L+464+2*w+v+56)
    idot=lambda x:dot(x,XH+58+4*b+DR); put('ı',[st(L,XH)],2*L); put('i',[st(L,XH),idot(L+2)],2*L)
    jj=s((L+14,XH),(L+14,DSC+h,120),(L-92,DSC+h+4),a=r,t=[1,1,1,.84]); put('ȷ',[jj],2*L+10,L+14); put('j',[jj,idot(L+16)],2*L+10,L+14)
    put('k',[st(L,ASC),dg(L+6,150-10*b,L+236+w,XH).intersection(box(L,0,900,XH)),side(dg(L+92+8*b,240,L+258+w*1.3,0),L+6,150-10*b,L+236+w,XH,-1)],L+258+w*1.3+v+14,L)
    put('l',[s((L,ASC),(L,h,104),(L+104,h),a=r,t=[1,1,1,.9])],L+128,L)
    put('r',[hi_(L+v-2,L+130),st(L,XH),s((L,XH-190),(L,jt,150),(L+166+w/2,jt-4),t=[.6,.96,1,.9])],L+196+w/2)
    rs=l0+224+w; q=XH/2; sss=lambda R_,T_,mid,k,c1,c2:s((R_-4,T_-k),(R_-46,T_,110),(l0,T_,c1),(l0,mid+14,c1),(R_,mid-14,c2),(R_,cb,c2),(l0+40,cb,110),(l0-6,cb+k),t=[.84,1,1,1,1,1,1,.84])
    put('s',[sss(rs,xt,q,56,120,120)],rs+v+40); put('t',[s((L+20,XH+124),(L+20,h,122),(L+158,h),a=r,t=[1,1,1,.88]),hb(L-62,L+148,XH-h)],L+184,L+40)
    put('u',[lo_(L+134+w/2,n),s((L,XH),(L,jb,160),(n,jb,165),(n,190),a=r,t=[1,1,1,.96,.6]),st(n,XH)],n+v+56)
    def vee(x,W_,top,bot=0,k=1): return U([dg(x,top,x+W_/2,bot+8,bot,top,k),dg(x+W_,top,x+W_/2,bot+8,bot,top,k)])
    vw=312+w*1.4; x0=20+v; put('v',[vee(x0,vw,XH)],vw+2*x0); dx=(vw/2)/(XH-8); put('y',[side(dg(x0,XH,x0+vw/2,8,0,XH),x0+vw/2,8,x0+vw,XH,1),dg(x0+vw,XH,x0+vw/2-dx*(-DSC-8),DSC+16,DSC,XH)],vw+2*x0)
    ww=246+w*1.5; put('w',[vee(x0,ww,XH,0,.96),vee(x0+ww,ww,XH,0,.96)],2*ww+2*x0)
    xw=292+w*1.4; put('x',[dg(x0,XH,x0+xw,0),dg(x0+xw,XH,x0,0)],xw+2*x0); zw=268+w; put('z',[hb(48,48+zw+V*.6,XH-h),hb(44,52+zw+V*.6,h),dg(44+V*.62,h,48+zw,XH-h,0,XH).intersection(box(44,0,48+zw+V*.6,XH))],zw+V*.6+94)
    # capitals
    aw=452+w*1.6; put('A',[A.scale(vee(x0,aw,CAP),1,-1,origin=(0,CAP/2)),hb(x0+aw*.17,x0+aw*.83,176)],aw+2*x0)
    rb=L+272+w; mid=CAP/2+14
    put('B',[st(L,CAP,0,None),s((L,CAP-h),(rb-14,CAP-h,142),(rb-14,mid,142),(L,mid)),s((L,mid),(rb+14,mid,155),(rb+14,h,155),(L,h))],rb+14+v+40)
    RC=l0+388+w; put('C',[c(RC,ct,92)],RC+58,(l0+RC)/2+16); RD=L+372+w; dd=s((L,h),(L,CAP-h),(RD,CAP-h,235),(RD,h,235),closed=True); put('D',[dd],RD+v+42); put('Ð',[dd,hb(6,L+176,CAP/2)],RD+v+42); put('Đ',[dd,hb(6,L+176,CAP/2)],RD+v+42)
    we=250+w; bars=[st(L,CAP,0,None),hb(L,L+we+12,CAP-h),hb(L,L+we-14,CAP/2+8)]; put('E',bars+[hb(L,L+we+16,h)],L+we+58,(L+we)/2+30); put('F',bars,L+we+40)
    RG=RC+6; put('G',[s((RG-6,ct-86),(RG-54,ct,130),(l0,ct,235),(l0,cb,235),(RG,cb,200),(RG,CAP/2-16),t=[.84,1,1,1,1,1,1]),hb(RG-150,RG+v,CAP/2-14)],RG+v+50,(l0+RG)/2+16)
    RH=L+366+w; put('H',[st(L,CAP,0,None),st(RH,CAP,0,None),hb(L,RH,CAP/2+6)],RH+L); put('I',[st(L,CAP,0,None)],2*L)
    rj=30+v+190+w/2; put('J',[s((rj,CAP),(rj,cb,170),(74,cb,120),(30+v*.6,cb+62),t=[1,1,1,1,.84])],rj+L,rj)
    put('K',[st(L,CAP,0,None),dg(L+6,218-10*b,L+334+w,CAP).intersection(box(L,0,900,CAP)),side(dg(L+116+10*b,340,L+354+w*1.3,0),L+6,218-10*b,L+334+w,CAP,-1)],L+354+w*1.3+v+14); put('L',[st(L,CAP,0,None),hb(L,L+we+14,h)],L+we+36,L)
    mw=452+w*2; put('M',[st(L,CAP,0,None),st(L+mw,CAP,0,None),dg(L,CAP,L+mw/2,96,90,CAP,.94).intersection(box(L-v,0,2000,CAP)),dg(L+mw,CAP,L+mw/2,96,90,CAP,.94).intersection(box(0,0,L+mw+v,CAP))],mw+2*L)
    nw=372+w*1.4; put('N',[st(L,CAP,0,None),st(L+nw,CAP,0,None),dg(L,CAP,L+nw,0).intersection(box(L-v,0,L+nw+v,CAP))],nw+2*L)
    RO=l0+440+w; oo=O(l0,RO,cb,ct,240); put('O',[oo],RO+v+40); put('Q',[oo,s((RO-126,146),(RO+6,-24))],RO+v+40)
    pp=lambda y,x:s((L,CAP-h),(x,CAP-h,160),(x,y,160),(L,y)); py=CAP/2-34; put('P',[st(L,CAP,0,None),pp(py,rb+14)],rb+14+v+34); put('R',[st(L,CAP,0,None),pp(py+16,rb+10),dg(L+128,py+10,rb+34+w*.3,0)],rb+34+w*.3+v+22)
    put('Þ',[st(L,CAP,0,None),s((L,CAP-h-104),(rb+14,CAP-h-104,150),(rb+14,150,150),(L,150))],rb+14+v+34)
    RS=l0+302+w; put('S',[sss(RS,ct,CAP/2+4,78,155,160)],RS+v+42); tw=402+w*1.4; put('T',[st(24+tw/2,CAP,0,None),hb(24,24+tw,CAP-h)],tw+48)
    RU=L+360+w; put('U',[s((L,CAP),(L,cb,210),(RU,cb,210),(RU,CAP))],RU+L); put('V',[vee(x0,aw,CAP)],aw+2*x0); cw=348+w*1.7; put('W',[vee(x0,cw,CAP,0,.97),vee(x0+cw,cw,CAP,0,.97)],2*cw+2*x0)
    xw=404+w*1.5; mx=x0+xw/2; ky=(xw/2)/(CAP-244); ys=244+(v-v*np.hypot(1,ky))/ky; arms=U([dg(x0,CAP,mx,244,200,CAP),dg(x0+xw,CAP,mx,244,200,CAP)]); put('X',[dg(x0,CAP,x0+xw,0),dg(x0+xw,CAP,x0,0)],xw+2*x0); put('Y',[arms.intersection(U([box(-99,ys,2000,CAP),box(mx-v,0,mx+v,CAP)])),st(x0+xw/2,262,0,None)],xw+2*x0)
    zw=356+w; put('Z',[hb(50,50+zw+V*.6,CAP-h),hb(44,54+zw+V*.6,h),dg(44+V*.62,h,50+zw,CAP-h,0,CAP).intersection(box(44,0,50+zw+V*.6,CAP))],zw+V*.6+96)
    # special letters
    put('ø',[O(l0,R),dg(l0+18,-34,R-18,XH+34,t=.62)],ad); put('Ø',[oo,dg(l0+36,-40,RO-36,CAP+40,t=.66)],RO+v+40)
    e0=l0+262+w; ec=lambda x,R_:s((x,m),(R_-4,m),(R_-4,xt,160),(x,xt,150),(x,xb,150),(R_-40,xb,120),(R_-4,h+50),t=[1,1,1,1,1,1,.84])
    E2=e0+272+w; put('æ',[s((l0+16,XH-h-52),(l0+52,xt,110),(e0,xt,150),(e0,h),t=[.84,1,1,1,1]),s((e0,264),(l0,264,118),(l0,xb,118),(e0-6,xb,130),(e0,130)),ec(e0,E2)],E2+v+34); put('œ',[O(l0,l0+280+w),ec(l0+280+w,l0+556+2*w)],l0+556+2*w+v+34)
    ax=x0+300+w; put('Æ',[dg(x0,0,ax-6,CAP),st(ax,CAP,0,None),hb(ax,ax+we+8,CAP-h),hb(ax,ax+we-14,CAP/2+8),hb(ax,ax+we+14,h),hb(x0+96,ax,172)],ax+we+56); ox=l0+330+w; put('Œ',[s((ox,CAP-h),(l0,CAP-h,235),(l0,h,235),(ox,h)),st(ox,CAP,0,None),hb(ox,ox+we+8,CAP-h),hb(ox,ox+we-14,CAP/2+8),hb(ox,ox+we+14,h)],ox+we+56)
    put('þ',[lo_(L,mb),hi_(L+v-2,mb),st(L,ASC,DSC),O(L,L+288+w,jb,jt)],L+288+w+v+40); put('ð',[O(l0,R,xb,xt-10),s((l0+60,ASC-6),(R-10,ASC-90,190),(R,XH/2)),s((l0+66,ASC-172),(R-10,ASC-44),t=.62)],ad)
    sz=L+250+w; put('ß',[s((L,0),(L,ASC-h+4,150),(sz-18,ASC-h+4,140),(sz-18,392,120),(L+130,392)),s((L+130,392),(sz+10,392,150),(sz+10,xb,150),(L+86,xb),t=[1,1,1,1,.86])],sz+10+v+40)
    SZ=L+330+w; put('ẞ',[s((L,0),(L,CAP-h+4,190),(SZ-30,CAP-h+4,60),(L+190,350),(L+214,350),(SZ+8,350,160),(SZ+8,cb,160),(L+110,cb),t=[1]*8+[.86])],SZ+8+v+40)
    put('đ',[lo_(md,rr),hi_(md,rr),O(l0,rr,jb,jt),st(rr,ASC),hb(rr-130,rr+v+40,ASC-92,H*.84)],rr+v+58); put('ħ',[hi_(L+v-2,an),st(L,ASC),arch(L,n),hb(L-v-34,L+148,ASC-96,H*.84)],n+v+56); put('Ħ',[st(L,CAP,0,None),st(RH,CAP,0,None),hb(L,RH,CAP/2-30),hb(6,RH+L-6,CAP-136,H*.84)],RH+L)
    put('ł',[s((L+26,ASC),(L+26,h,104),(L+130,h),a=r,t=[1,1,1,.9]),s((L-64,274),(L+116,394),t=.74)],L+154); put('Ł',[st(L+22,CAP,0,None),hb(L+22,L+36+we,h),s((L-54,246),(L+172,390),t=.76)],L+we+58)
    k=.62; sm=lambda n,dx=0:A.scale(G[n][0].buffer(5),k,k,origin=(0,0)); up=CAP-XH*k
    for q,n_ in(('ª','a'),('º','o')): g=A.translate(sm(n_),6,up); put(q,[g],G[n_][1]*k+12)
    # figures
    Z=CAP-h+6; d=lambda n,sh,ad:put(n,sh,ad)
    rz=l0+330+w; d('0',[loop(l0,rz,cb,Z,215)],rz+v+40); d('1',[st(212,CAP,0,None),s((60,CAP-150),(212,CAP-24)).intersection(box(0,0,212+v,CAP))],212+v+62)
    r2=l0+286+w; d('2',[s((l0+4,CAP-160),(l0+4,Z,150),(r2,Z,165),(r2,CAP-262,150),(l0+6,h),t=[.86,1,1,1,1,1]).intersection(box(0,0,900,900)),hb(l0-v*.55,r2+v,h)],r2+v+44)
    d('3',[s((l0,CAP-h-60),(l0+46,Z,110),(r2-12,Z,150),(r2-12,330,130),(l0+110,330),t=[.84,1,1,1,1]),s((l0+110,330),(r2+8,330,155),(r2+8,cb,165),(l0+44,cb,120),(l0-6,cb+66),t=[1,1,1,1,.84])],r2+8+v+42)
    x4=l0+262+w; d('4',[st(x4,CAP,0,None),dg(30+v*1.3,170,x4-10,CAP,132,CAP).intersection(box(30,0,x4+v,CAP)),hb(30,x4+108,170)],x4+124)
    d('5',[hb(l0+30-v,r2-4,CAP-h),s((l0+30,CAP-h),(l0+14,330)),s((l0+14,346),(l0+70,378,70),(r2+8,378,170),(r2+8,cb,170),(l0+40,cb,120),(l0-8,cb+62),t=[1,1,1,1,1,.84])],r2+8+v+42)
    r6=l0+304+w; d('6',[loop(l0,r6,cb,372,165),s((l0,190),(l0,CAP-120,230),(r6-56,CAP-h+2),t=[1,1,1,.88])],r6+v+40); d('9',[A.rotate(U([loop(l0,r6,cb,372,165),s((l0,190),(l0,CAP-120,230),(r6-56,CAP-h+2),t=[1,1,1,.88])]),180,origin=((l0+r6)/2,CAP/2))],r6+v+40)
    d('7',[hb(38,38+320+w,CAP-h),dg(120,0,38+320+w-v*.9,CAP-h,0,CAP).intersection(box(0,0,358+w,CAP))],38+320+w+34); d('8',[loop(l0+14,r6-14,326,Z,150),loop(l0,r6,cb,326,155)],r6+v+40)
    for q in '0123456789': g,ad_,*_=G[q]; tw_=530; G[q+'.t']=(A.translate(g,(tw_-ad_)/2),tw_,None,None)
    # punctuation and signs
    M=CAP/2-10; sq=.8; put(',',[dot(96,DR),s((88,DR),(84,-60),(44,-116),t=[.8,.62,.36])],184); put(';',[dot(96,DR),s((88,DR),(84,-60),(44,-116),t=[.8,.62,.36]),dot(96,XH-DR)],188)
    qx=l0+250+w; put('?',[dot((l0+qx)/2-10,DR),s((l0-4,CAP-h-70),(l0+30,Z,110),(qx,Z,155),(qx,CAP-240,140),((l0+qx)/2-10,290,120),((l0+qx)/2-10,2*DR+54),t=[.8,1,1,1,1,1])],qx+v+34)
    flip=lambda n:A.rotate(G[n][0],180,origin=(G[n][1]/2,XH/2)); put('¡',[flip('!')],G['!'][1]); put('¿',[flip('?')],G['?'][1])
    ap=lambda x:s((x+8,CAP+20),(x,CAP-150),a=r,t=[.94,.66]); put("'",[ap(88)],176); put('"',[ap(88),ap(88+V+58)],176+V+58)
    cq=lambda x,y:U([dot(x,y),s((x-8,y),(x-12,y-DR*1.4),(x-46,y-DR*2.2),t=[.8,.62,.36])]); oq=lambda x,y:A.rotate(cq(x,y),180,origin=(x,y-DR*.6)); gq=DR*2+34; qy=CAP-DR
    put('’',[cq(96,qy)],184); put('‘',[oq(88,qy)],184); put('”',[cq(96,qy),cq(96+gq,qy)],184+gq); put('“',[oq(88,qy),oq(88+gq,qy)],184+gq); put('‚',[cq(96,DR)],184); put('„',[cq(96,DR),cq(96+gq,DR)],184+gq)
    ch=lambda x:s((x+122,400),(x,235),(x+122,70),t=.8); put('‹',[ch(66)],246); put('›',[A.scale(ch(66),-1,1,origin=(123,0))],246)
    put('–',[hb(40,460,236)],500); put('—',[hb(40,860,236)],900); put('_',[hb(0,500,-90)],500); put('·',[dot(94,250)],188); put('•',[loop(118,170+20*b,226,274,60).union(box(110,200,180,300))],290+20*b); put('…',[dot(94,DR),dot(290,DR),dot(486,DR)],580)
    put('[',[s((230,CAP+44),(96,CAP+44),(96,-120),(230,-120),t=.9)],270); put(']',[A.scale(G['['][0],-1,1,origin=(135,0))],270); br=s((236,CAP+44),(140,CAP+44,80),(140,300,60),(60,262,34),(140,224,60),(140,-120,80),(236,-120),t=.86); put('{',[br],280); put('}',[A.scale(br,-1,1,origin=(140,0))],280)
    put('|',[st(110,CAP+80,-140,None)],220); put('\\',[A.scale(G['/'][0],-1,1,origin=(190,0))],380)
    pl=lambda y:[hb(46,434,y),st(240,y+194,y-194,None)]; put('+',pl(M),480); put('−',[hb(46,434,M)],480); put('=',[hb(46,434,M+84+8*b),hb(46,434,M-84-8*b)],480); put('×',[dg(82,M-158,398,M+158),dg(82,M+158,398,M-158)],480); put('÷',[hb(46,434,M),dot(240,M+160,.94),dot(240,M-160,.94)],480)
    lt=s((416,M+186),(76,M),(416,M-186)); put('<',[lt],480); put('>',[A.scale(lt,-1,1,origin=(240,0))],480); put('^',[A.scale(vee(80,300,CAP,CAP-250,.84),1,-1,origin=(0,CAP-125))],460); put('~',[s((56,M-46),(90,M+56,90),(240,M,100),(390,M-56,90),(428,M+46),t=[.86,1,1,1,.86])],484)
    pc=lambda x,y,k=1:A.scale(loop(x,x+130,y,y+168-6*b,75),k,k); th=V*.86/V
    def ring(x,y): g=Polygon(path([(x,y,84),(x,y+276,110),(x+206+w,y+276,110),(x+206+w,y,110)],True)); return g.difference(g.buffer(-V*(.82-.22*b)))
    put('%',[ring(36,CAP-276),ring(394+w*1.6,0),dg(150+w*.6,-10,480+w*1.4,CAP+10,t=.8-.1*b)],636+w*2.8); 
    put('#',[dg(110,0,190,CAP,t=.86),dg(290+w,0,370+w,CAP,t=.86),hb(40,450+w,CAP*.66,H*.88),hb(24,434+w,CAP*.33,H*.88)],476+w)
    put('*',[A.rotate(box(180-V*.4,CAP-150,180+V*.4,CAP+20),q,origin=(180,CAP-140)) for q in(0,72,144,216,288)],360)
    put('$',[G['S'][0],st((l0+RS)/2,CAP+84,CAP-H,None),st((l0+RS)/2,H,-84,None)],G['S'][1]); put('¢',[G['c'][0],st((l0+rc)/2+14,XH+84,XH-H,None),st((l0+rc)/2+14,H,-84,None)],G['c'][1])
    put('€',[A.translate(G['C'][0],54),hb(24,360+w,CAP/2+62+4*b,H*.86),hb(24,336+w,CAP/2-62-4*b,H*.86)],G['C'][1]+50); put('£',[s((390+w,CAP-h-64),(350+w,Z,110),(150,Z,150),(150,h),t=[.84,1,1,1]),hb(50,400+w,h),hb(50,310+w,CAP/2-10)],450+w)
    put('¥',[G['Y'][0],hb(90,G['Y'][1]-90,216,H*.84),hb(90,G['Y'][1]-90,92,H*.84)],G['Y'][1])
    put('&',[s((452+w,300),(400+w,cb,210),(l0,cb,185),(l0,300,150),(300,410,110),(300,Z,120),(104+v*.4,Z,120),(104+v*.4,420,90),(470+w,0),t=[.88]+[1]*8).intersection(box(0,cb-h,900,900))],510+w)
    cR=700; sc=lambda n,z,x,y:A.translate(A.scale(G[n][0].buffer(6),z,z,origin=(0,0)),x,y); big=Polygon(path([(40,-20,330),(40,CAP+20,330),(676,CAP+20,330),(676,-20,330)],True)); rg=big.difference(big.buffer(-V*.62))
    put('©',[rg,sc('C',.55,358-G['C'][1]*.275-6,CAP/2-CAP*.275)],716); put('®',[rg,sc('R',.5,358-G['R'][1]*.25,CAP/2-CAP*.25)],716)
    put('™',[sc('T',.46,20,CAP*.54),sc('M',.46,238,CAP*.54)],260+G['M'][1]*.46); put('@',[s((560+w,60),(500+w,-70+h,150),(l0,-70+h,270),(l0,CAP-h+10,270),(670+w,CAP-h+10,270),(670+w,150,110),(530+w,150,80),(530+w,420),t=.84-.24*b),s((236,160,125),(236,410,125),(530+w,410,125),(530+w,160,125),closed=True,t=.84-.22*b)],670+w+v+36)
    sr=l0+236+w; sk=s((sr-8,CAP-h-54),(sr-50,Z,100),(l0+12,Z,110),(l0+12,CAP-190,90),(l0+96,CAP-236),t=[.8]+[.86-.1*b]*4); put('§',[sk,A.rotate(sk,180,origin=((l0+sr)/2,CAP/2-46)),s((l0,CAP/2-168,110),(l0,CAP/2+76,110),(sr,CAP/2+76,110),(sr,CAP/2-168,110),closed=True,t=.86-.2*b)],sr+v+40)
    put('¶',[st(290+w,CAP,-90,None),st(430+w*2.4,CAP,-90,None),hb(230,430+w*2.4,CAP-h),Polygon(path([(40,CAP,150),(290+w,CAP),(290+w,260),(40,260,150)],True))],430+w*2.4+L); g=Polygon(path([(40,CAP-230,110),(40,CAP,115),(270,CAP,115),(270,CAP-230,115)],True)); put('°',[g.difference(g.buffer(-V*.8))],310)
    # accents: drawn round x=0 above the x-height; zero width as combining marks
    y=XH+62; a9=.8
    AC={'\u0300':[s((-84,y+118),(36,y),t=[a9,.6])],'\u0301':[s((84,y+118),(-36,y),t=[a9,.6])],'\u0302':[s((-104,y),(0,y+104),(104,y),t=.7)],'\u030c':[s((-104,y+110),(0,y+6),(104,y+110),t=.7)],'\u0303':[s((-122,y+24),(-70,y+98,60),(60,y+20,60),(122,y+94),t=[.5,.8,.8,.5])],'\u0304':[hb(-112,112,y+48,H*.74)],
        '\u0306':[s((-104,y+112),(-90,y+22,80),(90,y+22,80),(104,y+112),t=[.66,.8,.66])],'\u0307':[dot(0,y+50)],'\u0308':[dot(-DR*1.34,y+50,.94),dot(DR*1.34,y+50,.94)],'\u030a':[(lambda q:q.difference(q.buffer(-V*(.6-.2*b))))(Polygon(path([(-86-6*b,y-14,86),(-86-6*b,y+158+12*b,86),(86+6*b,y+158+12*b,86),(86+6*b,y-14,86)],True)))],
        '\u030b':[s((10,y+118),(-86,y),t=[a9,.6]),s((130+w*.6,y+118),(34+w*.6,y),t=[a9,.6])],'\u0326':[s((8,-62),(4,-126),(-34,-176),t=[.86,.7,.4])],'\u0327':[s((0,10),(-6,-60),(66,-70,50),(66,-150,50),(-54,-150),t=[.6,.66,.72,.7,.5])],'\u0328':[s((20,10),(-46,-80,60),(-40,-148,50),(56,-146),t=[.6,.7,.72,.5])]}
    for q,sh in AC.items(): put(q,sh,0,0,0)
    G['caron.alt']=(U([s((10,ASC+16),(-4,ASC-142),t=[.86,.5])]),0,None,None)
    G['comma.top']=(A.rotate(AC['\u0326'][0],180,origin=(0,0)).buffer(0),0,None,None); g=G['comma.top'][0]; G['comma.top']=(A.translate(g,0,y-g.bounds[1]),0,None,None)
    for q,c0 in {'`':'\u0300','´':'\u0301','ˆ':'\u0302','ˇ':'\u030c','˜':'\u0303','¯':'\u0304','˘':'\u0306','˙':'\u0307','¨':'\u0308','˚':'\u030a','˝':'\u030b','¸':'\u0327','˛':'\u0328'}.items():
        g=G[c0][0]; x=g.bounds; W_=x[2]-x[0]+80; put(q,[A.translate(g,40-x[0])],W_)
    A_['o']=(ad/2,ad/2); 
    return A_
