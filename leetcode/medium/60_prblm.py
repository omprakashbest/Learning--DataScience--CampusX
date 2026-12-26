"""
-> Swapping Nodes in a Linked List

You are given the head of a linked list, and an integer k.

Return the head of the linked list after swapping the values of the k^th node from the beginning and the k^th node from the end 
(the list is 1-indexed).

"""

from typing import Optional

class ListNode:
    # Each node stores a value and a link to the next node (None at the tail).
    def __init__(self, val=0, next=None):
        self.val = val 
        self.next = next
        
class Solution:
    def swapNodes(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        # The head is position 1, so move k - 1 steps to reach position k.
        curr = head
        for i in range(k - 1):
            curr = curr.next

        # Save the kth node from the start before moving curr again.
        left = curr

        # Keep right exactly k - 1 steps behind curr. When curr reaches
        # the last node, right is the kth node from the end.
        right = head
        while curr.next:
            curr = curr.next
            right = right.next

        # Swap only the values, leaving all node links unchanged.
        left.val, right.val = right.val, left.val
        return head


# Example: 1 -> 2 -> 3 -> 4 -> 5, k = 2
# The second node from the start holds 2; the second from the end holds 4.
# After swapping: 1 -> 4 -> 3 -> 2 -> 5
