"""Day 13: reverse a singly linked list iteratively."""

from dataclasses import dataclass


@dataclass
class ListNode:
    value: int
    next: "ListNode | None" = None


def reverse_list(head: ListNode | None) -> ListNode | None:
    """Reverse the list in place and return the new head."""
    previous = None
    current = head
    while current is not None:
        following = current.next
        current.next = previous
        previous = current
        current = following
    return previous


def to_values(head: ListNode | None) -> list[int]:
    values = []
    while head is not None:
        values.append(head.value)
        head = head.next
    return values


if __name__ == "__main__":
    head = ListNode(1, ListNode(2, ListNode(3, ListNode(4))))
    assert to_values(reverse_list(head)) == [4, 3, 2, 1]
    assert to_values(reverse_list(ListNode(7))) == [7]
    assert reverse_list(None) is None
    print("All reverse-linked-list checks passed.")
