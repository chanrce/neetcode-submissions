# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # dummy value in case we remove from start of list
        dummy=ListNode()
        dummy.val=0
        dummy.next=head

        # fast and slow pointers at beginning
        fast=dummy
        slow=dummy
        
        # make gap between fast and slow pointers to remove from end of list
        for space in range(n):
            fast=fast.next
        
        # go through list until fast reaches end
        while fast.next:
            fast=fast.next
            slow=slow.next
        print("slow:", slow.val)
        print("fast:", fast.val)
        print("target:", slow.next.val)
        slow.next=slow.next.next

        return dummy.next

        