# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        if l1 and l2:
            total = l1.val + l2.val
            if total > 9:
                if l1.next:
                    l1.next.val += 1
                elif l2.next:
                    l2.next.val += 1
                else:
                    return ListNode(l1.val + l2.val - 10, ListNode(1, None))
                return ListNode(l1.val + l2.val - 10, self.addTwoNumbers(l1.next, l2.next))
            else:
                return ListNode(l1.val + l2.val, self.addTwoNumbers(l1.next, l2.next))
        elif l1:
            if l1.val > 9:
                if l1.next:
                    l1.next.val += 1
                    return ListNode(l1.val - 10, self.addTwoNumbers(l1.next, None))
                else:
                    return ListNode(l1.val - 10, ListNode(1, None))
            return ListNode(l1.val, self.addTwoNumbers(l1.next, None))
        elif l2:
            if l2.val > 9:
                if l2.next:
                    l2.next.val += 1
                    return ListNode(l2.val - 10, self.addTwoNumbers(l2.next, None))
                else:
                    return ListNode(l2.val - 10, ListNode(1, None))
            return ListNode(l2.val, self.addTwoNumbers(None, l2.next))
        else:
            return None
        
