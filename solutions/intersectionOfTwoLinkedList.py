# 160. Intersection of Two Linked Lists - https://leetcode.com/problems/intersection-of-two-linked-lists/description/
class ListNode:
    def __init__(self, x: int) -> None:
        self.val = x
        self.next: ListNode | None = None


class Solution:
    # optimal solution time: O(n), spece: O(1)
    def getIntersectionNode(
        self, headA: ListNode | None, headB: ListNode | None
    ) -> ListNode | None:
        headALenght = self.calculateLength(headA)
        headBLength = self.calculateLength(headB)

        longest: ListNode | None
        shortest: ListNode | None
        longest, longLength = (
            (headA, headALenght) if headALenght >= headBLength else (headB, headBLength)
        )
        shortest, shortLength = (
            (headA, headALenght) if headALenght < headBLength else (headB, headBLength)
        )

        while longLength > shortLength and longest != None:
            longest = longest.next
            longLength -= 1

        while longest != None and shortest != None:
            if longest == shortest:
                return longest

            longest = longest.next
            shortest = shortest.next

        return None

    def calculateLength(self, head: ListNode | None) -> int:
        length = 0

        while head != None:
            head = head.next
            length += 1

        return length

    # hash set solution
    def getIntersectionNodeSet(
        self, headA: ListNode | None, headB: ListNode | None
    ) -> ListNode | None:
        headAClone = headA
        hashA = set()

        while headAClone != None:
            hashA.add(headAClone)
            headAClone = headAClone.next

        while headB != None:
            if headB in hashA:
                return headB

            headB = headB.next

        return None
