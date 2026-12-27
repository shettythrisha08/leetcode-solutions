class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        seen={}
        for num in arr:
            if num in seen:
                seen[num]+=1
            else:
                seen[num]=1

        freq_set=set(seen.values())

        if len(seen)!=len(freq_set):
            return False
        
        return True