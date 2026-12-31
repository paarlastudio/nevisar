"""Build without make, for Windows: python scripts/build_local.py
Writes the same files as `make build` (fonts/ttf, fonts/otf, fonts/webfonts)."""
import os,sys,subprocess
from concurrent.futures import ThreadPoolExecutor
from fontTools.ttLib import TTFont,newTable
from fontTools.ttLib.tables.ttProgram import Program
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def one(a):
    style,kind=a; out=f'{ROOT}/fonts/{kind}/Nevisar-{style}.{kind}'; os.makedirs(os.path.dirname(out),exist_ok=True)
    subprocess.run([sys.executable,'-m','fontmake','-u',f'{ROOT}/sources/Nevisar-{style}.ufo','-o',kind,'--output-path',out,'--verbose','ERROR'],check=True)
    f=TTFont(out)
    if kind=='ttf':     # unhinted: smooth at every size
        g=newTable('gasp'); g.version=1; g.gaspRange={0xFFFF:15}; f['gasp']=g; p=newTable('prep'); p.program=Program(); p.program.fromAssembly(['PUSHW[]','511','SCANCTRL[]','PUSHB[]','4','SCANTYPE[]']); f['prep']=p; f['head'].flags|=8
    f.save(out)
    if kind=='ttf': os.makedirs(f'{ROOT}/fonts/webfonts',exist_ok=True); f.flavor='woff2'; f.save(f'{ROOT}/fonts/webfonts/Nevisar-{style}.woff2')
    return out,os.path.getsize(out)
if __name__=='__main__':
    with ThreadPoolExecutor(4) as ex:
        for r in ex.map(one,[(s,k) for s in('Regular','Bold') for k in('ttf','otf')]): print(*r)
