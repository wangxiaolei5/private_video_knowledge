from pathlib import Path
import os,sys
ROOT=Path(__file__).resolve().parent
os.chdir(ROOT)
sys.path.insert(0,str(ROOT/'core'))
os.environ.update(HF_HUB_OFFLINE="1",TRANSFORMERS_OFFLINE="1",HF_HUB_DISABLE_TELEMETRY='1',TOKENIZERS_PARALLELISM='false',PYTHONUTF8='1',MPLBACKEND='Agg',NUMBA_CACHE_DIR=str(ROOT/'cache'/'numba'),MPLCONFIGDIR=str(ROOT/'cache'/'matplotlib'))
# Use the machine's available Microsoft VC++ runtime only for this process.
handles=[]
for p in [Path(r'C:\Program Files\Blender Foundation\Blender 5.3\blender.crt'),Path(r'C:\Program Files\JetBrains\PyCharm 2026.3.1\jbr\bin')]:
 if (p/'msvcp140.dll').is_file():
  handles.append(os.add_dll_directory(str(p)))
  break
if os.getenv('INDEX_CPU','1')=='1':
 sys.path.insert(0,str(ROOT/'cpu_fallback'))
handles.append(os.add_dll_directory(str(ROOT/'runtime/Lib/site-packages/sklearn/.libs')))
import transformers.utils.import_utils as optional
# Generation without the optional sklearn assistant, librosa audio decoder or plotting stack.
optional._sklearn_available=False
optional._librosa_available=False

