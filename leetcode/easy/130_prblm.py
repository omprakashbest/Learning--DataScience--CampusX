"""
-> Remove Duplicates from Sorted list

Given the head of a sorted linked list, delete all duplicates such that each element appears only once, Return the linked list
sorted as well.

"""

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
        
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        curr = head
        
        while curr and curr.next:
            if curr.val == curr.next.val:
                curr.next = curr.next.next 
            else:
                curr = curr.next
        return head

