#146. LRU Cache - https://leetcode.com/problems/lru-cache/description/
class Node:
    def __init__(self, key: int = 0, value: int = 0) -> None:
        self.key = key
        self.value = value
        self.prev: Node = self
        self.next: Node = self


class LRUCache:
    def __init__(self, capacity: int) -> None:
        self.capacity = capacity
        self.hashMap: dict[int, Node] = {}
        self.root = Node()

    def get(self, key: int) -> int:
        node = self.hashMap.get(key)
        if node is None:
            return -1

        self._remove(node)
        self._add_to_front(node)
        return node.value

    def put(self, key: int, value: int) -> None:
        node = self.hashMap.get(key)
        if node is not None:
            node.value = value
            self._remove(node)
        else:
            if self.capacity == 0:
                return

            if len(self.hashMap) == self.capacity:
                least_recently_used = self.root.prev
                self._remove(least_recently_used)
                del self.hashMap[least_recently_used.key]

            node = Node(key, value)
            self.hashMap[key] = node

        self._add_to_front(node)

    def _remove(self, node: Node) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev

    def _add_to_front(self, node: Node) -> None:
        node.prev = self.root
        node.next = self.root.next
        self.root.next.prev = node
        self.root.next = node
