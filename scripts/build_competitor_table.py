import csv
Q=['Q1FY24','Q2FY24','Q3FY24','Q4FY24','Q1FY25','Q2FY25','Q3FY25','Q4FY25','Q1FY26','Q2FY26','Q3FY26','Q4FY26','Q1FY27','Q2FY27']
end={'Q1':'06-30','Q2':'09-30','Q3':'12-31','Q4':'03-31'}
def qend(q):
    fy=2000+int(q[4:]); return f"{fy-1 if q[:2]!='Q4' else fy}-{end[q[:2]]}"
SW='Swiggy Ltd, KPI Book Q2FY27 (xlsx), sheet "Quarterly numbers", section 3) Quick Commerce (Instamart); https://www.swiggy.com/corporate/wp-content/uploads/2026/10/KPI-Book_Q2FY27.xlsx'
ET='Eternal Ltd, Q2FY27 financial data sheet (xlsx), sheet "A. Quarterly data", section 4) Quick commerce; https://b.zmtcdn.com/investor-relations/6ad8913ca7eaa_1792577852.xlsx'
sw={'GOV':[17.41515,19.2653,20.77071,23.23451,27.24047,33.81885,39.0693203,46.696553,56.549835,70.222629,79.3788,78.8119062,79.0658,92.2992],
'NOV':[15.7558593,17.2978774,18.2684255,20.5317677,23.8704317,28.6585598,31.0255593,35.4110663,41.87053566,48.91878,54.56304,56.75002,58.172641,65.94280143],
'Revenue':[2.123046816,2.399852,2.92699,3.4271,4.03385,5.12734,6.02787,7.3329205,8.586813,10.3842898,10.521691,10.902145,12.31556921,13.0651773],
'Contribution':[-1.3059,-1.2497,-1.4194,-0.8739,-0.8653,-0.65687,-1.7874,-2.597677718,-2.599708,-1.8104366,-1.978768,-1.4515,-0.1530941,-0.93456589],
'Adjusted EBITDA':[-3.12109,-3.4867,-3.41733,-3.06582,-3.17915,-3.58835,-5.7773664,-8.3958307,-8.9605671,-8.4914,-9.0848646,-8.58262,-7.77783003,-8.9539958],
'Avg monthly transacting customers':[3.89,4.07,4.29,4.69,5.24,6.17,7.03,9.84,11.06,11.97,12.78,13.3,13.52,14.77],
'Dark stores (end of period)':[421,442,487,523,557,609,705,1021,1062,1102,1136,1143,1171,1240]}
bl={'GOV':[21.4,27.6,35.42,40.27,49.23,61.32,77.98,94.21,118.21]+[None]*5,
'NOV':[18.76,23.78,29.13,33.36,40.61,49.28,60.2,73.62,92.03,116.79,133,143.86,171.32,209.4],
'Revenue':[3.84,5.05,6.44,7.69,9.42,11.56,13.99,17.09,24,98.91,122.56,132.32,156.64,191.52],
'Contribution':[-0.14,0.36,0.86,1.58,1.99,2.34,2.32,2.89,3.6,5.42,7.36,7.82,9.07,11.18],
'Adjusted EBITDA':[-1.33,-1.25,-0.89,-0.37,-0.03,-0.08,-1.03,-1.78,-1.62,-1.56,0.04,0.37,1.02,1.84],
'Avg monthly transacting customers':[3.9,4.7,5.4,6.4,7.6,8.9,10.6,13.7,16.9,20.8,23.6,27.2,31.8,37],
'Dark stores (end of period)':[383,411,451,526,639,791,1007,1301,1544,1816,2027,2243,2443,2751]}
unit={'GOV':'INR bn','NOV':'INR bn','Revenue':'INR bn','Contribution':'INR bn','Adjusted EBITDA':'INR bn','Avg monthly transacting customers':'million','Dark stores (end of period)':'count'}
rows=[]
for comp,plat,data,src in [('Eternal Ltd','Blinkit',bl,ET),('Swiggy Ltd','Instamart',sw,SW)]:
    for m,vals in data.items():
        for i,q in enumerate(Q):
            v=vals[i]
            if v is None: continue
            n=''
            if plat=='Blinkit' and m=='Revenue' and i>=9: n='Includes full value of goods sold (own-inventory model from Q2FY26); not comparable with Instamart marketplace revenue'
            if plat=='Instamart' and m=='Revenue': n='Swiggy reports Adjusted Revenue for the segment'
            rows.append([comp,plat,'Quarter',q,qend(q),m,round(v,3),unit[m],n,src])
ZS1='Zepto updated DRHP (June 2026), as reported by Outlook Business, 10-Jun-2026; https://www.outlookbusiness.com/markets/ipo-bound-zepto-doubles-revenue-in-fy26-but-losses-reach-5905-cr'
ZS2='Zepto (Kiranakart Technologies) FY24 financial statements filed with RoC, as reported by Business Today, 14-Dec-2024; https://www.businesstoday.in/latest/corporate/story/zepto-fy24-results-revenue-doubles-to-rs-4454-cr-from-rs-2026-cr-in-fy23-457317-2024-12-14'
z=[('FY23','Revenue',20.26,ZS2),('FY24','Revenue',44.54,ZS2),('FY24','Net loss',12.486,ZS2),('FY25','Revenue',111.099,ZS1),('FY25','Net loss',46.95,ZS1),('FY25','Adjusted EBITDA',-45.217,ZS1),('FY26','Revenue',226.23,ZS1),('FY26','Net loss',59.0519,ZS1),('FY26','Adjusted EBITDA',-50.415,ZS1)]
for fy,m,v,s in z:
    rows.append(['Zepto (Kiranakart Technologies)','Zepto','Fiscal year',fy,f'20{fy[2:]}-03-31',m,v,'INR bn','Zepto is unlisted; operating revenue from filings. Converted from INR crore (1 bn = 100 crore)',s])
# Blinkit annual for comparison with Zepto
EA='Eternal Ltd, Q2FY27 financial data sheet (xlsx), sheet "B. Annual data"; https://b.zmtcdn.com/investor-relations/6ad8913ca7eaa_1792577852.xlsx'
for fy,m,v in [('FY24','Revenue',23.01),('FY25','Revenue',52.06),('FY26','Revenue',377.79),('FY24','Adjusted EBITDA',-3.84),('FY25','Adjusted EBITDA',-2.92),('FY26','Adjusted EBITDA',-2.77)]:
    rows.append(['Eternal Ltd','Blinkit','Fiscal year',fy,f'20{fy[2:]}-03-31',m,v,'INR bn','FY26 revenue includes full value of goods sold (own inventory)' if fy=='FY26' and m=='Revenue' else '',EA])
with open('/tmp/build/data/competitor_performance.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['company','platform','period_type','period','period_end_date','metric','value','unit','note','source']); w.writerows(rows)
print(len(rows))
