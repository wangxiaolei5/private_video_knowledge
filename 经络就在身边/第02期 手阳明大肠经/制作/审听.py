from pathlib import Path
import os
D=Path(__file__).resolve().parent
os.chdir(D.parents[2]/'AI配音')
exec(Path('asr_check.py').read_text('utf-8-sig').split("root=Path(")[0])
for p in sorted(D.glob('分句/S??.wav')):
 print(p.name,recog(*sf.read(p)),flush=True)
