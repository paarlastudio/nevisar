"""joins.py : every joining side must be full from 0 to H, and every letter must be one piece plus its dots"""
import pen,latin,arabic
from shapely.geometry import box
DOTS={**dict.fromkeys('بجخذزضظغفن',1),**dict.fromkeys('تق',2),**dict.fromkeys('پچثژش',3)}; bad=0; n=0
for w in('Regular','Bold'):
    pen.weight(w); G=pen.draw(); latin.draw(); arabic.draw(); H=pen.H
    for k,(g,ad,*_) in G.items():
        c=k[0]; f=k[1:]; sides=[]
        if f in('.i','.m'): sides.append((0,1))
        if f in('.m','.f') or (k[0]=='ل' and k[-2:]=='.f'): sides.append((ad-1,ad))
        for a,b in sides:
            if k=='ـ' or len(f)<2: continue
            n+=1; q=box(a,1,b,H-1); m=g.intersection(q).area/q.area
            if m<.99: bad+=1; print(w,k,'join at',a,'only',round(m,2))
        if '\u0621'<=c<='\u06cc' and c not in 'ـ،؛؟٫٬ءأإؤئؤةيكٱٹڈڑہھںىݣ٪٭' and not '٠'<=c<='٩' and k[:2] not in ('لأ','لإ','لآ','لٱ'):
            want=1+DOTS.get(c,2 if c=='ی' and f in('.i','.m') else 0)+(1 if c in 'آگ' else 0); got=len(getattr(g,'geoms',[g]))
            if got!=want: bad+=1; print(w,k,'pieces',got,'expected',want)
print(n,'joins checked, faults:',bad)
