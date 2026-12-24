# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        # get the elements into an array 
        temp = head 
        lst = []
        while temp != None :
            lst.append(temp.val)
            temp = temp.next 
        # traverse from the end of the array and put the elements in the linked list 
        curr = head 
        for i in range(len(lst)-1,-1,-1) :
            curr.val = lst[i]
            curr = curr.next 
        return head