"""Regenerate figures from recorded evidence without retraining."""
from pathlib import Path
import json
import os
os.environ.setdefault('MPLCONFIGDIR','/tmp/portfolio-mpl')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'axes.spines.top':False,'axes.spines.right':False,'axes.prop_cycle':plt.cycler(color=['#0F766E','#111827','#0F766E99']),'figure.facecolor':'#F8FAFC','axes.facecolor':'#F8FAFC','font.size':11})
def save(root,fig):
 for ext in ('png','svg'):fig.savefig(root/f'docs/assets/evaluation.{ext}',dpi=150,bbox_inches='tight')

root=Path(__file__).resolve().parent;r=json.loads((root/'docs/evaluation.json').read_text());test=r['results']['test'];fig,axes=plt.subplots(1,2,figsize=(11,4.2),layout='constrained')
for axis,metric,label in [(axes[0],'recall_at_10','Recall@10'),(axes[1],'ndcg_at_10','nDCG@10')]:
 axis.bar(list(test),[v[metric] for v in test.values()],color=['#111827','#0F766E']);axis.set(title='100 held-out German queries',ylabel=label,ylim=(0,max(.05,max(v[metric] for v in test.values())*1.25)))
save(root,fig)
