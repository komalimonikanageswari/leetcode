# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        # fast and slow pointer (tortoise and hare algorithm)
        slow = fast = head 
        while fast != None and fast.next != None :
            slow = slow.next # slow moves only 1 step at a time 
            fast = fast.next.next # fast moves 2 steps at a time 
        return slow 