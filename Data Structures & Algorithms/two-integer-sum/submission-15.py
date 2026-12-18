class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #create seen dict
        seen=defaultdict()
        #go through nums
        for i, val in enumerate(nums):
            #if search=target-val in seen
            search = target - val
            if search in seen:
                return [seen[search],i]
            #else add nums[i] to dict 
            else:
                seen[val]=i
