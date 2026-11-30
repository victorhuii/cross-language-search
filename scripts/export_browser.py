from pathlib import Path
import argparse,pickle,json,hashlib,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from retrieval import STOP,tokens,expand
p=argparse.ArgumentParser();p.add_argument('--checkpoint',type=Path,required=True);a=p.parse_args();raw=a.checkpoint.read_bytes();index,table=pickle.loads(raw)
out=ROOT/'browser/data';out.mkdir(exist_ok=True)
def bucket(s):
 h=2166136261
 for b in s.encode():h=((h^b)*16777619)&0xffffffff
 return f'{h&255:02x}'
ids=list(index.documents);positions={k:i for i,k in enumerate(ids)};shards={f'{i:02x}':{} for i in range(256)};digests={}
def write(name,obj):
 b=json.dumps(obj,separators=(',',':'),ensure_ascii=True).encode();(out/name).write_bytes(b);digests[name]=hashlib.sha256(b).hexdigest()
for term,posting in index.index.items():shards[bucket(term)][term]=[v for k,tf in posting.items() for v in (positions[k],tf)]
for key,obj in shards.items():write('p'+key+'.json',obj)
for start in range(0,len(ids),256):write('d'+str(start//256)+'.json',{str(i):{'document_id':ids[i],'excerpt':index.documents[ids[i]][:450],'source_link':'https://en.wikipedia.org/?curid='+ids[i]} for i in range(start,min(start+256,len(ids)))})
translation={g:sorted(es.items(),key=lambda x:(-x[1],x[0]))[:3] for g,es in table.items()}
meta=dict(source_sha256=hashlib.sha256(raw).hexdigest(),ids=ids,lengths=[index.length[k] for k in ids],average=index.average,translation=translation,stop=sorted(STOP),casefold={chr(i):chr(i).casefold() for i in range(0x110000) if chr(i).casefold()!=chr(i).lower()},digests=digests)
(ROOT/'browser/model.json').write_text(json.dumps(meta,separators=(',',':'),ensure_ascii=True))
queries=['wirtschaft und gold','gesundheit wasser','computer wissenschaft','deutschland politik','schule universität','energie umwelt','der die das','Straße GOLD','qzxunknown','日本 語','bank geld','transport auto']
cases=[]
from collections import Counter
for q in queries:
 for method in ('translation','lexical'):
  weights=expand(q,table) if method=='translation' else Counter(tokens(q));cases.append(dict(query=q,method=method,ranking=index.search(weights)))
(ROOT/'browser_tests/parity.json').write_text(json.dumps(dict(source_sha256=meta['source_sha256'],cases=cases),separators=(',',':')))
(out/'LICENSE.txt').write_text('Wikipedia-derived excerpts and index data: CC BY-SA 4.0. Contributors credited through each source article link (with article history). Text is historical, lowercased/tokenized and excerpts shortened. https://creativecommons.org/licenses/by-sa/4.0/ . Source collection: https://github.com/sajal2692/data-science-portfolio/tree/main/data/clir . Application code is independently implemented; Wikimedia does not endorse this app. Raw parallel text and qrels are not included.\n')
print('Exported',len(ids),'documents,',len(digests),'segments and',len(cases),'independent reference queries')
