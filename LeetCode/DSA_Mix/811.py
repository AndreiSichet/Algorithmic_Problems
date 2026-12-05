from collections import Counter

class Solution:
    def subdomainVisits(self, cpdomains: list[str]) -> list[str]:
        counts = Counter()
        
        for entry in cpdomains:
            count, domain = entry.split()
            count = int(count)
            parts = domain.split('.')
            
            for i in range(len(parts)):
                sub = '.'.join(parts[i:])
                counts[sub] += count
                
        return [f"{count} {domain}" for domain, count in counts.items()]
