class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        sum = 0
        for i in range(len(nums)):
            unique = set()
            for j in range(i, len(nums)):
                unique.add(nums[j])
                l = len(unique)
                sum = sum + l*l

        return sum

        
