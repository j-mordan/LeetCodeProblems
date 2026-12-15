# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        dummy = ListNode(0, None)
        curr = dummy
        while True:
            min_ind = None
            min_val = 0
            for i, l in enumerate(lists):
                if l == None:
                    continue
                elif min_ind == None:
                    min_ind = i
                    min_val = l.val
                elif l.val < min_val:
                    min_val = l.val
                    min_ind = i
            if min_ind == None:
                break
            curr.next = lists[min_ind]
            curr = curr.next
            lists[min_ind] = lists[min_ind].next
        return dummy.next


#notes: use dummy nodes. Also, for problems like these, use heaps to more effiiciently find the minimum value. This solution is O(nk) where n is the total number of nodes and k is the number of lists. Using a heap would reduce it to O(n log k).
#mastery of concept: 3/10 (I need to learn to use heaps, and also the curr.nexxt, curr=curr.next confuses me)