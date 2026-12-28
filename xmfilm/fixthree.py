import subprocess,sys
from score import *
subprocess.run([sys.executable,'-u','tts.py','3'],check=True)
assert ready(3)
d=make(3);synth(3,d);Path('render/03.ok').write_text(str(d['end']));print('fixed 3')
