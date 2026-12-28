from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from urllib.parse import unquote,urlparse
from pathlib import Path
import mimetypes,re
root=Path('../成片').resolve()
class Handler(BaseHTTPRequestHandler):
 def do_GET(self):
  u=unquote(urlparse(self.path).path).lstrip('/') or "性命圭旨·全书讲读.html"
  f=(root/u).resolve()
  if f.parent!=root or not f.is_file():return self.send_error(404)
  size=f.stat().st_size
  ran=re.match(r'bytes=(\d+)-(\d*)',self.headers.get('Range',''))
  a,b=(int(ran[1]),int(ran[2] or size-1)) if ran else (0,size-1)
  self.send_response(206 if ran else 200)
  if ran:self.send_header('Content-Range',f'bytes {a}-{b}/{size}')
  self.send_header('Accept-Ranges','bytes')
  self.send_header('Content-Type',mimetypes.guess_type(f.name)[0] or 'application/octet-stream')
  self.send_header('Content-Length',str(b-a+1))
  self.end_headers()
  try:
   with open(f,'rb') as inp:
    inp.seek(a)
    while a<=b:
     data=inp.read(min(65536,b-a+1))
     if not data:break
     self.wfile.write(data);a+=len(data)
  except OSError:pass
ThreadingHTTPServer(('127.0.0.1',49135),Handler).serve_forever()
