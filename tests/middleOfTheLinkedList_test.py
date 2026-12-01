from solutions.middleOfTheLinkedList import ListNode, Solution


def make_linked_list(values):
    nodes = [ListNode(value) for value in values]

    for current, following in zip(nodes, nodes[1:]):
        current.next = following

    head = nodes[0] if nodes else None
    return head, nodes


def test_empty_list_has_no_middle_node():
    assert Solution().middleNode(None) is None


def test_single_node_list_returns_that_node():
    head, nodes = make_linked_list([42])

    assert Solution().middleNode(head) is nodes[0]


def test_odd_length_list_returns_its_middle_node():
    head, nodes = make_linked_list([1, 2, 3, 4, 5])

    assert Solution().middleNode(head) is nodes[2]


def test_even_length_list_returns_the_second_middle_node():
    head, nodes = make_linked_list([1, 2, 3, 4])

    assert Solution().middleNode(head) is nodes[2]
