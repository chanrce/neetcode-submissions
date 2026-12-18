class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen=set(nums)
        longest=0

        for number in nums:
            # first value in sequence if nubmer-1 not in seen
            if number-1 not in seen:
                length=0
                # while consecutive numbers
                while (number+length) in seen:
                    length+=1
                longest=max(length, longest)
        return longest
