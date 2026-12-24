class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        i = 0
        j = k-1
        sum = 0
        output = 0 
        for s in range(i, k):
            sum += arr[s]
        if sum >= k*threshold:
            output += 1
        
        while j < len(arr)-1:
            sum = sum - arr[i]
            sum = sum + arr[j+1]

            if sum >= k*threshold:
                output += 1
            i += 1
            j += 1 
        return output
        