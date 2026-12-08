class Solution:
    def computeInvoices(events,plans):
        parsed=[n.split(',') for n in events]
        times={}
        invoices={}
        rejected=[]
        for i,event in enumerate(parsed):
            customer=event[2]
            type=event[1]
            day=event[0]
            if int(day)<1 or int(day)>30:
                rejected.append(i)
                continue
            if type=="subscribe":
                sub=event[3]
                if times.get(customer) and times[customer][2]>int(day):
                    rejected.append(i)
                    continue
                if not plans.get(sub):
                    rejected.append(i)
                    continue
                times[customer]=[plans[sub],int(day),31]
                invoices[customer]=invoices.get(customer,0)+plans[sub]*(31-int(day))//30
            elif type=="cancel":
                if not times.get(customer):
                    rejected.append(i)
                    continue
                times[customer][2]=int(day)
                invoices[customer]-=times[customer][0]*(31-int(day))//30
            elif type=="change":
                newp=event[3]
                if not times.get(customer) or (times.get(customer) and times[customer][2]<int(day)):
                    rejected.append(i)
                    continue
                if not plans.get(newp):
                    rejected.append(i)
                    continue
                if plans[newp]==times[customer][0]:
                    rejected.append(i)
                    continue
                invoices[customer]-=times[customer][0]*(times[customer][2]-int(day))//30
                times[customer][0]=plans[newp]
                times[customer][1]=int(day)
                invoices[customer]+=plans[newp]*(times[customer][2]-int(day))//30
        return (invoices,rejected)


if __name__ == '__main__':
    plans = {"basic": 1000, "pro": 2500}
    events1 = [
        "1,subscribe,c1,basic",   # 0
        "5,subscribe,c1,pro",     # 1  already active
        "10,cancel,c2,",          # 2  no active subscription
        "12,subscribe,c2,gold",   # 3  unknown plan
        "21,cancel,c1,",          # 4
        "25,subscribe,c1,pro",    # 5  resubscribe
    ]
    events2 = [
        "1,subscribe,c1,basic",   # 0
        "16,change,c1,pro",       # 1
        "21,change,c1,pro",       # 2  same plan
        "26,change,c1,basic",     # 3
        "9,subscribe,c2,basic",   # 4
        "3,change,c3,pro",        # 5  no active subscription
    ]
    print(Solution.computeInvoices(events1,plans))
    print(Solution.computeInvoices(events2,plans))