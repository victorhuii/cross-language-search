import hashlib,json,urllib.request
from datetime import datetime,timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parent
FILES=['devel.docs','devel.queries','devel.qrel','bitext.en','bitext.de']
def main():
 root=ROOT/'runtime/data';root.mkdir(parents=True,exist_ok=True);meta={}
 for name in FILES:
  url='https://raw.githubusercontent.com/sajal2692/data-science-portfolio/main/data/clir/'+name;path=root/name
  if not path.exists():
   with urllib.request.urlopen(url,timeout=60) as response:raw=response.read(64000001)
   if len(raw)>64000000:raise ValueError('Source file exceeds bound')
   path.write_bytes(raw)
  meta[name]=dict(url=url,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),bytes=path.stat().st_size)
 (root/'source.json').write_text(json.dumps(dict(files=meta,cached_utc=datetime.now(timezone.utc).isoformat()),indent=2))
if __name__=='__main__':main()
