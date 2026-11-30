# 141. Linked List Cycle - https://leetcode.com/problems/linked-list-cycle/description/
# Definition for singly-linked list.
class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None


class Solution:
    def hasCycle(self, head: ListNode | None) -> bool:
        slow = head
        fast = head.next if head else None
        while slow and fast:
            slow = slow.next
            fast = fast.next.next if fast.next else None

            if slow == fast:
                return True

        return False
