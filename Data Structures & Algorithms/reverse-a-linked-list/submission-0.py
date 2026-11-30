# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None or head.next is None:
            return head
        nn = head.next
        ptr = head
        temp = ListNode(head)
        while nn:
            head.next = temp
            temp = head
            head = nn
            nn = nn.next
        ptr.next = None
        head.next = temp
        return head