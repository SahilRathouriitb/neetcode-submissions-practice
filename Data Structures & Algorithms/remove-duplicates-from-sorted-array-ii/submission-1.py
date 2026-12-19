class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        p = 0 
        i = 0

        while i < len(nums):

            if i + 1 < len(nums) and nums[i] != nums[i+1]:
                nums[p] = nums[i]
                p += 1
            
            elif i+1 < len(nums) and nums[i] == nums[i+1]:
                count = 1
                nums[p] = nums[i]
                p += 1

                while i < len(nums):
                    if i+1 < len(nums) and nums[i] == nums[i+1]:
                        i += 1
                        count += 1
                    
                    elif i+1 < len(nums) and nums[i] != nums[i+1]:
                        break

                    elif i+1 == len(nums):
                        break
                if count >= 2:
                    nums[p] = nums[i]
                    p += 1
            elif i+1 == len(nums):
                nums[p] = nums[i]
                p += 1

            i += 1
        return p

        