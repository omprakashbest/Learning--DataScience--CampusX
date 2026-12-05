"""
-> Merge Two Sorted Lists

You are given the heads of two sorted linked lists list1 and list2.

Merge the two lists into one sorted list. The merged list must contain all the original nodes, with their links rearranged so that 
the values are in non-decreasing order.

return the head of the merged linked list.
"""


from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # Create a dummy node to simplify the logic
        dummy = ListNode()
        curr = dummy

        # Traverse both lists and merge them
        while list1 and list2:
            if list1.val < list2.val:
                curr.next = list1
                list1 = list1.next
            else:
                curr.next = list2
                list2 = list2.next
            curr = curr.next

        # Append any remaining nodes from either list
        curr.next = list1 or list2

        return dummy.next
    