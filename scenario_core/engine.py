
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from django.shortcuts import render, redirect
from django.utils import timezone
from django.db import transaction
from .schemas import SCENARIOS

def D(v, default="0"):
    try: return Decimal(str(v if v not in (None, "") else default))
    except (InvalidOperation, TypeError): raise ValueError("Enter valid numeric values.")

def pairs(raw):
    result=[]
    for part in (raw or "").split(","):
        if not part.strip(): continue
        if ":" not in part: raise ValueError("Use item:quantity pairs separated by commas.")
        name, qty=part.rsplit(":",1); result.append((name.strip(), int(qty.strip())))
    return result

def calculate(key, v):
    out={}
    if key=="railwayapp":
        # seat state is tracked cumulatively in the database by the view.
        count=int(v["tickets"])
        if count<=0: raise ValueError("Ticket quantity must be positive.")
        out={"tickets":count,"action":v["action"],"available_before":20}
        out["amount"]=Decimal("0")
    elif key=="supermarketapp":
        prices={"milk":60,"bread":40,"rice":80,"oil":150,"sugar":45,"tea":120,"soap":35,"shampoo":180,"biscuits":30,"cheese":220}
        lines=[]; subtotal=Decimal("0")
        for n,q in pairs(v["items"]):
            if n.lower() not in prices or q<=0: raise ValueError(f"Unknown product or invalid quantity: {n}")
            total=Decimal(prices[n.lower()])*q; subtotal+=total; lines.append(f"{n} x {q}: ₹{total}")
        discount=(subtotal*Decimal(".10") if subtotal>5000 else Decimal("0"))+(Decimal("100") if v["membership"]=="yes" else Decimal("0"))
        out={"items":lines,"subtotal":subtotal,"discount":discount,"amount":max(Decimal("0"),subtotal-discount)}
    elif key=="employee_salary_app":
        salary=D(v["monthly_salary"]); wd=int(v["working_days"]); pd=int(v["present_days"])
        if wd<=0 or pd<0 or pd>wd: raise ValueError("Present days must be between 0 and working days.")
        absent=wd-pd; deduction=absent*500; bonus=1000 if pd/wd>0.95 else 0
        out={"absent_days":absent,"deduction":deduction,"bonus":bonus,"amount":salary-deduction+bonus}
    elif key=="fooddeliveryapp":
        prices={"pizza":250,"burger":120,"pasta":180,"sandwich":100,"fries":90,"salad":130,"coffee":80,"juice":70,"wrap":150,"ice cream":90}
        items=pairs(v["items"]); remove=v.get("remove_item","").strip().lower()
        if remove: items=[x for x in items if x[0].lower()!=remove]
        lines=[]; subtotal=Decimal("0")
        for n,q in items:
            if n.lower() not in prices or q<=0: raise ValueError(f"Unknown menu item or invalid quantity: {n}")
            total=Decimal(prices[n.lower()])*q; subtotal+=total; lines.append(f"{n} x {q}: ₹{total}")
        delivery=40 if subtotal<500 else 0
        out={"items":lines,"food_total":subtotal,"delivery":delivery,"amount":subtotal+delivery}
    elif key=="rechargeapp":
        mobile=v["mobile_number"]
        if not mobile.isdigit() or len(mobile)!=10: raise ValueError("Mobile number must contain exactly 10 digits.")
        plans={"Basic":(199,28,"1 GB/day"),"Popular":(299,28,"1.5 GB/day"),"Unlimited":(399,56,"2 GB/day"),"Data":(149,28,"3 GB/day"),"Long Validity":(599,84,"1.5 GB/day")}
        plan=v["plan"]
        if plan not in plans: raise ValueError("Choose a listed plan: "+", ".join(plans))
        price,days,data=plans[plan]; out={"mobile":mobile,"plan":plan,"validity":days,"data":data,"amount":price}
    elif key=="libraryapp":
        issue=date.fromisoformat(v["issue_date"]); returned=date.fromisoformat(v["return_date"])
        days=(returned-issue).days
        if days<0: raise ValueError("Return date cannot be before issue date.")
        late=max(0,days-7); fine=min(late,5)*5+max(0,late-5)*10
        out={"borrow_days":days,"late_days":late,"amount":fine}
    elif key=="moviebookingapp":
        cat=v["category"].title(); prices={"Silver":150,"Gold":250,"Platinum":400}
        if cat not in prices: raise ValueError("Category must be Silver, Gold or Platinum.")
        q=int(v["quantity"])
        if q<=0 or q>50: raise ValueError("Ticket quantity must be between 1 and 50.")
        subtotal=prices[cat]*q; discount=subtotal*.2 if q>=5 else 0
        out={"category":cat,"quantity":q,"unit_price":prices[cat],"discount":discount,"amount":subtotal-discount}
    elif key=="examapp":
        subjects=["maths","science","english","computer","social_science"]
        marks={s:D(v[s]) for s in subjects}
        if any(m<0 or m>100 for m in marks.values()): raise ValueError("Each subject mark must be between 0 and 100.")
        total=sum(marks.values()); pct=total/5
        grade="A+" if pct>=90 else "A" if pct>=80 else "B" if pct>=70 else "C" if pct>=60 else "D" if pct>=40 else "Fail"
        failed=[s.replace("_"," ").title() for s,m in marks.items() if m<35]
        out={"marks":marks,"total":total,"percentage":pct,"grade":grade,"failed_subjects":failed,"result":"PASS" if not failed else "FAIL","amount":0}
    elif key=="atmapp":
        bal=D(v["account_balance"]); amount=D(v["withdrawal"])
        if amount<=0 or amount%100!=0: raise ValueError("Withdrawal must be positive and in multiples of ₹100.")
        if amount>bal: raise ValueError("Insufficient account balance.")
        if amount>50000: raise ValueError("Insufficient ATM cash.")
        rem=amount; notes={}
        for n in (500,200,100):
            notes[str(n)]=int(rem//n); rem%=n
        out={"notes":notes,"new_balance":bal-amount,"atm_remaining":Decimal("50000")-amount,"amount":amount}
    elif key=="inventoryapp":
        stock={"laptop":10,"mouse":30,"keyboard":20,"monitor":8,"phone":12,"tablet":6,"headphones":15,"printer":4}
        prices={"laptop":45000,"mouse":500,"keyboard":1200,"monitor":9000,"phone":18000,"tablet":15000,"headphones":1800,"printer":7000}
        lines=[]; total=Decimal("0")
        for n,q in pairs(v["items"]):
            n=n.lower()
            if n not in stock or q<=0 or q>stock[n]: raise ValueError(f"Invalid item or insufficient stock for {n}. Available: {stock.get(n,0)}")
            stock[n]-=q; total+=Decimal(prices[n])*q; lines.append(f"{n}: {q} purchased, {stock[n]} left")
        out={"order_lines":lines,"low_stock":[f"{n}: {q}" for n,q in stock.items() if q<5],"stock_update_note":"Stock updates in this demo are calculated per order; admin can edit saved records.","amount":total}
    elif key=="parkingapp":
        start=datetime.fromisoformat(v["entry_time"]); end=datetime.fromisoformat(v["exit_time"])
        seconds=(end-start).total_seconds()
        if seconds<=0: raise ValueError("Exit must be after entry.")
        hours=max(1,int((seconds+3599)//3600)); typ=v["vehicle_type"].lower()
        if typ=="bike": first,extra=20,10
        elif typ=="car": first,extra=40,20
        else: raise ValueError("Vehicle type must be bike or car.")
        charge=first+max(0,hours-1)*extra+(100 if hours>12 else 0)
        out={"duration_hours":hours,"amount":charge}
    elif key=="bankanalysisapp":
        balance=D(v["opening_balance"]); deposits=Decimal("0"); withdrawals=Decimal("0"); flagged=[]
        count=0
        for kind,amt in pairs(v["transactions"]):
            amt=Decimal(amt)
            if amt<=0: raise ValueError("Transaction amounts must be positive.")
            if kind.lower()=="deposit": balance+=amt; deposits+=amt
            elif kind.lower()=="withdraw":
                if amt>balance: raise ValueError("Withdrawal exceeds available balance.")
                balance-=amt; withdrawals+=amt
                if amt>20000: flagged.append(str(amt))
            else: raise ValueError("Transaction type must be deposit or withdraw.")
            count+=1
        out={"transaction_count":count,"deposits":deposits,"withdrawals":withdrawals,"large_withdrawals":flagged,"closing_balance":balance,"amount":0}
    elif key=="cabapp":
        rates={"Mini":12,"Sedan":16,"SUV":22}; typ=v["cab_type"].title(); km=D(v["distance"])
        if typ not in rates or km<=0: raise ValueError("Select Mini, Sedan or SUV and enter positive distance.")
        subtotal=km*rates[typ]; discount=subtotal*Decimal(".10") if km>50 else 0
        out={"rate_per_km":rates[typ],"booking_charge":50,"discount":discount,"amount":subtotal+50-discount}
    elif key=="hotelapp":
        start=date.fromisoformat(v["check_in"]); end=date.fromisoformat(v["check_out"]); days=(end-start).days
        rates={"Standard":1500,"Deluxe":2500,"Premium":4000}; cat=v["room_category"].title()
        if days<=0 or cat not in rates: raise ValueError("Select a valid room category and checkout after check-in.")
        subtotal=days*rates[cat]; discount=subtotal*.15 if days>5 else 0
        out={"stay_days":days,"rate":rates[cat],"discount":discount,"amount":subtotal-discount}
    elif key=="loyaltyapp":
        purchase=D(v["purchase_amount"]); points=int(purchase//100); redeem=int(v["redeem_points"])
        if purchase<0 or redeem<0 or redeem>points: raise ValueError("Invalid purchase or redemption points (demo redemption limited to newly earned points).")
        discount=(redeem//10)*50
        out={"earned_points":points,"redeemed_points":redeem,"remaining_points":points-redeem,"discount":discount,"amount":max(0,purchase-discount)}
    elif key=="courierapp":
        weight=D(v["weight"]); typ=v["delivery_type"].title()
        rates={"Normal":30,"Express":60,"Same Day":100}
        if weight<=0 or typ not in rates: raise ValueError("Enter positive weight and valid delivery type.")
        cost=weight*rates[typ]
        if v["remote"]=="yes": cost+=50
        if weight>20 and typ=="Normal": cost=0
        out={"rate_per_kg":rates[typ],"remote_surcharge":50 if v["remote"]=="yes" else 0,"amount":cost}
    elif key=="performanceapp":
        scores=[D(v[f"month{i}"]) for i in (1,2,3)]
        if any(s<0 or s>100 for s in scores): raise ValueError("Scores must be between 0 and 100.")
        avg=sum(scores)/3; category="Excellent" if avg>=90 else "Good" if avg>=75 else "Average" if avg>=60 else "Needs Improvement"
        out={"average":round(avg,2),"category":category,"amount":0}
    elif key=="walletapp":
        amount=D(v["amount"]); action=v["action"].lower()
        if amount<0: raise ValueError("Amount cannot be negative.")
        if action not in ("register","add","transfer","pay"): raise ValueError("Action must be register, add, transfer or pay.")
        fee=10 if action=="transfer" and amount>5000 else 0
        out={"action":action,"transaction_fee":fee,"note":"This scenario stores each submitted operation as a transaction record. For multi-user transfers, create/register the recipient wallet first.","amount":amount+fee}
    return out

def scenario_home(request, Model, key):
    schema=SCENARIOS[key]; result=None; error=None
    if request.method=="POST":
        values={f[0]:request.POST.get(f[0],"").strip() for f in schema["fields"]}
        try:
            result=calculate(key,values)
            Model.objects.create(title=schema["title"], data=values, result=result, total_amount=str(result.get("amount",0)))
        except (ValueError, KeyError, TypeError, InvalidOperation) as exc:
            error=str(exc)
    records=Model.objects.order_by("-created_at")[:10]
    return render(request,"scenario_core/home.html",{"schema":schema,"result":result,"error":error,"records":records})

def scenario_history(request, Model, key):
    return render(request,"scenario_core/history.html",{"title":SCENARIOS[key]["title"],"records":Model.objects.order_by("-created_at")})
