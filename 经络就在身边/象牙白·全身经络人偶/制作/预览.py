from pathlib import Path
from PIL import Image
import io,base64,subprocess
import os
os.chdir(Path(__file__).resolve().parent)
subprocess.run(['node_modules/@esbuild/win32-x64/esbuild.exe','viewer.js','--bundle','--minify','--outfile=viewer.min.js'],check=True)
b=io.BytesIO();Image.open('../象牙白·全身.png').save(b,'JPEG',quality=95)
html=Path('template.html').read_text('utf8').replace('POSTER',base64.b64encode(b.getvalue()).decode()).replace('BINARY',base64.b64encode(Path('../象牙白·经络人偶.glb').read_bytes()).decode()).replace('JSBUNDLE',Path('viewer.min.js').read_text('utf8'))
Path('../旋转查看.html').write_text(html,'utf8')
