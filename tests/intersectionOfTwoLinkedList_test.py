import pytest

from solutions.intersectionOfTwoLinkedList import ListNode, Solution


def make_linked_list(values):
    nodes = [ListNode(value) for value in values]

    for current, following in zip(nodes, nodes[1:]):
        current.next = following

    return (nodes[0] if nodes else None), nodes


@pytest.mark.parametrize(
    ("head_a_values", "head_b_values"),
    [
        ([], [1, 2]),
        ([1, 2], []),
        ([], []),
    ],
    ids=["empty-a", "empty-b", "both-empty"],
)
def test_empty_list_has_no_intersection(head_a_values, head_b_values):
    head_a, _ = make_linked_list(head_a_values)
    head_b, _ = make_linked_list(head_b_values)

    assert Solution().getIntersectionNode(head_a, head_b) is None


def test_returns_shared_node_by_identity_and_preserves_both_lists():
    head_a, nodes_a = make_linked_list([1, 2])
    head_b, nodes_b = make_linked_list([3, 4, 5])
    shared_head, shared_nodes = make_linked_list([8, 9])
    nodes_a[-1].next = shared_head
    nodes_b[-1].next = shared_head

    result = Solution().getIntersectionNode(head_a, head_b)

    assert result is shared_head
    assert [node.next for node in nodes_a] == [nodes_a[1], shared_head]
    assert [node.next for node in nodes_b] == [nodes_b[1], nodes_b[2], shared_head]
    assert [node.next for node in shared_nodes] == [shared_nodes[1], None]


def test_disjoint_lists_with_equal_values_do_not_intersect():
    head_a, nodes_a = make_linked_list([1, 2, 3])
    head_b, nodes_b = make_linked_list([1, 2, 3])

    assert Solution().getIntersectionNode(head_a, head_b) is None
    assert all(left is not right for left in nodes_a for right in nodes_b)


def test_identical_list_heads_intersect_at_the_head():
    head, nodes = make_linked_list([1, 2, 3])

    result = Solution().getIntersectionNode(head, head)

    assert result is head
    assert [node.next for node in nodes] == [nodes[1], nodes[2], None]
