"""python scripts/package.py OUT.zip : the download package, fonts and licence only"""
import sys,os,zipfile
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with zipfile.ZipFile(sys.argv[1],'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for d in('ttf','otf','webfonts'):
        for f in sorted(os.listdir(f'{ROOT}/fonts/{d}')): z.write(f'{ROOT}/fonts/{d}/{f}',f'Nevisar/{d}/{f}')
    z.write(f'{ROOT}/OFL.txt','Nevisar/OFL.txt')
