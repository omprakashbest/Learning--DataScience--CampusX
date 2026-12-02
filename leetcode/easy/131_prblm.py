"""
-> Palindrome Linked List

Given the head of a singly linked list, return true if it is a palindrome or false otherwise.

"""

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
        
class Solution:
    def isPalindrome(self, head: ListNode | None) -> ListNode | None:
        if not head:
            return True
        
        res = []
        curr = head
        while curr:
            res.append(curr.val)
            curr = curr.next
            
        l, r = 0, len(res) - 1
        
        while l < r:
            if res[l] != res[r]:
                return False
            
            l += 1
            r -= 1
        return True