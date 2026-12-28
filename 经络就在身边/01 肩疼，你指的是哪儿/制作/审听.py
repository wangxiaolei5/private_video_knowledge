from pathlib import Path
import os,sys
D=Path(__file__).resolve().parent
os.chdir(D.parents[2]/'AI配音')
exec(Path('asr_check.py').read_text('utf8').split('root=Path(')[0])
for f in sorted((D/'分句').glob('*.wav')):
 if len(sys.argv)>1 and str(int(f.stem)) not in sys.argv[1:]:continue
 y,r=sf.read(f);print(f.stem,round(len(y)/r,2),recog(y,r),flush=True)
