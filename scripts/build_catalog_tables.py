import csv, json, re
B='/tmp/build'; D=B+'/data'
SI=json.load(open(B+'/si.json'))
TS='2026-12-02'; LOC='Gurugram, HR-NCR (blinkit.com default storefront, no delivery address selected)'
SRC='blinkit.com category listing pages (server-rendered product data), collected in a browser on '+TS
def slug(s): return re.sub(r'^-|-$','',re.sub(r'[^a-z0-9]+','-',s.lower()))
rows=[]
seen=set()
for fn in ['cat_part1.txt','cat_part2.txt']:
    for line in open(f'{B}/{fn}',encoding='utf-8'):
        line=line.rstrip('\n')
        if not line: continue
        pid,name,brand,price,mrp,unit,si,inst=line.split('|')
        if pid in seen: continue
        seen.add(pid)
        cat,sub=SI[int(si)].split('|')
        rows.append(dict(product_id=pid,product_name=name,brand=brand or 'Unbranded (fresh produce)',category=cat,subcategory=sub.strip(),unit=unit,price=float(price),mrp=float(mrp),in_stock='Yes' if inst=='1' else 'No'))
with open(f'{D}/blinkit_product_catalog.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['product_id','product_name','brand','category','subcategory','pack_size','in_stock','product_url','collected_on','storefront_location','source'])
    for r in rows: w.writerow([r['product_id'],r['product_name'],r['brand'],r['category'],r['subcategory'],r['unit'],r['in_stock'],f"https://blinkit.com/prn/{slug(r['product_name'])}/prid/{r['product_id']}",TS,LOC,SRC])
with open(f'{D}/blinkit_pricing.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['product_id','price_date','selling_price_inr','mrp_inr','discount_inr','discount_pct','is_discounted','price_band','storefront_location','source'])
    for r in rows:
        d=r['mrp']-r['price']; pct=round(d/r['mrp']*100,1) if r['mrp'] else 0
        p=r['price']; band='Under 50' if p<50 else '50-99' if p<100 else '100-249' if p<250 else '250-499' if p<500 else '500-999' if p<1000 else '1000+'
        w.writerow([r['product_id'],TS,r['price'],r['mrp'],round(d,2),pct,'Yes' if d>0 else 'No',band,LOC,SRC])
# subcategory price summary over the full scrape
S=json.load(open(B+'/summary.json'))
with open(f'{D}/blinkit_subcategory_price_summary.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['category','subcategory','products_listed','products_in_stock','min_price_inr','median_price_inr','avg_price_inr','max_price_inr','products_discounted','avg_discount_pct_when_discounted','collected_on','storefront_location','source'])
    for s in S:
        cat,sub=SI[s[0]].split('|')
        w.writerow([cat,sub.strip()]+s[1:]+[TS,LOC,SRC+'; aggregated over all 5,961 products found across 251 subcategory pages'])
print(len(rows))
