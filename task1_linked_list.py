from __future__ import annotations
from dataclasses import dataclass
from typing import Optional, Iterable, Tuple


@dataclass
class Node:
    value: int
    next: Optional["Node"] = None


class LinkedList:
    def __init__(self, values: Iterable[int] = ()):
        self.head: Optional[Node] = None
        for v in values:
            self.append(v)

    def append(self, value: int) -> None:
        new_node = Node(value)
        if not self.head:
            self.head = new_node
            return
        cur = self.head
        while cur.next:
            cur = cur.next
        cur.next = new_node

    def to_list(self):
        res = []
        cur = self.head
        while cur:
            res.append(cur.value)
            cur = cur.next
        return res

    # 1) Reverse
    def reverse(self) -> None:
        prev = None
        cur = self.head
        while cur:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
        self.head = prev

    # 2) Merge sort for linked list
    def sort(self) -> None:
        self.head = merge_sort(self.head)


def split_middle(head: Optional[Node]) -> Tuple[Optional[Node], Optional[Node]]:
    if head is None or head.next is None:
        return head, None

    slow, fast = head, head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    mid = slow.next
    slow.next = None
    return head, mid


def merge_sorted(a: Optional[Node], b: Optional[Node]) -> Optional[Node]:
    dummy = Node(0)
    tail = dummy

    while a and b:
        if a.value <= b.value:
            tail.next = a
            a = a.next
        else:
            tail.next = b
            b = b.next
        tail = tail.next

    tail.next = a or b
    return dummy.next


def merge_sort(head: Optional[Node]) -> Optional[Node]:
    if head is None or head.next is None:
        return head
    left, right = split_middle(head)
    left = merge_sort(left)
    right = merge_sort(right)
    return merge_sorted(left, right)


def merge_two_sorted_lists(l1: LinkedList, l2: LinkedList) -> LinkedList:
    merged = LinkedList()
    merged.head = merge_sorted(l1.head, l2.head)
    return merged


if __name__ == "__main__":
    ll = LinkedList([4, 2, 5, 1, 3])
    print("Original:", ll.to_list())
    ll.reverse()
    print("Reversed:", ll.to_list())
    ll.sort()
    print("Sorted:", ll.to_list())

    a = LinkedList([1, 3, 5])
    b = LinkedList([2, 4, 6])
    m = merge_two_sorted_lists(a, b)
    print("Merged:", m.to_list())
