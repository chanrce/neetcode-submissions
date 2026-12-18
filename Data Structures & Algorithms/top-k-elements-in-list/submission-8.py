#BRUTE FORCE SOLUTION
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # hashmap of value and count
        counts = defaultdict(int)
        # go through nums
        for num in nums:
            #for each key seen, val +=1
            counts[num]+=1
        # sort counts by val
        keys=dict(sorted(counts.items(),key=lambda item:item[1], reverse=True))
        # splice by k
        return list(keys.keys())[:k]