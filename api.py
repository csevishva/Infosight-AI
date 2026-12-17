from fastapi import FastAPI,HTTPException
from fastapi.responses import FileResponse
import csv,json
app=FastAPI(title='Infosight | Public case data')
with open('quarters.csv') as f:
 rows=[{k:v if k in ('period','source') else float(v) for k,v in row.items()} for row in csv.DictReader(f)]
@app.get('/')
def dashboard():
 return FileResponse('Infosight.html')
@app.get('/quarters')
def quarters(fy:int|None=None):
 if fy is not None and fy not in range(2022,2027):
  raise HTTPException(404,'Choose FY2022 to FY2026')
 return [r for r in rows if fy is None or r['period'].startswith('FY'+str(fy)[2:])]
@app.get('/peers')
def peers():
 with open('peers.json') as f:
  return [dict(company=n,crore=v,source=u) for n,v,u in json.load(f)]
@app.get('/annual/{fy}')
def annual(fy:int):
 data=quarters(fy)
 result={k:sum(r[k] for r in data) for k in ('revenue','operating','net')}
 return dict(fy=fy,**result,margin=100*result['operating']/result['revenue'])
