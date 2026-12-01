# 876. Middle of the Linked List - https://leetcode.com/problems/middle-of-the-linked-list/
# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        slow = head
        fast = head.next if head else None

        while slow and fast:
            fast = fast.next.next if fast.next else None
            slow = slow.next

        return slow
