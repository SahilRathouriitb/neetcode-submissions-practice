class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:

        m = 0 

        k = len(arr)-1
        while k >= 0:

            if k == len(arr)-1:
                m = max(m, arr[k])
                arr[k] = -1
                k -= 1
    
            
            else:
                b = arr[k]
                arr[k] = m
                m = max(m, b)
                k -= 1
            
            
            
        
        return arr
            
            

        