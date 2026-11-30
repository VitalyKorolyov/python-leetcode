from solutions.linkedListCycle import ListNode, Solution


def make_linked_list(values):
    nodes = [ListNode(value) for value in values]

    for current, following in zip(nodes, nodes[1:]):
        current.next = following

    head = nodes[0] if nodes else None
    return head, nodes


def test_empty_list_has_no_cycle():
    assert Solution().hasCycle(None) is False


def test_single_node_without_self_loop_has_no_cycle():
    head, _ = make_linked_list([1])

    assert Solution().hasCycle(head) is False


def test_acyclic_list_with_multiple_nodes_has_no_cycle():
    head, _ = make_linked_list([1, 2, 3])

    assert Solution().hasCycle(head) is False


def test_single_node_pointing_to_itself_has_a_cycle():
    head, nodes = make_linked_list([1])
    nodes[0].next = nodes[0]

    assert Solution().hasCycle(head) is True


def test_tail_pointing_to_a_middle_node_has_a_cycle():
    head, nodes = make_linked_list([1, 2, 2, 4])
    nodes[-1].next = nodes[1]

    assert Solution().hasCycle(head) is True
