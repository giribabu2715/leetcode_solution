# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        if not head:
            return
        temp=head
        count=0
        while temp is not None:
            temp=temp.next
            count+=1
        new=head
        for i in range(count//2):
            new=new.next
            
        return new
