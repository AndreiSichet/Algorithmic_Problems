class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        freq={}
        for num in arr:
            freq[num]=freq.get(num,0)+1
        uniq=set()
        for f in freq.values():
            if f in uniq:
                return False
            else:
                uniq.add(f)
        return True