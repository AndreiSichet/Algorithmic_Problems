from collections import defaultdict, deque

MAXIMUM_AMOUNT = 100000


class CardState:
    def __init__(self):
        self.vel_window = deque()      # timestamps of approved txns (60 s window)
        self.spend_window = deque()    # (time, amount) of approved txns (3600 s window)
        self.spend_total = 0           # running sum of spend_window
        self.last_time = None
        self.last_country = None


class Solution:

    def screen(self, events):
        parsed = [n.split(',') for n in events]
        parsed.sort(key=lambda n: int(n[0]))
        rejected = []
        txn_history = defaultdict(deque)
        for time_str, txn_id, card_id, merchant_id, amount, country in parsed:
            time = int(time_str)
            window = txn_history[card_id]
            while window and window[0] < time - 60:
                window.popleft()
            if len(window) >= 3:
                rejected.append(txn_id)
            else:
                window.append(time)
        return rejected

    def limit(self, events):
        parsed = [n.split(',') for n in events]
        parsed.sort(key=lambda n: int(n[0]))

        rejected = []
        vel_history = defaultdict(deque)   # card_id -> deque of timestamps
        spend_window = defaultdict(deque)  # card_id -> deque of (time, amount)
        spend_totals = defaultdict(int)    # card_id -> current 1-hour spend total

        for time_str, txn_id, card_id, merchant_id, amount_str, country in parsed:
            time = int(time_str)
            amount = int(amount_str)

            # 1. Evict expired events from both windows
            v_win = vel_history[card_id]
            while v_win and v_win[0] < time - 60:
                v_win.popleft()
            s_win = spend_window[card_id]
            while s_win and s_win[0][0] < time - 3600:
                _, old_amt = s_win.popleft()
                spend_totals[card_id] -= old_amt

            # 2. Check velocity rule first, then spend rule
            if len(v_win) >= 3:
                rejected.append((txn_id, 'velocity'))
            elif spend_totals[card_id] + amount > MAXIMUM_AMOUNT:
                rejected.append((txn_id, 'spend'))
            else:
                # 3. Accepted: record in both windows
                v_win.append(time)
                s_win.append((time, amount))
                spend_totals[card_id] += amount
        return rejected

    def screen_geo(self, events):
        parsed = [n.split(',') for n in events]
        parsed.sort(key=lambda n: int(n[0]))
        rejected = []
        cards = defaultdict(CardState)
        for time_str, txn_id, card_id, merchant_id, amount_str, country in parsed:
            time = int(time_str)
            amount = int(amount_str)
            state = cards[card_id]
            while state.vel_window and state.vel_window[0] < time - 60:
                state.vel_window.popleft()
            while state.spend_window and state.spend_window[0][0] < time - 3600:
                _, old_amt = state.spend_window.popleft()
                state.spend_total -= old_amt
            if len(state.vel_window) >= 3:
                rejected.append((txn_id, 'velocity'))
            elif (state.last_time is not None
                  and country != state.last_country
                  and time - state.last_time <= 600):
                rejected.append((txn_id, 'geo'))
            elif state.spend_total + amount > MAXIMUM_AMOUNT:
                rejected.append((txn_id, 'spend'))
            else:
                state.vel_window.append(time)
                state.spend_window.append((time, amount))
                state.spend_total += amount
                state.last_time = time
                state.last_country = country
        return rejected

    def screen_scored(self, events):
        parsed = [n.split(',') for n in events]
        parsed.sort(key=lambda n: int(n[0]))

        decisions = {}
        approved_volume = {}
        cards = defaultdict(CardState)

        for time_str, txn_id, card_id, merchant_id, amount_str, country in parsed:
            time = int(time_str)
            amount = int(amount_str)
            state = cards[card_id]

            # Ensure every merchant is present
            if merchant_id not in approved_volume:
                approved_volume[merchant_id] = 0

            # 1. Evict expired entries
            while state.vel_window and state.vel_window[0] < time - 60:
                state.vel_window.popleft()
            while state.spend_window and state.spend_window[0][0] < time - 3600:
                _, old_amt = state.spend_window.popleft()
                state.spend_total -= old_amt

            # 2. Evaluate all three rules independently
            triggered = []
            score = 0

            if len(state.vel_window) >= 3:
                triggered.append('velocity')
                score += 50

            if (state.last_time is not None
                    and country != state.last_country
                    and time - state.last_time <= 600):
                triggered.append('geo')
                score += 40

            if state.spend_total + amount > MAXIMUM_AMOUNT:
                triggered.append('spend')
                score += 30

            # 3. Determine decision
            if score >= 80:
                status = 'declined'
            elif score >= 40:
                status = 'review'
            else:
                status = 'approved'

            decisions[txn_id] = (status, triggered)

            # 4. Only approved transactions update state
            if status == 'approved':
                state.vel_window.append(time)
                state.spend_window.append((time, amount))
                state.spend_total += amount
                state.last_time = time
                state.last_country = country
                approved_volume[merchant_id] += amount

        return decisions, approved_volume


if __name__ == '__main__':
    sol = Solution()
    events1 = [
        '66,t6,cB,m1,100,US',
        '1,t1,cA,m1,1000,US',
        '10,t2,cA,m1,2000,US',
        '20,t3,cA,m2,1500,US',
        '30,t4,cA,m1,500,US',
        '65,t5,cA,m1,700,US',
        '70,t7,cA,m1,100,US',
    ]
    print(sol.screen(events1))
    events2 = [
        "0,t1,cA,m1,60000,US",
        "100,t2,cA,m1,30000,US",
        "200,t3,cA,m1,15000,US",
        "300,t4,cA,m1,10000,US",
        "3650,t5,cA,m1,50000,US",
        "1000,b1,cB,m2,100,US",
        "1010,b2,cB,m2,100,US",
        "1020,b3,cB,m2,100,US",
        "1030,b4,cB,m2,100,US",
    ]
    print(sol.limit(events2))
    events3 = [
        "0,t1,cA,m1,1000,US",
        "300,t2,cA,m1,1000,RO",
        "500,t3,cA,m1,1000,US",
        "1000,t4,cA,m1,1000,RO",
        "1200,t5,cA,m1,1000,RO",
        "1300,t6,cA,m1,1000,US",
        "2000,b1,cB,m1,100,US",
        "2010,b2,cB,m1,100,US",
        "2020,b3,cB,m1,100,US",
        "2030,b4,cB,m1,100,RO",
    ]
    print(sol.screen_geo(events3))
    events4 = [
        "0,t1,cA,m1,60000,US",
        "100,t2,cA,m1,50000,US",
        "200,t3,cA,m2,5000,RO",
        "1000,b1,cB,m1,100,US",
        "1010,b2,cB,m1,100,US",
        "1020,b3,cB,m1,100,US",
        "1030,b4,cB,m1,100,US",
        "1040,b5,cB,m1,100,RO",
    ]
    print(sol.screen_scored(events4))