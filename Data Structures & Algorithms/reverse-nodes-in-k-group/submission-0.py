# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        """
        Reverse nodes in groups of k in-place.
        Leave the remaining nodes unchanged if fewer than k nodes remain.
        """

        dummy = ListNode(0, head)
        group_prev = dummy

        while True:
            # Find the kth node to ensure a complete group exists.
            kth = group_prev
            for _ in range(k):
                kth = kth.next
                if not kth:
                    return dummy.next

            group_next = kth.next

            # Reverse the current group.
            prev, curr = group_next, group_prev.next

            while curr != group_next:
                nxt = curr.next  # Preserve the next node before changing the pointer.
                curr.next = prev
                prev = curr
                curr = nxt

            # Reconnect the reversed group to the surrounding nodes.
            old_group_head = group_prev.next
            group_prev.next = kth
            group_prev = old_group_head