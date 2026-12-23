
class Solution:
    def mergeInBetween(self, list1: Optional[ListNode], a: int, b: int, list2: Optional[ListNode]) -> Optional[ListNode]:

        # Step 1 - construct linked list out out list2 and keep head tail pointers
        head2 = list2
        tail2 = head2
        while tail2.next != None:
            tail2 = tail2.next

        
        # Part 1
        head1 = None
        tail1 = None
        if a != 0:
            head1 = list1
            tail1 = head1
            for i in range(1, a):
                tail1 = tail1.next


        # Part 3
        head3 = None
        if tail1 != None:
            temp = tail1 
            for i in range(a,b+1):
                temp = temp.next
            head3 = temp.next
        else:
            temp = list1
            for i in range(a,b):
                temp = temp.next
            head3 = temp.next



    
        # Integration
        if head1 == None:
            head1 = head2
            tail2.next = head3

        else:
            tail1.next = head2
            tail2.next = head3

        return head1

            

        