# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def nodesBetweenCriticalPoints(self, head: Optional[ListNode]) -> List[int]:

        i  = 0
        fci = None
        pci = None
        prev_val = None
        temp = head
        output = [-1,-1]

        while temp.next != None:

            if prev_val == None:
                prev_val = temp.val
                temp = temp.next
                i += 1
                continue
            
            if (temp.val > prev_val and temp.val > temp.next.val) or (temp.val < prev_val and temp.val < temp.next.val):
                # Crititcal point
                if pci == None:
                    pci = i 
                    fci = i
                    
                
                else:
                    output[1] = max(output[1], i-fci)
                    if output[0] == -1:
                        output[0] = i - pci
                    else:
                        output[0] = min(output[0], i-pci)
                    pci = i 

            prev_val = temp.val
            i += 1
            temp = temp.next
        return output





        