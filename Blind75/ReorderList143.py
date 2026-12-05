# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        if not head:
            return
        slow = head
        fast = head
        while slow and fast and fast.next:
            fast = fast.next.next
            slow = slow.next
        prev, curr = None, slow
        while curr:
            temp_next = curr.next
            curr.next = prev
            prev = curr
            curr = temp_next
        node = head
        while prev.next:
            temp1 = node.next
            node.next = prev
            temp2 = prev.next
            prev.next = temp1
            prev = temp2
            node = node.next.next

#notes: pay attention to whether while loop condition should be node or node.next
#mastery of concept: 3/10

        