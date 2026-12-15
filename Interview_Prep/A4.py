from collections import defaultdict
class Solution:
    def reconcile(invoices,payments):
        unmatched=[]
        matched={}
        parsedIn=[n.split(',') for n in invoices]
        parsedPa=[n.split(',') for n in payments]
        parsedPa.sort(key=lambda x:int(x[3]))
        visited=set()
        invoicedetails={}
        for i,c,a,d in parsedIn:
            invoicedetails[i]=(c,a)
        for p,c,a,d,i in parsedPa:
            if i not in invoicedetails:
                unmatched.append(p)
            else:
                if i in visited:
                    unmatched.append(p)
                    continue
                else:
                    if c==invoicedetails[i][0] and a==invoicedetails[i][1]:
                        matched[p]=i
                        visited.add(i)
                    else:
                        unmatched.append(p)
        return (matched,unmatched)

    def missingreference(invoices,payments):
        unmatched=[]
        matched={}
        parsedIn=[n.split(',') for n in invoices]
        parsedPa=[n.split(',') for n in payments]
        parsedPa.sort(key=lambda x:int(x[3]))
        visited=set()
        invoicedetails={}
        for i,c,a,d in parsedIn:
            invoicedetails[i]=(c,a)
        parsedIn.sort(key=lambda x:(int(x[3]),x[0]))
        for p,c,a,d,i in parsedPa:
            if i not in invoicedetails:
                if i=='':
                    found=False
                    for id,cu,am,da in parsedIn:
                        if c==cu and a==am:
                            if id in visited:
                                continue
                            matched[p]=id
                            visited.add(id)
                            found=True
                            break
                    if not found:
                        unmatched.append(p)
                else:
                    unmatched.append(p)
            else:
                if i in visited:
                    unmatched.append(p)
                    continue
                else:
                    if c==invoicedetails[i][0] and a==invoicedetails[i][1]:
                        matched[p]=i
                        visited.add(i)
                    else:
                        unmatched.append(p)
        return (matched,unmatched)

    def payments_credits(invoices, payments):
        parsedIn = [n.split(',') for n in invoices]
        parsedPa = [n.split(',') for n in payments]
        parsedIn.sort(key=lambda x: (int(x[3]), x[0]))   
        parsedPa.sort(key=lambda x: int(x[3]))           

        outstanding = {}              # invoice_id -> cents still owed
        paid = {}                     # invoice_id -> cents paid so far
        owner = {}                    # invoice_id -> customer_id
        order = defaultdict(list)     # customer_id -> invoice ids in (due_day, id) order
        ptr = defaultdict(int)        # customer_id -> index of first possibly-unpaid invoice
        credits = defaultdict(int)    # customer_id -> credit in cents

        for inv_id, cust, amt, _ in parsedIn:
            outstanding[inv_id] = int(amt)
            paid[inv_id] = 0
            owner[inv_id] = cust
            order[cust].append(inv_id)

        for _, customer, amount, _, reference in parsedPa:
            remaining = int(amount)

            # Step 1: the referenced invoice, if it exists, is the customer's and still owes money
            if (reference in owner and owner[reference] == customer
                    and outstanding[reference] > 0):
                used = min(remaining, outstanding[reference])
                outstanding[reference] -= used
                paid[reference] += used
                remaining -= used

            # Step 2: the customer's remaining invoices, oldest due first
            invoices_of_customer = order[customer]
            p = ptr[customer]
            while remaining > 0 and p < len(invoices_of_customer):
                inv_id = invoices_of_customer[p]
                if outstanding[inv_id] == 0:      # already paid (possibly via a reference)
                    p += 1
                    continue
                used = min(remaining, outstanding[inv_id])
                outstanding[inv_id] -= used
                paid[inv_id] += used
                remaining -= used
                if outstanding[inv_id] == 0:
                    p += 1
            ptr[customer] = p

            # Step 3: whatever is left becomes credit
            if remaining > 0:
                credits[customer] += remaining

        invoice_status = {i: (paid[i], outstanding[i]) for i in paid}
        return invoice_status, dict(credits)
            


if __name__=='__main__':
    invoices1 = ["i1,c1,5000,10", "i2,c1,3000,20", "i3,c2,7000,15"]
    payments1 = [
        "p2,c1,3000,6,i2",
        "p1,c1,5000,5,i1",
        "p3,c2,6999,7,i3",
        "p4,c1,5000,8,i1",
        "p5,c2,7000,9,i9",
    ]
    sol=Solution
    print(sol.reconcile(invoices1,payments1))
    invoices2 = ["i1,c1,5000,10", "i2,c1,5000,5", "i3,c1,3000,20", "i4,c2,5000,1"]
    payments2 = [
        "p1,c1,5000,3,",
        "p2,c1,5000,4,",
        "p3,c1,5000,6,",
        "p4,c1,3000,7,i3",
        "p5,c2,3000,8,",
    ]
    print(sol.missingreference(invoices2,payments2))
    invoices3 = ["i1,c1,5000,10", "i2,c1,3000,20", "i3,c2,9000,15"]
    payments3 = [
        "p1,c1,2000,1,i2",
        "p2,c1,4000,2,",
        "p3,c1,3000,3,i1",
        "p4,c2,8000,4,i9",
        "p5,c1,5000,5,",
    ]
    print(sol.payments_credits(invoices3,payments3))