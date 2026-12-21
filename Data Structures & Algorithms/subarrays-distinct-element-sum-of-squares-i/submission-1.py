class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        sum = 0
        for i in range(len(nums)):
            for j in range(i, len(nums)):
                b = set(nums[i:j+1])
                l = len(b)
                sum = sum + l*l

        return sum

        
