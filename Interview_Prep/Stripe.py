from collections import deque

DISPUTE_FEE = 1500


class Solution:
    
    def compute_balances(events: list[str], delay: int, as_of: int):
        parsed = [e.split(',') for e in events]
        parsed.sort(key=lambda e: int(e[0]))

        state = {}     # merchant -> [available, deque of (release_ts, net)]
        charges = {}   # txn_id -> dict with the charge's details
        rejected = []

        def release(merchant, upto):
            if merchant not in state:
                state[merchant] = [0, deque()]
            s = state[merchant]
            q = s[1]
            while q and q[0][0] <= upto:
                s[0] += q.popleft()[1]
            return s

        for ts, kind, txn, merchant, amt in parsed:
            ts, amt = int(ts), int(amt)
            s = release(merchant, ts)

            if kind == "charge":
                net = amt - (amt * 29 // 1000 + 30)
                s[1].append((ts + delay, net))
                charges[txn] = {
                    "merchant": merchant,
                    "amount": amt,
                    "refunded": 0,
                    "disputed": 0,
                    "status": "none",   # "none" -> "open" -> "won"
                }

            elif kind == "refund":
                c = charges.get(txn)
                if (c is None or c["merchant"] != merchant
                        or c["refunded"] + c["disputed"] + amt > c["amount"]):
                    rejected.append(txn)
                    continue
                c["refunded"] += amt
                s[0] -= amt

            elif kind == "payout":
                if s[0] < amt:
                    rejected.append(txn)
                    continue
                s[0] -= amt

            elif kind == "dispute":
                c = charges.get(txn)
                if (c is None or c["merchant"] != merchant
                        or c["status"] != "none"
                        or c["refunded"] + amt > c["amount"]):
                    rejected.append(txn)
                    continue
                c["disputed"] = amt
                c["status"] = "open"
                s[0] -= amt + DISPUTE_FEE

            elif kind == "dispute_won":
                c = charges.get(txn)
                if (c is None or c["merchant"] != merchant
                        or c["status"] != "open"):
                    rejected.append(txn)
                    continue
                c["status"] = "won"
                s[0] += c["disputed"]     # fee is NOT returned

        result = {}
        for merchant in state:
            s = release(merchant, as_of)
            result[merchant] = (s[0], sum(net for _, net in s[1]))
        return result, rejected


if __name__ == '__main__':
    events = [
        "1,charge,t1,m1,10000",
        "2,charge,t2,m1,5000",
        "12,dispute,t1,m1,10000",
        "13,payout,p1,m1,4000",
        "20,refund,t1,m1,100",
        "25,dispute_won,t1,m1,0",
        "26,payout,p2,m1,13000",
    ]
    print(Solution.compute_balances(events, 10, 40))
    # ({'m1': (5, 0)}, ['p1', 't1'])