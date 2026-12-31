"""Arabic and Urdu letters, vowel marks and signs of Nevisar, made with the same pen as the Persian (pen.py)."""
import pen
from pen import *
def draw():
    V,H,h,DR,b=pen.V,pen.H,pen.h,pen.DR,pen.B; W=30*b; G=pen.G; P=pen.put; r='r'; lx=94+12*b
    def mk(n,sh): G[n]=(U(sh).buffer(4).buffer(-8).buffer(4),0,None,None)
    # vowel marks: drawn round x=0, lower edge at y=0
    k=.66-.1*b; m1=1-.3*b; mt=lambda *t:[q*m1 for q in t]; dash=lambda y,x=0:s((x+88,y+66),(x-88,y+8),t=[.56,k,.5])
    bend=lambda x,y,z=1:s((x+38*z,y+62*z),(x+46*z,y+130*z,44*z),(x-36*z,y+130*z,44*z),(x-36*z,y+48*z,40*z),(x+38*z,y+48*z,34*z),(x+30*z,y+6*z,30*z),(x-62*z,y-34*z),t=mt(.52,.52,.54,.54,.54,.5,.36))
    mk('fatha',[dash(0)]); mk('fathatan',[dash(0),dash(86+16*b)]); mk('damma',[bend(8,40)]); mk('dammatan',[bend(74,40),bend(-78,40)])
    mk('sukun',[(lambda q:q.difference(q.buffer(-V*(.5-.14*b))))(Polygon(path([(-62,0,64),(-62,124,64),(62,124,64),(62,0,64)],True)))])
    mk('shadda',[s((104,130),(98,26,56),(6,26,56),(2,92),t=[.5,.62,.62,.62,.56]),s((2,92),(0,26,56),(-90,26,56),(-98,112),t=[.56,.62,.62,.62,.46])]); mk('supalef',[s((0,0),(0,176),b=r,t=[.6,.66])])
    mk('madda',[s((-128,20),(-62,76,70),(58,16,70),(128,72),t=[.5,.86,.86,.5])]); mk('invdamma',[A.rotate(bend(8,40),180,origin=(0,80))])
    hz=[s((66,150),(30,178,40),(-44,170,56),(-44,82,56),(60,88),t=mt(.6,.7,.72,.72,.66)),s((74,92),(-78,34),t=mt(.68,.58))]; mk('hamza',hz)
    mk('wasla',[s((-116,0),(20,8,40),(108,8,56),(108,112,56),(16,112,56),(6,8),t=.6*m1)]); mk('smalltah',[s((-70,0),(-70,214),b=r,t=.62*m1),s((-70,24),(-10,122,60),(104,122,62),(104,24,62),closed=True,t=.62*m1)])
    mk('smallhigh',[s((86,20),(-20,20,60),(-86,120),t=.62)]); mk('threedots',[pen.dots(3,0,DR,1)]); mk('noonmark',[s((74,88),(70,6,56),(-70,6,56),(-74,76),t=[.6,.6,.6,.4]),dot(0,104,.62)])
    top=lambda g,x:max(g.intersection(box(x-120,-400,x+120,1200)).bounds[3],pen.T)
    low=lambda g,x:min(g.intersection(box(x-120,-600,x+120,1200)).bounds[1],0)
    def add(n,base,mark,x,over=True,gap=34,z=1):
        g,ad,*q=G[base]; m=A.scale(G[mark][0],z,z,origin=(0,0)); y=top(g,x)+gap+8*b if over else low(g,x)-gap-8*b-m.bounds[3]; G[n]=(U([g,A.translate(m,x,y)]),ad,None,None)
    ax={'':100,'.f':100}
    # ی forms, then letters made from them
    dt=lambda n,y:pen.dots(2,n,y,-1)
    for f in('','.f'):
        G['ى'+f]=G['ی'+f]; g,ad,*_=G['ی'+f]; G['ي'+f]=(U([g,dt(340,g.bounds[1]-44-DR)]),ad,None,None)
        add('ئ'+f,'ی'+f,'hamza',(480 if not f else 210)+W/2); add('ة'+f,'ه'+f,'fatha',0); g,ad,*_=G['ه'+f]; x=(212+W/2) if not f else 200+W/2; G['ة'+f]=(U([g,pen.dots(2,x,g.bounds[3]+40+DR,1)]),ad,None,None)
        add('ؤ'+f,'و'+f,'hamza',214+W/2); add('أ'+f,'ا'+f,'hamza',100); add('إ'+f,'ا'+f,'hamza',100,False); add('ٱ'+f,'ا'+f,'wasla',100)
        add('ڈ'+f,'د'+f,'smalltah',190); add('ڑ'+f,'ر'+f,'smalltah',250+W/2)
    m0=AL+50+18*b; P('آ.f',[s((230,h),(100,h,135),(100,AL-58),b=r),A.translate(G['madda'][0],100,AL-2)],224)
    for f in('.i','.m'): G['ى'+f]=G['ٮ'+f]; G['ي'+f]=G['ی'+f]; add('ئ'+f,'ٮ'+f,'hamza',112); add('ٹ'+f,'ٮ'+f,'smalltah',118); G['ں'+f]=G['ٮ'+f]; G['ک_']=G['ک.i']; G['ك'+f]=G['ک'+f]
    add('ٹ','ٮ','smalltah',400); add('ٹ.f','ٮ.f','smalltah',380); del G['ک_']
    boat=[(88+12*b,h,175),(88+12*b,T-32)]; bt=[1,1,1,1,1,.94,.6]; sk=A.translate(A.scale(G['hamza'][0],1.25,1.25,origin=(0,0)),392,230+30*b)
    P('ك',[s((722,AL),(722,h,175),*boat,a=r,b=r,t=[1]+bt),sk],810+12*b); P('ك.f',[s((640,h),(300,h),*boat,b=r,t=bt),s((640,0),(640,AL),b=r),bar(600,740),sk],740)
    for f in('','.i','.m','.f'): x={'':470,'.i':250,'.m':200,'.f':350}[f]; g,ad,*_=G['ک'+f]; G['ݣ'+f]=(U([g,A.translate(A.scale(pen.dots(3,0,0,1),.86,.86,origin=(0,0)),{'':400,'.i':-6,'.m':-60,'.f':280}[f],AL-120 if f in('','.f') else AL-70)]),ad,None,None)
    for f in('.i','.m'):       # the dots stand right of the arm when there is no room on the left
        g,ad,*_=G['ک'+f]; G['ݣ'+f]=(U([A.translate(g,120),bar(0,150),A.translate(A.scale(pen.dots(3,0,0,1),.86,.86,origin=(0,0)),64-10*b,AL-300)]+([bar(ad,ad+120)] if f=='.m' else [])),ad+120,None,None)
    # ہ ھ ے
    G['ہ']=G['ه']; G['ہ.f']=G['ه.f']; hk=lambda x:s((x-46,-62),(x+40,-62,40),(x+40,-150,70),(x-66,-196),t=[.5,.66,.66,.36])
    P('ہ.i',[s((-8,h),(214+W,h,120),(214+W,T-60,90),(70,T+38),t=[1,1,1,.8]),hk(130)],304+W+6*b); am=330+60*b; P('ہ.m',[bar(0,am),s((44,h),(am/2,T-14,70),(am-44,h),t=.86),hk(am/2)],am)
    hr=514+W*1.5; hi=lambda sh:sh+[s((182,T+124+44*b),(340,T+84+38*b,80),(hr,T+36+30*b,165),(hr,h,150),(150,h),t=[.82,1,1,1,1]),loop(156,366+W*.7,h,T-86-6*b,106)]
    P('ھ',hi([]),hr+88); P('ھ.i',hi([bar(0,200)]),hr+88); P('ھ.m',hi([bar(0,hr+90)]),hr+90); P('ھ.f',hi([bar(200,hr+90)]),hr+90)
    P('ے',[s((566+W,T-8),(470,T+14,60),(330,T+4,130),(330,120,130),(600+W,70,60),(560+W,h,60),(92+8*b,h,120),(92+8*b,-150,120),(600+W,-150),t=[.7,.96,1,1,1,1,1,1,1.04,.8])],690+W,None,None)
    P('ے.f',[s((420+W,h),(92+8*b,h,120),(92+8*b,-166-8*b,130),(560+W,-166-8*b),t=[1,1,1,1.04,.8])],420+W)
    P('ء',[A.translate(A.scale(G['hamza'][0],1.7,1.7,origin=(0,0)),190,-10)],372)
    # لا with the marks of ا
    for n_,m,o in(('لأ','hamza',1),('لإ','hamza',0),('لآ','madda',1),('لٱ','wasla',1)):
        for f in('','.f'): add(n_+f,'لا'+f,m,96 if o else 130,bool(o),gap=26)
    # figures and signs
    for q,o in zip('٠١٢٣٧٨٩','۰۱۲۳۷۸۹'): G[q]=G[o]; G[q+'.t']=G[o+'.t']
    G['٠']=(dot(130,250,1.15),260,None,None); F=pen.F; f=F-h
    P('٤',[s((330+W,f-4),(250,f+6,60),(110,f,120),(110,330,110),(270+W,316,20),(100,300,110),(96,h,130),(350+W,h+8),t=[.74,1,1,1,1,1,1,1,.8])],410+W)
    P('٥',[loop(100,372+W,70,F-90,170)],472+W); P('٦',[s((60,F-16),(110,f,60),(330+W,f,150),(330+W,300,120),(356+W,0),t=[.84,1,1,1,1])],440+W)
    for q in('٠','٤','٥','٦'): g,ad,*_=G[q]; tw=530; G[q+'.t']=(A.translate(g,(tw-ad)/2),tw,None,None)
    G['۔']=(box(44,0,250,H),294,None,None); G['٪']=(U([dot(120,F-110),dot(420+W,110),s((130,-10),(410+W,F+10),t=.86)]),540+W,None,None); G['؉']=(U([dot(120,F-110),dot(420+W,110),dot(580+W,110),s((130,-10),(410+W,F+10),t=.86)]),700+W,None,None)
    G['؍']=(s((44,-90),(360,F-60),t=.8),404,None,None); st=[A.rotate(box(180-V*.42,250,180+V*.42,420),q,origin=(180,250)) for q in(0,72,144,216,288)]; G['٭']=(U(st),360,None,None)
    br=[s((270,AL+40),(120,AL-90,190),(120,-10,190),(270,-140),t=.84),s((330,AL-60),(210,AL-150,130),(210,60,130),(330,-40),t=.6),dot(120,300,.9)]; G['﴿']=(A.scale(U(br),-1,1,origin=(190,0)),380,None,None); G['﴾']=(U(br),380,None,None)
    c=(300,T/2+30); G['◌']=(U([Polygon(path([(c[0]+190*np.cos(q)-17,c[1]+190*np.sin(q)-17,16),(c[0]+190*np.cos(q)+17,c[1]+190*np.sin(q)-17,16),(c[0]+190*np.cos(q)+17,c[1]+190*np.sin(q)+17,16),(c[0]+190*np.cos(q)-17,c[1]+190*np.sin(q)+17,16)],True)) for q in np.arange(12)*np.pi/6]),600,None,None)
