# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        nodes = set() 
        tail = head
        while tail:
            if tail in nodes: return True
            nodes.add(tail)
            tail = tail.next
        return False
        