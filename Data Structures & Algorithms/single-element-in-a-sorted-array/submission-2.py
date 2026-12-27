class Solution:

    def singleNonDuplicate(self, nums: List[int]) -> int:
        val = self.binary(0, len(nums)-1, nums)
        return val

    def binary(self,left, right, nums):
        
        mid = left + (right-left)//2

        # Now we will find the pair for mid index
        if mid - 1 >= 0 and nums[mid-1] == nums[mid]:

            if (mid - left) % 2 == 0:
                # Left side odd
                right = mid - 2
                return self.binary(left, right, nums)
            else:
                left = mid + 1
                return self.binary(left, right, nums)
        
        elif mid + 1 <= len(nums)-1 and nums[mid+1] == nums[mid]:
            if (mid - 1 - left) % 2 == 0:
                right = mid - 1
                return self.binary(left, right, nums)
            else:
                left = mid + 2 
                return self.binary(left, right, nums)  

        else:
            return nums[mid]         

        