import csv, os
OUT='/tmp/build/data'
SRC_ET_XLSX='Eternal Ltd, Q2FY27 financial data sheet (xlsx), sheet "A. Quarterly data", section 4) Quick commerce; https://b.zmtcdn.com/investor-relations/6ad8913ca7eaa_1792577852.xlsx'
SRC_ET_ANN='Eternal Ltd, Q2FY27 financial data sheet (xlsx), sheet "B. Annual data", section 3) Quick commerce; https://b.zmtcdn.com/investor-relations/6ad8913ca7eaa_1792577852.xlsx'
Q=['Q1FY23','Q2FY23','Q3FY23','Q4FY23','Q1FY24','Q2FY24','Q3FY24','Q4FY24','Q1FY25','Q2FY25','Q3FY25','Q4FY25','Q1FY26','Q2FY26','Q3FY26','Q4FY26','Q1FY27','Q2FY27']
def row(*v): return list(v)+[None]*(18-len(v))
d={
'gov_inr_bn':row(11.72,14.82,17.49,20.46,21.4,27.6,35.42,40.27,49.23,61.32,77.98,94.21,118.21),
'nov_inr_bn':[None]*4+[18.76,23.78,29.13,33.36,40.61,49.28,60.2,73.62,92.03,116.79,133,143.86,171.32,209.4],
'revenue_inr_bn':[1.64,2.36,3.01,3.63,3.84,5.05,6.44,7.69,9.42,11.56,13.99,17.09,24,98.91,122.56,132.32,156.64,191.52],
'gross_profit_inr_bn':[None]*10+[13.99,17.09,21.68,31.32,35.39,38.67,47.1,57.6],
'contribution_inr_bn':[-2.03,-1.08,-0.79,-0.56,-0.14,0.36,0.86,1.58,1.99,2.34,2.32,2.89,3.6,5.42,7.36,7.82,9.07,11.18],
'adj_ebitda_inr_bn':[-3.26,-2.59,-2.27,-2.03,-1.33,-1.25,-0.89,-0.37,-0.03,-0.08,-1.03,-1.78,-1.62,-1.56,0.04,0.37,1.02,1.84],
'orders_mn':[22.2,26.1,31.6,39.2,36.8,45.5,55.8,65.3,78.8,92.9,110.3,141.7,176.7,222.7,243.3,273.9,331,398.9],
'aov_inr':row(528,568,553,522,582,607,635,617,625,660,707,665,669),
'net_aov_inr':[None]*4+[510,523,522,511,516,531,546,520,521,524,547,525,518,525],
'avg_mtc_mn':[2.2,2.6,3.1,3.9,3.9,4.7,5.4,6.4,7.6,8.9,10.6,13.7,16.9,20.8,23.6,27.2,31.8,37],
'avg_delivery_partners_k':[None,None,39,43,46,59,73,89,105,127,145,185,243,339,369,409,521,653],
'gov_per_store_day_inr_k':row(309,422,524,625,620,757,889,920,956,981,970,942,943),
'nov_per_store_day_inr_k':[None]*4+[544,652,731,762,789,789,749,736,734,771,750,768,827,902],
'stores_eop':[409,366,362,377,383,411,451,526,639,791,1007,1301,1544,1816,2027,2243,2443,2751],
}
qe={'Q1':('06-30',0),'Q2':('09-30',0),'Q3':('12-31',0),'Q4':('03-31',1)}
def qinfo(q):
    fy=2000+int(q[4:]); qq=q[:2]
    cal_year = fy-1 if qq in('Q1','Q2','Q3') else fy
    return fy, qq, f"{cal_year}-{qe[qq][0]}"
note={'Q1FY23':'Unaudited MIS numbers received from Blinkit (pre-acquisition); not fully comparable',
      'Q2FY23':'Unaudited MIS numbers; Blinkit consolidated into Eternal from 10-Aug-2022',
      'Q2FY26':'Revenue jump reflects shift to own-inventory model (revenue now includes full value of goods sold); not like-for-like with earlier quarters'}
for q in ['Q3FY26','Q4FY26','Q1FY27','Q2FY27']: note[q]='Revenue includes full value of goods sold (own-inventory model); not like-for-like with pre-Q2FY26'
with open(f'{OUT}/blinkit_quarterly_performance.csv','w',newline='') as f:
    w=csv.writer(f); cols=list(d)
    w.writerow(['quarter','fiscal_year','fiscal_quarter','quarter_end_date','quarter_index']+cols+['note','source'])
    for i,q in enumerate(Q):
        fy,qq,end=qinfo(q)
        w.writerow([q,f'FY{str(fy)[2:]}',qq,end,i+1]+['' if d[c][i] is None else d[c][i] for c in cols]+[note.get(q,''),SRC_ET_XLSX])
# annual
ann={'FY23':dict(revenue_inr_bn=8.06,adj_ebitda_inr_bn=-5.62),
'FY24':dict(gov_inr_bn=124.69,nov_inr_bn=105.03,orders_mn=203.3,aov_inr=613,net_aov_inr=517,revenue_inr_bn=23.01,contribution_inr_bn=2.66,adj_ebitda_inr_bn=-3.84,avg_mtc_mn=5.1,gov_per_store_day_inr_k=797,nov_per_store_day_inr_k=672,stores_eop=526),
'FY25':dict(gov_inr_bn=282.73,nov_inr_bn=223.71,orders_mn=423.7,aov_inr=667,net_aov_inr=528,revenue_inr_bn=52.06,contribution_inr_bn=9.53,adj_ebitda_inr_bn=-2.92,avg_mtc_mn=10.2,gov_per_store_day_inr_k=963,nov_per_store_day_inr_k=766,stores_eop=1301),
'FY26':dict(nov_inr_bn=485.67,orders_mn=916.6,net_aov_inr=530,revenue_inr_bn=377.79,gross_profit_inr_bn=127.06,contribution_inr_bn=24.2,adj_ebitda_inr_bn=-2.77,avg_mtc_mn=22.1,nov_per_store_day_inr_k=756,stores_eop=2243)}
acols=['gov_inr_bn','nov_inr_bn','revenue_inr_bn','gross_profit_inr_bn','contribution_inr_bn','adj_ebitda_inr_bn','orders_mn','aov_inr','net_aov_inr','avg_mtc_mn','gov_per_store_day_inr_k','nov_per_store_day_inr_k','stores_eop']
anote={'FY23':'Consolidated only from 10-Aug-2022 (partial year)','FY26':'Revenue includes full value of goods sold after shift to own inventory; LFL revenue growth 144% YoY per Eternal. GOV/AOV no longer reported annually.'}
with open(f'{OUT}/blinkit_annual_financials.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['fiscal_year','fy_end_date']+acols+['note','source'])
    for fy,v in ann.items():
        w.writerow([fy,f'20{fy[2:]}-03-31']+[v.get(c,'') for c in acols]+[anote.get(fy,''),SRC_ET_ANN])
# customer growth & dark stores (derived from quarterly)
with open(f'{OUT}/blinkit_customer_growth.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['quarter','quarter_end_date','quarter_index','avg_monthly_transacting_customers_mn','net_new_mtc_mn','qoq_growth_pct','orders_mn','orders_per_mtc_per_month','source'])
    prev=None
    for i,q in enumerate(Q):
        m=d['avg_mtc_mn'][i]; o=d['orders_mn'][i]
        w.writerow([q,qinfo(q)[2],i+1,m,'' if prev is None else round(m-prev,1),'' if prev is None else round((m/prev-1)*100,1),o,round(o/m/3,2),SRC_ET_XLSX+' (net adds, growth and orders per MTC per month are derived: orders / MTC / 3)'])
        prev=m
with open(f'{OUT}/blinkit_dark_store_growth.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['quarter','quarter_end_date','quarter_index','stores_end_of_period','net_store_additions','gov_per_store_day_inr_k','nov_per_store_day_inr_k','orders_per_store_per_day_est','source'])
    prev=None
    for i,q in enumerate(Q):
        s=d['stores_eop'][i]
        avg_st=(s+prev)/2 if prev else s
        w.writerow([q,qinfo(q)[2],i+1,s,'' if prev is None else s-prev,d['gov_per_store_day_inr_k'][i] or '',d['nov_per_store_day_inr_k'][i] or '',round(d['orders_mn'][i]*1e6/91/avg_st),SRC_ET_XLSX+' (net additions derived; orders per store per day is an estimate = orders / 91 days / average of opening and closing stores)'])
        prev=s
print('ok')
