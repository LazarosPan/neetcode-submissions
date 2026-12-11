# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(
        self, l1: Optional[ListNode], l2: Optional[ListNode]
    ) -> Optional[ListNode]:

        result = ListNode()  # Dummy node to simplify list construction
        current = result     # Pointer used to build the result list
        carry = 0            # Carry from the previous addition

        # Continue while either list has nodes OR a carry remains
        while l1 or l2 or carry:

            # Get current digit, or 0 if the list is exhausted
            l1_val = l1.val if l1 else 0
            l2_val = l2.val if l2 else 0

            # Add both digits and the previous carry
            SUM = l1_val + l2_val + carry

            # Extract the digit to store (e.g. 18 % 10 = 8)
            digit = SUM % 10

            # Calculate carry for next iteration (e.g. 18 // 10 = 1)
            carry = SUM // 10

            # Create a new node containing the calculated digit
            current.next = ListNode(digit)

            # Move the result pointer to the newly created node
            current = current.next

            # Move l1 forward if it still has nodes
            if l1:
                l1 = l1.next

            # Move l2 forward if it still has nodes
            if l2:
                l2 = l2.next

        # Skip the dummy node and return the actual result
        return result.next
