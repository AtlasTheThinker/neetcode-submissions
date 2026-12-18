# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 is None and list2 is None:
            return ListNode().next
        new_head = ListNode()
        true_head = new_head

        while list1 or list2:
            if list1 is None:
                new_head.next = list2
                break;
            elif list2 is None:
                new_head.next = list1
                break;
            else:
                print(list1.val, list2.val)
                if list1.val >= list2.val:
                    new_head.next = list2
                    list2 = list2.next
                else:
                    new_head.next = list1
                    list1 = list1.next
                new_head = new_head.next


        return true_head.next



        