# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        l = []
        while head:
            l.append(head.val)
            head = head.next
        i, j = 0, len(l) - 1
        while i < j:
            if l[i] != l[j]: return False
            i+=1 
            j-=1
        return True 
        