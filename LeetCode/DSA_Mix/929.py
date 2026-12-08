class Solution:
    def numUniqueEmails(self, emails: list[str]) -> int:
        uniq=set()
        count=0
        emails=[e.split('@') for e in emails]
        for email in emails:
            domain=email[1]
            local=email[0]
            full=""
            for c in local:
                if c=='.':
                    continue
                elif c=='+':
                    break
                else:
                    full+=c
            full+='@'+domain
            if full not in uniq:
                count+=1
                uniq.add(full)
        return count    

          