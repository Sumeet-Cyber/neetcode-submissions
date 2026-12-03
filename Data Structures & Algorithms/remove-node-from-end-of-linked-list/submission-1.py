# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = head
        dummy2 = ListNode(val = None, next = head)
        while dummy:
            dummy = dummy.next
            if n > 0:
                n -= 1
            else:
                dummy2 = dummy2.next
        dummy2.next = dummy2.next.next

        return head if dummy2.val != None else dummy2.next