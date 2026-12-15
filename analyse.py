from pathlib import Path
import pandas as pd
import json
root=Path(__file__).resolve().parent
c=pd.read_csv(root/'data/investigations.csv'); m=pd.read_csv(root/'data/analyst_monthly.csv')
q=c[c.qa_selected.eq(1)].copy(); q['fail']=q.qa_result.eq('Fail'); j=q[q.seniority.eq('Junior')].copy(); j['high_ot']=j.overtime_hours.gt(20)
def stats(x):
 return {'failed':int(x.fail.sum()),'assessed':len(x),'analysts':int(x.analyst_id.nunique()),'rate_pct':round(100*x.fail.mean(),4)}
def groups(x, cols):
 return [{**dict(zip(cols,k if isinstance(k,tuple) else (k,))),**stats(g)} for k,g in x.groupby(cols,observed=True)]
a=c[c.seniority.eq('Junior') & c.target_met.eq(1)]
jm=m[m.seniority.eq('Junior')].copy(); jm['complexity_per_case']=jm.complexity_workload/jm.monthly_cases_closed.replace(0,float('nan'))
jm['complexity_band']=pd.cut(jm.complexity_per_case,[-1,1.8,3],labels=['<=1.8','>1.8'])
summary={'case_count':len(c),'hidden':{**stats(j[j.target_met.eq(1)]),'eligible_cases':len(a),'coverage_pct':round(100*a.qa_selected.mean(),4)},'junior_by_target':groups(j,['target_met']),'junior_by_overtime':groups(j,['high_ot']),'junior_target_overtime':groups(j,['target_met','high_ot']),'junior_by_complexity':groups(j,['complexity']),'junior_target_complexity':groups(j,['target_met','complexity']),'junior_month_complexity':[{'band':str(k),'met':int(g.target_met.sum()),'months':len(g),'analysts':int(g.analyst_id.nunique()),'rate_pct':round(100*g.target_met.mean(),4)} for k,g in jm.groupby('complexity_band',observed=True)],'junior_by_training':groups(j.assign(training_band=pd.cut(j.training_hours,[-1,5,12],labels=['0-5','6-12'])),['training_band'])}
print(json.dumps(summary,indent=2,default=str)); (root/'analysis-results.json').write_text(json.dumps(summary,indent=2,default=str))
