# Simulated orders & deliveries, calibrated to Eternal-reported Blinkit metrics for Q1FY27-Q2FY27.
import csv, random, math, datetime as dt
random.seed(2612)
D='/tmp/build/data'
cat={r['product_id']:r for r in csv.DictReader(open(f'{D}/blinkit_product_catalog.csv'))}
prods=[]
for r in csv.DictReader(open(f'{D}/blinkit_pricing.csv')):
    p=dict(cat[r['product_id']]); p.update(r)
    if float(p['selling_price_inr'])>0 and float(p['selling_price_inr'])<5000: prods.append(p)
# Popularity weights: cheaper everyday items ordered more often (assumption)
CORE={'Dairy, Bread & Eggs':5,'Vegetables & Fruits':5,'Snacks & Drinks':3,'Chips & Namkeen':3,'Drinks & Juices':3,'Atta, Rice & Dal':2.5,'Oil, Ghee & Masala':2,'Bakery & Biscuits':3,'Instant Food':2.5,'Sweets & Chocolates':2.5,'Tea, Coffee & Milk Drinks':2,'Ice Creams & More':2,'Sauces & Spreads':1.5,'Dry Fruits & Cereals':1.5,'Chicken, Meat & Fish':1.5}
w=[CORE.get(p['category'],1.0)/math.sqrt(float(p['selling_price_inr'])) for p in prods]
# Cities and weights are ASSUMPTIONS (Blinkit does not publish city split)
cities=[('Delhi NCR',0.30),('Mumbai',0.14),('Bengaluru',0.14),('Hyderabad',0.07),('Pune',0.07),('Kolkata',0.06),('Chennai',0.05),('Ahmedabad',0.05),('Jaipur',0.04),('Lucknow',0.04),('Chandigarh',0.04)]
stores=[]
for c,wt in cities:
    n=max(4,round(wt*120))
    for i in range(n): stores.append((f'DS-{c[:3].upper()}-{i+1:03d}',c))
storew=[dict(cities)[s[1]] for s in stores]
# Monthly order volumes: scale reported quarterly orders (Q1FY27 331.0 mn, Q2FY27 398.9 mn) by 1:5,000 -> ~146k; we keep 1:10,000
SCALE=20000
months={(2026,4):331.0/3,(2026,5):331.0/3,(2026,6):331.0/3,(2026,7):398.9/3,(2026,8):398.9/3,(2026,9):398.9/3}
# smooth growth within quarter
adj={(2026,4):0.95,(2026,5):1.0,(2026,6):1.05,(2026,7):0.95,(2026,8):1.0,(2026,9):1.05}
hourw=[0.3,0.15,0.08,0.05,0.05,0.1,0.6,1.4,2.0,2.0,1.8,1.7,1.8,1.6,1.4,1.4,1.6,2.0,2.6,3.0,3.0,2.6,1.8,0.9]
TARGET_NAOV=525  # INR, Q1FY27 518 / Q2FY27 525
orders=[];items=[];dels=[]
oid=0
partners=[f'DP{i:05d}' for i in range(1,2501)]
for (y,m),mn in months.items():
    n=round(mn*1e6/SCALE*adj[(y,m)])
    ndays=(dt.date(y+(m==12),m%12+1,1)-dt.date(y,m,1)).days
    dayw=[1.15 if dt.date(y,m,d+1).weekday()>=5 else 1.0 for d in range(ndays)]
    for _ in range(n):
        oid+=1
        d=random.choices(range(ndays),dayw)[0]+1; h=random.choices(range(24),hourw)[0]
        ts=dt.datetime(y,m,d,h,random.randint(0,59),random.randint(0,59))
        sid,city=random.choices(stores,storew)[0]
        # basket size ~ lognormal targeting NAOV
        target=random.lognormvariate(math.log(TARGET_NAOV)-0.68,0.8)
        basket=[];val=0;mrp=0
        while val<target or not basket:
            p=random.choices(prods,w)[0]; q=1 if random.random()<0.85 else 2
            sp=float(p['selling_price_inr']); mp=float(p['mrp_inr'])
            basket.append((p,q,sp,mp)); val+=sp*q; mrp+=mp*q
            if len(basket)>25: break
        cust=f'C{random.randint(1,int(37e6/SCALE)):06d}'
        status=random.choices(['Delivered','Cancelled'],[0.975,0.025])[0]
        pay=random.choices(['UPI','Card','Cash on delivery','Wallet'],[0.68,0.12,0.14,0.06])[0]
        orders.append([f'SIM-O{oid:07d}',ts.strftime('%Y-%m-%d %H:%M:%S'),ts.date().isoformat(),h,cust,sid,city,len(basket),sum(b[1] for b in basket),round(val,2),round(mrp,2),round(mrp-val,2),pay,status,'SIMULATED'])
        for i,(p,q,sp,mp) in enumerate(basket):
            items.append([f'SIM-O{oid:07d}',i+1,p['product_id'],q,sp,mp,round(sp*q,2)])
        if status=='Delivered':
            dist=round(min(4.5,max(0.3,random.gammavariate(2.2,0.7))),2)
            peak=1 if h in (18,19,20,21) else 0
            pick=max(1.0,random.gauss(2.5,0.8)); ride=dist/ (18/60) * random.uniform(0.8,1.3)
            mins=round(pick+ride+random.expovariate(1/1.5)+peak*random.uniform(0,3),1)
            rating=random.choices([5,4,3,2,1],[0.68,0.2,0.07,0.03,0.02] if mins<=15 else [0.45,0.27,0.15,0.08,0.05])[0]
            dels.append([f'SIM-D{oid:07d}',f'SIM-O{oid:07d}',random.choice(partners),sid,city,dist,round(pick,1),mins,'Yes' if mins<=10 else 'No','Yes' if mins<=15 else 'No',rating,'SIMULATED'])
with open(f'{D}/simulated_orders.csv','w',newline='') as f:
    wr=csv.writer(f); wr.writerow(['order_id','order_datetime','order_date','order_hour','customer_id','store_id','city','line_items','units','order_value_inr','mrp_value_inr','discount_vs_mrp_inr','payment_method','order_status','data_type']); wr.writerows(orders)
with open(f'{D}/simulated_order_items.csv','w',newline='') as f:
    wr=csv.writer(f); wr.writerow(['order_id','line_no','product_id','quantity','selling_price_inr','mrp_inr','line_value_inr']); wr.writerows(items)
with open(f'{D}/simulated_deliveries.csv','w',newline='') as f:
    wr=csv.writer(f); wr.writerow(['delivery_id','order_id','delivery_partner_id','store_id','city','distance_km','pick_pack_minutes','delivery_minutes','within_10_min','within_15_min','customer_rating','data_type']); wr.writerows(dels)
import statistics as st
vals=[o[9] for o in orders]
print('orders',len(orders),'items',len(items),'deliveries',len(dels),'avg order value',round(st.mean(vals),1),'median mins',st.median([x[7] for x in dels]))
