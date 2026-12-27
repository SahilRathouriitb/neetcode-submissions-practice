class Solution:

    def singleNonDuplicate(self, nums: List[int]) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right:
        
            mid = left + (right-left)//2

            # Now we will find the pair for mid index
            if mid - 1 >= 0 and nums[mid-1] == nums[mid]:

                if (mid - left) % 2 == 0:
                    # Left side odd
                    right = mid - 2
                else:
                    left = mid + 1
            
            elif mid + 1 <= len(nums)-1 and nums[mid+1] == nums[mid]:
                if (mid - 1 - left) % 2 == 0:
                    right = mid - 1
                else:
                    left = mid + 2   

            else:
                return nums[mid]         

            