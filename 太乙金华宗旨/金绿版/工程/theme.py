from pathlib import Path
path=Path('guide.py')
s=Path('../../工程/guide.py').read_text(encoding='utf8')
tones={'#193b36':'#073522','#a43d2b':'#085738','#d4cbb5':'#c9a650','#626961':'#565937','#f7f3e8':'#fff3ca','#f2eee3':'#fff1c2','#b57848':'#ad7906','#fff5dd':'#ffec94','#ac4126':'#104829','#fed7ab':'#ffd045','#b8ac90':'#b7902d','#0b2726':'#062b19','#b6ae91':'#cc9b23','#eae5d6':'#f8df90','#baad92':'#c79d28','#fffcf3':'#ffe08b','#664b2a':'#6b470f','#f0d19b':'#ffc532','#c5b997':'#b08c22','#061e1cc9':'#042413c9'}
s=s.replace('#172f2c','#052f21').replace("tpl=tpl.replace('@BOOK@'",f"for old,new in {tones!r}.items():tpl=tpl.replace(old,new)\ntpl=tpl.replace(' · 全书白话讲读</title>', ' · 金绿版全书白话讲读</title>')\ntpl=tpl.replace('@BOOK@'").replace("summary=[book+'　十三章白话讲读'","summary=[book+'　十三章白话讲读　金绿版'").replace("'制作说明',","'制作说明','金绿版保留原版旁白、配乐、字幕及分镜时间。片中山水以金黄、松绿重新设色。',")
path.write_text(s,encoding='utf8')
s=Path('../../工程/package.py').read_text(encoding='utf8').replace('太乙金华宗旨·八集成片与抖音发布材料.zip','太乙金华宗旨·金绿版成片与抖音发布材料.zip').replace('本地成片核对','金绿版成片核对').replace('八集均已通过 FFmpeg','逐集核验音轨 SHA-256 和独立字幕文件，均与原版相同。八集均已通过 FFmpeg')
Path('package.py').write_text(s,encoding='utf8')

