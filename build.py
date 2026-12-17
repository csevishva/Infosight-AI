import pandas as pd, numpy as np, json
from pathlib import Path
from sklearn.linear_model import LinearRegression
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
d=pd.read_csv('quarters.csv')
assert d.period.tolist()==[f'FY{y} Q{q}' for y in range(22,27) for q in range(1,5)]
assert not d.isna().any().any()
for a,b in [(9,17),(17,21)]:
 assert (d.iloc[:,a:b].sum(axis=1).sub(100).abs()<0.25).all()
assert d.tail(4)[['revenue','operating','net']].sum().tolist()==[178650,36254,29440]
d['margin']=100*d.operating/d.revenue
d['costs']=d.revenue-d.operating
y=d.revenue.to_numpy()
def predict(n,h):
 x=np.arange(n)[:,None]
 return LinearRegression().fit(x,y[:n]).predict(np.arange(n,n+h)[:,None])
err=np.array([y[n]-predict(n,1)[0] for n in range(8,20)])
model=dict(future=predict(20,4).round().tolist(),mae=round(abs(err).mean()),baseline=round(abs(np.diff(y[7:])).mean()),band=round(np.quantile(abs(err),.9)))
questions=['revenue sales turnover growth','operating profit margin profitability costs expenses decline labour','net profit earnings income','employee workforce headcount staff people','attrition turnover resignations','utilization trainees','active clients customers','top ten client concentration dependence','industry sector segment financial services','geography region market europe america india','forecast prediction outlook future','competitor peers tcs wipro hcl']
tf=TfidfVectorizer()
m=tf.fit_transform(questions)
weights={w:cosine_similarity(tf.transform([w]),m)[0].round(5).tolist() for w in tf.vocabulary_}
data=[json.loads(d.to_json(orient='records')),json.load(open('peers.json')),model,weights]
Path('Infosight.html').write_text(Path('template.html').read_text(encoding='utf8').replace('DATA_HERE',json.dumps(data)),encoding='utf8')
with pd.ExcelWriter('Infosight.xlsx',engine='xlsxwriter') as writer:
 d.to_excel(writer,sheet_name='Quarters',index=False)
 sheet=writer.sheets['Quarters']
 sheet.freeze_panes(1,1)
 sheet.autofilter(0,0,20,len(d.columns)-1)
 sheet.set_column(0,23,20)
 sheet.set_column(21,21,50)
 fmt=writer.book.add_format({'num_format':'0.00'})
 for i,row in d.iterrows():
  j=i+2
  sheet.write_formula(i+1,22,f'=100*C{j}/B{j}',fmt,row.margin)
  sheet.write_formula(i+1,23,f'=B{j}-C{j}',None,row.costs)
 s=writer.book.add_worksheet('Annual')
 s.set_column(0,4,22)
 s.write_row(0,0,['Year','Revenue INR crore','Operating profit','Net profit','Margin %'],writer.book.add_format({'bg_color':'#112D42','font_color':'white','bold':True}))
 for i in range(5):
  s.write(i+1,0,'FY'+str(22+i))
  for k,c in enumerate('BCD',1):
   s.write_formula(i+1,k,f'=SUM(Quarters!{c}{2+i*4}:{c}{5+i*4})',None,d.iloc[4*i:4*i+4,k].sum())
  s.write_formula(i+1,4,f'=100*C{i+2}/B{i+2}',fmt,100*d.operating.iloc[i*4:i*4+4].sum()/d.revenue.iloc[i*4:i*4+4].sum())
 chart=writer.book.add_chart({'type':'column'})
 chart.add_series({'categories':'=Annual!$A$2:$A$6','values':'=Annual!$B$2:$B$6','fill':{'color':'#00877A'}})
 chart.set_title({'name':'Annual revenue • INR crore'})
 chart.set_legend({'none':True})
 s.insert_chart('A9',chart)
print(model)
