from collections import Counter
from pathlib import Path
import pickle,time
from retrieval import tokens,expand
ROOT=Path(__file__).resolve().parent
_CACHE=None
def schema():return dict(title='Cross-language Search',description='German queries, English documents. Compare lexical retrieval with learned translation expansion.',notice='Historical benchmark excerpts, not live web search. Translation is learned from a small parallel corpus; scores are retrieval scores, not probabilities.',fields=[dict(name='query',label='German query',type='textarea',default='wirtschaft und gold'),dict(name='method',label='Retrieval method',type='select',options=['translation','lexical'])])
def action(payload):
 global _CACHE
 if set(payload)!={'query','method'} or not isinstance(payload['query'],str) or not 1<=len(payload['query'])<=1000 or payload['method'] not in ('translation','lexical'):raise ValueError('Provide a query up to 1,000 characters and a supported method')
 path=ROOT/'runtime/index.pkl'
 if not path.exists():raise ValueError('Build locally first: python fetch.py; python build.py')
 if _CACHE is None:
  with path.open('rb') as file:_CACHE=pickle.load(file)
 index,table=_CACHE;started=time.perf_counter();weights=expand(payload['query'],table) if payload['method']=='translation' else Counter(tokens(payload['query']));ranking=index.search(weights)
 return dict(query_terms=weights,latency_ms=(time.perf_counter()-started)*1000,results=[dict(document_id=key,score=round(score,5),excerpt=index.documents[key][:450],attribution='Wikipedia-derived benchmark document',source_link='https://en.wikipedia.org/?curid='+key) for key,score in ranking],limitation='Excerpts come from the cached historical benchmark, not a current Wikipedia snapshot.')
