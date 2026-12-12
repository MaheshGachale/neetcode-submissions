# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # Calculate number of nodes present in the list
        N = 0
        cur = head
        while cur:
            N += 1
            cur = cur.next

        # Node From End of Linked List
        remove_index = N-n

        # edge case for 2nd test case if remove_index
        if remove_index == 0:
            return head.next

        # Travese through list and if previos node index is matched with remove_index then cur.next = curr.next.next
        cur = head
        for i in range(N-1):
            if (i+1) == remove_index:
                cur.next = cur.next.next
                break
            cur = cur.next
        return head
