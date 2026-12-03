# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head
        while fast.next and fast.next.next:
            fast = fast.next.next
            slow = slow.next
        prev = None
        curr = slow.next
        slow.next = None
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        
        front, back = head, prev
        # node = ListNode()
        # print(back.next)
        while back:
            temp1 = front.next
            temp2 = back.next
            front.next = back
            back.next = temp1

            front = temp1
            back = temp2
        
        