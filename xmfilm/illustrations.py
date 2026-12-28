import sys,time
from pathlib import Path
while not Path('pages/375.jpg').exists(): time.sleep(15)
sys.argv=['pages.py']+[str(i) for i in range(114,379) if i not in list(range(225,229))+list(range(311,315)) and not Path('pages/%03d.jpg'%i).exists()]
import pages
