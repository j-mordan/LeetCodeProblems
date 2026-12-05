# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        prev = head
        curr = head
        end = head
        while n > 1 and end.next:
            end = end.next
            n -= 1
        while end and end.next:
            if curr != head:
                prev = prev.next
            end = end.next
            curr = curr.next
        if curr == head:
            return curr.next
        prev.next = curr.next
        return head

#notes: I'm pretty sure i don't need the curr pointer
#mastery of concept: 3/10 (took me way too long to do this)