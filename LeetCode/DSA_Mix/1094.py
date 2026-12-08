class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
        stops=[0]*1001
        for num_pas,start,end in trips:
            stops[start]+=num_pas
            stops[end]-=num_pas
        curr_pas=0
        for change in stops:
            curr_pas+=change
            if curr_pas>capacity:
                return False
        return True