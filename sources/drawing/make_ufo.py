"""make_ufo.py : writes sources/Nevisar-Regular.ufo and sources/Nevisar-Bold.ufo from the drawings.
Run it only after changing pen.py, latin.py or arabic.py; the UFO files are the sources fontmake builds from."""
import sys,os,unicodedata,shutil,hashlib,pickle,numpy as np
from concurrent.futures import ProcessPoolExecutor
from fontTools.pens.recordingPen import RecordingPen
from fontTools.agl import UV2AGL
from ufoLib2 import Font
from ufoLib2.objects import Anchor,Component
from shapely.ops import unary_union as U
from shapely import affinity as A
import pen,latin,arabic,outline
HERE=os.path.dirname(os.path.abspath(__file__)); UPM=2000; K=UPM/880; VERSION=(1,0); URL='https://github.com/paarlastudio/nevisar'
FORM={'.i':'.init','.m':'.medi','.f':'.fina','.t':'.tnum','.w':'.wide','.x':'.xwide'}
ARMARK={0x64B:('fathatan',1),0x64C:('dammatan',1),0x64D:('fathatan',0),0x64E:('fatha',1),0x64F:('damma',1),0x650:('fatha',0),0x651:('shadda',1),0x652:('sukun',1),0x653:('madda',1),0x654:('hamza',1),0x655:('hamza',0),0x656:('supalef',0),0x658:('noonmark',1),0x615:('smalltah',1),0x670:('supalef',1),0x6DB:('threedots',1)}
PRE='ÀÁÂÃÄÅÇÈÉÊËÌÍÎÏÑÒÓÔÕÖÙÚÛÜÝàáâãäåçèéêëìíîïñòóôõöùúûüýÿĀāĂăĄąĆćĊċČčĎďĒēĖėĘęĚěĞğĠġĢģĪīĮįİĶķĹĺĻļĽľŃńŅņŇňŐőŔŕŘřŚśŞşŠšŤťŪūŮůŰűŲųŴŵŶŷŸŹźŻżŽžȘșȚțẀẁẂẃẄẅỲỳ'
def name(k):
    if k=='kash': return None
    base,suf=(k[:-2],FORM[k[-2:]]) if k[-2:] in FORM else (k,''); u=[ord(c) for c in base]
    n=UV2AGL.get(u[0]) if len(u)==1 else None
    if u[0]>0x500 or n is None or n.startswith('afii'): n='uni'+''.join(f'{x:04X}' for x in u)
    return n+suf
CACHE=os.path.join(HERE,'__pycache__','outlines.pickle')
def key(geo): return hashlib.sha1(geo.wkb+open(outline.__file__,'rb').read()).hexdigest()
def fitted(geo): p=RecordingPen(); outline.draw(geo,p,K,1); return p.value
def straight(v):
    "long lines that lean by one or two units are made exactly upright or level"
    out=[]; last=start=None
    for op,a in v:
        if op=='moveTo': start=a[0]
        if op=='lineTo' and a[0]!=start:
            x,y=a[0]; dx,dy=abs(x-last[0]),abs(y-last[1]); a=((last[0],y) if 0<dx<4 and dy>60 else (x,last[1]) if 0<dy<4 and dx>60 else (x,y),)
        out.append((op,a)); last=a[-1] if a else last
    return out
def make(style,ex,done):
    pen.weight(style); G=pen.draw(); LA=latin.draw(); arabic.draw(); b=pen.B; H=pen.H; X,C,S=latin.XH,latin.CAP,latin.ASC
    # letters with extra line after them, for crowded dots
    for q in 'بپتثیيٹ':
        for f in('.i','.m'):
            g,ad,*_=G[q+f]
            for suf,m in(('.w',1),('.x',2)): e=(30+26*b)*m; G[q+f+suf]=(U([A.translate(g,e),pen.box(-8,0,e+30,H)]),ad+e,None,None)
    fnt=Font(); I=fnt.info; nm={}
    for k in G:
        if k in('kash','caron.alt','comma.top') or (len(k)>3 and k.isascii()): continue
        core=k[:-2] if k[-2:] in('.w','.x') else k; n=name(core); nm[k]=n+FORM[k[-2:]] if core!=k else n
    def new(n,adv,uni=()): g=fnt.newGlyph(n); g.width=round(adv*K); g.unicodes=list(uni); return g
    nd=new('.notdef',500); p=nd.getPen()
    for x0,y0,x1,y1,d in((60,0,440,616,1),(110,50,390,566,-1)): q=[(x0,y0),(x1,y0),(x1,y1),(x0,y1)][::d]; p.moveTo([round(v*K) for v in q[0]]); [p.lineTo([round(v*K) for v in t]) for t in q[1:]]; p.closePath()
    new('space',200,[0x20,0xA0])
    for u in(0x200B,0x200C,0x200D,0x200E,0x200F): new(f'uni{u:04X}',0,[u])
    todo={key(geo):geo for geo,*_ in G.values()}; todo={k:v for k,v in todo.items() if k not in done}
    done.update(zip(todo,ex.map(fitted,todo.values(),chunksize=6)))
    def ink(g,geo): p=RecordingPen(); p.value=done.get(key(geo)) or fitted(geo); p.value=straight(p.value); p.replay(g.getPen())
    an=lambda g,n,x,y:g.anchors.append(Anchor(round(x*K),round(y*K),n))
    isar=lambda k:ord(k[0])>0x600
    for k,n in nm.items():
        geo,adv,*_=G[k]; u=[ord(k)] if len(k)==1 else []; 
        if len(u) and 0x300<=u[0]<=0x328: 
            g=new(n,0,u); ink(g,geo); lowmk=u[0]>=0x326; tag='ogonek' if u[0]==0x328 else 'bottom' if lowmk else 'top'; an(g,'_'+tag,0,0 if lowmk else X)
            if tag!='ogonek': an(g,tag,0,-190 if lowmk else X+178)
            continue
        g=new(n,adv,u); ink(g,geo)
        if isar(k) and k[0] not in 'ـ،؛؟٫٬٪؉؍٭۔٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹':
            c=A.translate(geo,0,0); B=c.bounds; x=(B[0]+B[2])/2 if k[0] not in 'ا' else 100
            if k[0] in 'اآأإٱ' : x=100+0*b
            if k[:2]=='لا' or (k[0]=='ل' and len(k)>1 and k[1] in 'اأإآٱ'): x=330
            elif k[0] in 'ل' and k[-2:] not in('.i','.m'): x=300
            elif k[0] in 'طظ': x=(B[0]+B[2])/2+60
            elif k[0] in 'کگكݣ' and k[-2:] not in('.i','.m'): x=360
            sl=geo.intersection(pen.box(x-95,-600,x+95,1300)); sl=sl if not sl.is_empty else geo; an(g,'aboveAr',x,max(sl.bounds[3],pen.T)+36); an(g,'belowAr',x,min(sl.bounds[1],0)-36)
        elif k in LA and len(k)==1 and k.isalpha():
            t,bx=LA[k]; y=C if k.isupper() else S if k in 'bdfhklđħłþßð' else X; an(g,'top',t,y); an(g,'bottom',bx,0); v=pen.V/2
            if k in 'AaEeIiıUu': an(g,'ogonek',{'A':adv-44-v,'a':adv-66-v,'E':adv-96,'e':adv-150,'U':adv/2+20,'u':adv-66-v}.get(k,adv/2),0)
    # vowel marks
    for u,(m,up) in ARMARK.items():
        geo=G[m][0]; g=new(f'uni{u:04X}',0,[u]); B=geo.bounds; ink(g,geo); an(g,'_aboveAr' if up else '_belowAr',0,B[1] if up else B[3]); an(g,'aboveAr' if up else 'belowAr',0,B[3]+26 if up else B[1]-26)
    ink(new('caronvert',0),G['caron.alt'][0]); ink(new('commaturned',0),G['comma.top'][0]); ink(g:=new('dottedring',600),G['◌'][0]); del fnt['dottedring']
    g=fnt['uni25CC'] if 'uni25CC' in fnt else fnt[name('◌')]; an(g,'aboveAr',300,pen.T/2+30+230); an(g,'belowAr',300,pen.T/2+30-230); an(g,'top',300,pen.T/2+30+230); an(g,'bottom',300,pen.T/2-190); an(g,'ogonek',300,pen.T/2-190)
    # accented letters
    for c in PRE:
        bs,mk=unicodedata.normalize('NFD',c); lo=bs; bs={'i':'ı','j':'ȷ'}.get(bs,bs) if mk not in '\u0328\u0327' else bs; base=fnt[name(bs)]; a={x.name:x for x in base.anchors}; adv=base.width; comp=None
        if c in 'ďľťĽ': dx={'ď':adv+10+30*b,'ľ':round((LA['l'][0]+pen.V/2+44+8*b)*K),'ť':adv-20,'Ľ':round((LA['L'][0]+pen.V/2+72)*K)}[c]; dy=round({'Ľ':C-S,'ť':0}.get(c,0)*K); comp=('caronvert',dx,dy); adv+={'ď':130,'ť':70,'ľ':40}.get(c,0)
        elif c=='ģ': comp=('commaturned',a['top'].x,0)
        elif mk=='\u0327' and c not in 'ÇçŞş': comp=(name('\u0326'),a['bottom'].x,0)
        elif mk=='\u0328': comp=(name(mk),a['ogonek'].x,0)
        elif mk in '\u0326\u0327': comp=(name(mk),a['bottom'].x,0)
        else: comp=(name(mk),a['top'].x,a['top'].y-round(X*K))
        g=fnt.newGlyph(UV2AGL.get(ord(c),f'uni{ord(c):04X}')); g.unicodes=[ord(c)]; g.width=adv; g.components=[Component(name(bs)),Component(comp[0],(1,0,0,1,comp[1],comp[2]))]
        up=mk not in '\u0326\u0327\u0328' ; T0=a['top']; g.anchors=[Anchor(T0.x,T0.y+(round(178*K) if up and c not in 'ďľťĽ' else 0),'top'),Anchor(a['bottom'].x,a['bottom'].y,'bottom')]
    # spacing between letters that do not join: the same clear distance everywhere
    GAP=98 if not b else 90; sf={k:G[k][0].simplify(1.5) for k in nm}; body={k:max(getattr(sf[k],'geoms',[sf[k]]),key=lambda q:q.area) for k in nm}
    AR=[k for k in nm if 0x621<=ord(k[0])<=0x6D2 and k[0] not in 'ـ،؛؟٪٫٬٭٠١٢٣٤٥٦٧٨٩' and k[-2:] not in('.w','.x')]
    for a in [k for k in AR if k[-2:] not in('.i','.m')]:
        for z in [k for k in AR if k[-2:] not in('.m','.f')]:
            lo,hi=-300,190
            for _ in range(7):
                m=(lo+hi)/2; x=-G[z][1]-m; d=min(A.translate(body[z],x).distance(body[a]),A.translate(sf[z],x).distance(sf[a])+40)
                if d>=GAP*(.84 if a[0] in 'اآأإٱ' or z[0] in 'اآأإٱ' else 1): hi=m
                else: lo=m
            hi=max(hi,-190 if a[-2:]!='.f' or a[0] not in 'یىيئ' else -110)
            if abs(hi)>5: fnt.kerning[(nm[a],nm[z])]=round(hi*K)
    ys=np.arange(20,600,20); LT=[k for k in nm if len(k)==1 and (k in 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz')]; pr={}
    for k in LT+['.',',','’','-']:
        L_,R_=[],[]
        for y in ys: q=G[k][0].intersection(pen.box(-300,y-9,1500,y+9)); L_.append(q.bounds[0] if not q.is_empty else 999); R_.append(G[k][1]-q.bounds[2] if not q.is_empty else 999)
        pr[k]=np.array(L_),np.array(R_)
    space=lambda a,z:np.mean(np.minimum(pr[a][1]+pr[z][0],210)[:int((C if (a.isupper() or z.isupper()) else X)/20)]); ref=space('n','n'); capref=space('H','H'); acc={}
    for c in PRE: acc.setdefault(unicodedata.normalize('NFD',c)[0],[]).append(fnt[UV2AGL.get(ord(c),f'uni{ord(c):04X}')].name)
    for k in LT: fnt.groups['public.kern1.'+k]=[name(k)]+[t for t in acc.get(k,[]) if t not in('dcaron','lcaron','tcaron','Lcaron')]; fnt.groups['public.kern2.'+k]=[name(k)]+acc.get(k,[])
    for a in pr:
        for z in pr:
            if a not in LT and z not in LT: continue
            if a.islower() and z.isupper(): continue
            v=.62*((capref if a.isupper() and z.isupper() else ref)-space(a,z)); mn=np.min(pr[a][1]+pr[z][0]); v=max(v,30-mn,-92)
            if v<-9: fnt.kerning[('public.kern1.'+a if a in LT else name(a),'public.kern2.'+z if z in LT else name(z))]=round(v*K)
    # features
    N=lambda *x:'['+' '.join(nm[i] for i in x if i in nm)+']'; L=[k for k in nm if len(k)==1]; f='languagesystem DFLT dflt;\nlanguagesystem latn dflt;\nlanguagesystem arab dflt;\nlanguagesystem arab URD;\nlanguagesystem arab FAR;\n\n'
    tops='['+' '.join(name(chr(c)) for c in(0x300,0x301,0x302,0x303,0x304,0x306,0x307,0x308,0x30A,0x30B,0x30C))+']'
    f+=f"feature ccmp {{\n  sub i' {tops} by dotlessi;\n  sub j' {tops} by {name('ȷ')};\n}} ccmp;\n\n"
    for t,e in(('init','.i'),('medi','.m'),('fina','.f')): f+=f'feature {t} {{\n'+''.join(f'  sub {nm[k]} by {nm[k+e]};\n' for k in L if k+e in nm and isar(k))+f'}} {t};\n\n'
    f+='feature rlig {\n  lookupflag IgnoreMarks;\n'+''.join(f"  sub {nm['ل'+i]} {nm[a+'.f']} by {nm['ل'+a+o]};\n" for a in 'اأإآٱ' for i,o in(('.i',''),('.m','.f')))+'} rlig;\n\n'
    al=lambda *q:[c+e for c in q for e in('.i','.m')]; W1=al(*'بپتثیيٹ')
    f+='lookup WIDE {\n'+''.join(f"  sub {nm[k]} by {nm[k+'.w']};\n" for k in W1)+'} WIDE;\n\nlookup XWIDE {\n'+''.join(f"  sub {nm[k]} by {nm[k+'.x']};\n" for k in W1)+'} XWIDE;\n\n'
    two=al(*'پیي'); alll=al(*'بپیي')
    f+=f"feature calt {{\n  lookupflag IgnoreMarks;\n  sub {N(*two)}' lookup XWIDE {N('ی.f','ي.f')};\n  sub {N(*alll)}' lookup XWIDE {N('ع.f','غ.f')};\n  sub {N(*al('ب'))}' lookup WIDE {N('ی.f','ي.f')};\n  sub {N(*two)}' lookup WIDE {N('پ.m','ی.m','ي.m')};\n  sub {N(*alll)}' lookup WIDE {N('ح.f','ج.f','چ.f','خ.f')};\n  sub {N(*al(*'تثٹ'))}' lookup WIDE {N('ت.m','ث.m','ٹ.m')};\n}} calt;\n\n"
    f+='feature tnum {\n'+''.join(f'  sub {nm[k]} by {nm[k+".t"]};\n' for k in L if k+'.t' in nm)+'} tnum;\n'
    fnt.features.text=f
    I.familyName='Nevisar'; I.styleName=style; I.styleMapFamilyName='Nevisar'; I.styleMapStyleName=style.lower(); I.postscriptFontName='Nevisar-'+style; I.versionMajor,I.versionMinor=VERSION; I.unitsPerEm=UPM
    I.copyright=f'Copyright 2026 The Nevisar Project Authors ({URL})'; I.openTypeNameLicense='This Font Software is licensed under the SIL Open Font License, Version 1.1. This license is available with a FAQ at: https://openfontlicense.org'; I.openTypeNameLicenseURL='https://openfontlicense.org'
    I.openTypeNameDesigner='Paarla Studio'; I.openTypeNameManufacturer='Paarla Studio'; I.openTypeNameDesignerURL=I.openTypeNameManufacturerURL='https://paarlastudio.com'
    I.ascender=2100; I.descender=-900; I.capHeight=round(C*K); I.xHeight=round(X*K); I.italicAngle=0
    I.openTypeOS2WeightClass=400 if not b else 700; I.openTypeOS2WidthClass=5; I.openTypeOS2Type=[]; I.openTypeOS2VendorID='NONE'; I.openTypeOS2Selection=[7]
    I.openTypeOS2TypoAscender=I.openTypeHheaAscender=2100; I.openTypeOS2TypoDescender=I.openTypeHheaDescender=-900; I.openTypeOS2TypoLineGap=I.openTypeHheaLineGap=0
    I.openTypeOS2WinAscent,I.openTypeOS2WinDescent=2197,1342     # the tallest and deepest point of both weights
    I.postscriptUnderlinePosition=-200; I.postscriptUnderlineThickness=140; I.openTypeHeadCreated='2026/12/31 00:00:00'; I.openTypeGaspRangeRecords=[{'rangeMaxPPEM':65535,'rangeGaspBehavior':[1,3]}]
    fnt.lib['public.openTypeMeta']={'dlng':['Arab','Latn'],'slng':['Arab','Latn']}
    out=os.path.join(HERE,'..',f'Nevisar-{style}.ufo'); shutil.rmtree(out,ignore_errors=True); fnt.lib['public.glyphOrder']=list(fnt.keys()); fnt.save(out); print(style,len(fnt),'glyphs',len(fnt.kerning),'kerning pairs')
if __name__=='__main__':
    done=pickle.load(open(CACHE,'rb')) if os.path.exists(CACHE) else {}
    with ProcessPoolExecutor(8) as ex:
        for st in ('Regular','Bold'):
            make(st,ex,done); os.makedirs(os.path.dirname(CACHE),exist_ok=True); pickle.dump(done,open(CACHE,'wb'))
