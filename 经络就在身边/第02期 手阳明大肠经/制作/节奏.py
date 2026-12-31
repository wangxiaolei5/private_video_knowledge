from pathlib import Path
import json,re
D=Path(__file__).resolve().parent
out=D.parent
def read(n):return (D/n).read_text('utf-8-sig')
def quant(t):return round(24*t)/24
T=list(map(quant,[
 0,2.9,6.35,8.65,11.7,14.77,
 18.35,22,27.32,29.25,34.5,39.4,44.2,
 51.4,55,58.75,62.5,68,74.5,78.9,83.3,
 88,91.65,95.1,98.35,102.65,107.55,111.95,114.75,119.25,126.45,129,
 132.45,138.12,141.52,145,
 157.3,160,167,174,178.1,183.9,188.85,195.35,200.45,
 202.75,207.35,210.8,
 215.55,221.57,226.75,230]))
board=json.loads(read('原分镜.json'))
assert len(T)==52
lines=read('口播底稿.txt').strip().splitlines()
def stamp(t):
 m=round(t*1000)
 return f'00:{m//60000:02}:{m//1000%60:02},{m%1000:03}'
def save(name,s):(out/name).write_text(s,'utf-8-sig')
def slug(j):return 'E02S%02d-SHOT%03d'%(int(board[j-1][2][-2:]),int(board[j-1][3][-3:]))
