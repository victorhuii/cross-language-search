from collections import Counter,defaultdict
import hashlib,json,pickle,platform,time
import numpy as np
from retrieval import BM25,tokens,align,expand,quality,record_lines
from lab import ROOT

def main():
 if (ROOT/'runtime/evaluation-ledger.json').exists():raise SystemExit('Evaluation already recorded; use a disclosed separate checkout for replication')
 data=ROOT/'runtime/data';documents={}
 for line in record_lines((data/'devel.docs').read_bytes()):
  key,text=line.split('\t',1)
  if key in documents:raise ValueError('Duplicate document ID')
  documents[key]=text
 print('indexing',len(documents),'documents',flush=True);index=BM25(documents)
 english=record_lines((data/'bitext.en').read_bytes());german=record_lines((data/'bitext.de').read_bytes())
 if len(english)!=len(german):raise ValueError('Parallel sentence lengths differ')
 pairs=[]
 for de,en in zip(german,english):
  if 1<=len(tokens(de))<=40 and 1<=len(tokens(en))<=40:pairs.append((de,en))
  if len(pairs)==2000:break
 print('aligning',len(pairs),'pairs',flush=True);table=align(pairs)
 judgments=defaultdict(dict)
 for line in record_lines((data/'devel.qrel').read_bytes()):
  qid,_,doc,grade=line.split();grade=int(grade)
  if doc in documents:judgments[qid][doc]=max(grade,judgments[qid].get(doc,0))
 queries={};seen=set()
 for line in record_lines((data/'devel.queries').read_bytes()):
  qid,text=line.split('\t',1);key=' '.join(tokens(text))
  if key and key not in seen and any(g>0 for g in judgments[qid].values()):queries[qid]=text;seen.add(key)
 order=np.random.default_rng(42).permutation(sorted(queries));selected=order[:200]
 if len(selected)<200:raise ValueError('Insufficient eligible queries for declared study')
 development=selected[:100].tolist();test=selected[100:].tolist();(ROOT/'runtime/evaluation-ledger.json').write_text(json.dumps(dict(development=development,test=test,seed=42)))
 rows={}
 for phase,ids in [('development',development),('test',test)]:
  rows[phase]={}
  for method in ('lexical','translation'):
   values=[]
   for qid in ids:
    started=time.perf_counter();weights=expand(queries[qid],table) if method=='translation' else Counter(tokens(queries[qid]));ranking=index.search(weights);elapsed=(time.perf_counter()-started)*1000
    values.append(dict(query_id=qid,latency_ms=elapsed,**quality(ranking,judgments[qid])))
   rows[phase][method]=dict(recall_at_10=float(np.mean([x['recall_at_10'] for x in values])),ndcg_at_10=float(np.mean([x['ndcg_at_10'] for x in values])),zero_hit_rate=float(np.mean([x['zero_hit'] for x in values])),median_latency_ms=float(np.median([x['latency_ms'] for x in values])),per_query=values)
 with (ROOT/'runtime/index.pkl').open('wb') as f:pickle.dump((index,table),f)
 report=dict(summary=f'{len(documents):,} documents; 2,000 alignment pairs; 100 development and 100 held-out queries. No embeddings or paid API.',table=[['Method','Recall@10','nDCG@10','Median ms']]+[[m,round(v['recall_at_10'],4),round(v['ndcg_at_10'],4),round(v['median_latency_ms'],2)] for m,v in rows['test'].items()],figure='/docs/assets/evaluation.png',source=json.loads((data/'source.json').read_text()),documents=len(documents),parallel_pairs=len(pairs),eligible_queries=len(queries),seed=42,query_split=dict(development=development,test=test,overlap=0),results=rows,environment=dict(python=platform.python_version(),numpy=np.__version__),limitations=['Recall/nDCG are conditional on judged documents present in this supplied collection; eligibility excludes queries without positives.','A small deterministic sample of long German benchmark queries, not representative live user search.','No qrels entered alignment or document indexing. Parameters were fixed, not selected using held-out scores.','Source notebook describes corpus lineage, but exact original benchmark/parallel-text licensing metadata is incomplete; raw files and derived index are not redistributed.'])
 (ROOT/'docs/evaluation.json').write_text(json.dumps(report,indent=2)+'\n');print(report['table'])
if __name__=='__main__':main()
