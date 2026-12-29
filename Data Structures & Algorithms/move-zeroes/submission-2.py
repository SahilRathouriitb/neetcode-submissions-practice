class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        p1 = 0
        p2 = 0


        while p1 < len(nums) and p2 < len(nums):

            while p1 < len(nums):
                if nums[p1] == 0:
                    break
                p1 += 1
            
            while p2 < len(nums):
                if nums[p2] != 0:
                    break
                p2 += 1
            
            if p1 == len(nums) or p2 == len(nums):
                break

            if p1 < p2:
                nums[p1], nums[p2] = nums[p2], nums[p1]
                p1 += 1
                p2 += 1
            elif p2 < p1:
                p2 += 1
