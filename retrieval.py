"""BM25 inverted index, bounded sparse IBM1 alignment and graded retrieval metrics."""
from collections import Counter,defaultdict
import math,re
STOP=set('the a an and or is are was were of in on to for by with from as at that this it its be has have der die das ein eine und oder ist sind war waren von im in auf zu für mit des den dem als es sich'.split())
def record_lines(raw):
 lines=raw.decode('utf-8').split('\n')
 return lines[:-1] if lines[-1]=='' else lines
def tokens(text):return [w for w in re.findall(r'[^\W_]+',text.casefold(),flags=re.UNICODE) if len(w)>1 and w not in STOP]
class BM25:
 def __init__(self,documents):
  if not documents:raise ValueError('Empty document collection')
  self.documents=documents;self.length={};self.index=defaultdict(dict)
  for key,text in documents.items():
   counts=Counter(tokens(text));self.length[key]=sum(counts.values())
   for term,n in counts.items():self.index[term][key]=n
  self.average=sum(self.length.values())/len(documents)
  if not self.average:raise ValueError('No indexable tokens')
 def search(self,weights,k=10):
  scores=defaultdict(float);n=len(self.documents)
  for term,weight in weights.items():
   posting=self.index.get(term,{})
   if not posting:continue
   idf=math.log(1+(n-len(posting)+.5)/(len(posting)+.5))
   for key,tf in posting.items():scores[key]+=weight*idf*tf*2.2/(tf+1.2*(.25+.75*self.length[key]/self.average))
  return sorted(scores.items(),key=lambda item:(-item[1],item[0]))[:k]

def align(pairs,iterations=5):
 support=defaultdict(set);prepared=[]
 for german,english in pairs:
  gs=Counter(tokens(german));es=Counter(tokens(english))
  if not gs or not es:continue
  gs['<null>']=1;prepared.append((gs,es))
  for g in gs:support[g].update(es)
 if not prepared:raise ValueError('No aligned sentences')
 table={g:{e:1/len(es) for e in es} for g,es in support.items()}
 for _ in range(iterations):
  counts={g:defaultdict(float) for g in support};totals=defaultdict(float)
  for gs,es in prepared:
   for e,ec in es.items():
    denominator=sum(gc*table[g].get(e,0.) for g,gc in gs.items())
    if denominator<=0:continue
    for g,gc in gs.items():
     value=ec*gc*table[g].get(e,0.)/denominator;counts[g][e]+=value;totals[g]+=value
  for g in table:
   if totals[g]>0:table[g]={e:counts[g][e]/totals[g] for e in table[g]}
 return table

def expand(query,table):
 weights=defaultdict(float)
 for g,count in Counter(tokens(query)).items():
  candidates=sorted(table.get(g,{}).items(),key=lambda t:(-t[1],t[0]))[:3]
  if not candidates:weights[g]+=count;continue
  total=sum(p for _,p in candidates)
  for e,p in candidates:weights[e]+=count*p/total
 return dict(weights)

def quality(ranking,judgments,k=10):
 ids=[key for key,*_ in ranking[:k]];positive={key for key,grade in judgments.items() if grade>0}
 if len(ids)!=len(set(ids)):raise ValueError('Duplicate ranked documents')
 recall=len(set(ids)&positive)/len(positive) if positive else 0.
 dcg=sum((2**judgments.get(key,0)-1)/math.log2(i+2) for i,key in enumerate(ids));ideal=sum((2**g-1)/math.log2(i+2) for i,g in enumerate(sorted(judgments.values(),reverse=True)[:k]))
 return dict(recall_at_10=recall,ndcg_at_10=dcg/ideal if ideal else 0.,zero_hit=not bool(set(ids)&positive))
