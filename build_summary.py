import pandas as pd,json
from pathlib import Path
root=Path(__file__).parent
c=pd.read_csv(root/'data/investigations.csv'); m=pd.read_csv(root/'data/analyst_monthly.csv')
def stats(x):
 n=x.analyst_id.nunique(); q=x[x.qa_selected==1]; r=x[x.account_restricted==1];
 if n<3 or (len(q) and q.analyst_id.nunique()<3) or (len(r) and r.analyst_id.nunique()<3): return None
 return dict(people=int(n),cases=len(x),assessed=len(q),failed=int((q.qa_result=='Fail').sum()),restricted=len(r),over48=int((r.restriction_hours>48).sum()),appropriate=int(x.escalation_appropriate.sum()),points=int(x.complexity_points.sum()))
rows={}
for year in ['All','2023','2024','2025']:
 for senior in ['All','Junior','Mid-level','Senior']:
  for target in ['All','1','0']:
   x=c
   if year!='All': x=x[x.target_period.str.startswith(year)]
   if senior!='All': x=x[x.seniority==senior]
   if target!='All': x=x[x.target_met==int(target)]
   rows['|'.join([year,senior,target])]=stats(x)
extra={}
for year in ['All','2023','2024','2025']:
 x=c[(c.seniority=='Junior') & (c.target_met==1)]
 if year!='All': x=x[x.target_period.str.startswith(year)]
 extra[year]={'overtime':{k:stats(g) for k,g in [('20 hours or less',x[x.overtime_hours<=20]),('Over 20 hours',x[x.overtime_hours>20])]},'complexity':{k:stats(x[x.complexity==k]) for k in ['Low','Medium','High']}}
(root/'summary.json').write_text(json.dumps({'groups':rows,'extra':extra},indent=2))
