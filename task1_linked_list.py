
from __future__ import annotations
from dataclasses import dataclass
from typing import Optional, Iterable, Tuple, List

@dataclass
class Node:
    value: int
    next: Optional['Node'] = None

class SinglyLinkedList:
    def __init__(self, head: Optional[Node]=None) -> None:
        self.head = head

    @staticmethod
    def from_iterable(it: Iterable[int]) -> 'SinglyLinkedList':
        head = tail = None
        for x in it:
            n = Node(x)
            if head is None:
                head = tail = n
            else:
                tail.next = n  # type: ignore
                tail = n
        return SinglyLinkedList(head)

    def to_list(self) -> List[int]:
        out, cur = [], self.head
        while cur:
            out.append(cur.value)
            cur = cur.next
        return out

    # --- Reverse in place ---
    def reverse(self) -> None:
        prev, cur = None, self.head
        while cur:
            nxt = cur.next
            cur.next = prev
            prev, cur = cur, nxt
        self.head = prev
    # Складність: O(n) часу, O(1) пам'яті.

    # --- Merge two sorted lists ---
    @staticmethod
    def merge_sorted(a: Optional[Node], b: Optional[Node]) -> Optional[Node]:
        dummy = Node(0); tail = dummy
        while a and b:
            if a.value <= b.value:
                tail.next = a; a = a.next
            else:
                tail.next = b; b = b.next
            tail = tail.next
        tail.next = a if a else b
        return dummy.next

    # --- Merge sort (stable) ---
    def sort(self) -> None:
        def split(head: Optional[Node]) -> Tuple[Optional[Node], Optional[Node]]:
            if head is None or head.next is None:
                return head, None
            slow, fast = head, head.next
            while fast and fast.next:
                slow = slow.next  # type: ignore
                fast = fast.next.next
            mid = slow.next  # type: ignore
            slow.next = None  # type: ignore
            return head, mid

        def merge_sort(head: Optional[Node]) -> Optional[Node]:
            if head is None or head.next is None:
                return head
            left, right = split(head)
            return SinglyLinkedList.merge_sorted(merge_sort(left), merge_sort(right))

        self.head = merge_sort(self.head)
    # Складність: O(n log n) часу, O(log n) рекурсивної глибини.

# --------- Demo ----------
if __name__ == "__main__":
    data1 = [7, 3, 9, 1, 4, 8]
    data2 = [0, 2, 5, 6, 10]
    L1 = SinglyLinkedList.from_iterable(data1)
    L2 = SinglyLinkedList.from_iterable(data2)
    print("Початковий L1:", L1.to_list())
    L1.reverse()
    print("Після reverse L1:", L1.to_list())
    L1.sort()
    print("Після sort L1:", L1.to_list())
    # Злиття відсортованих (L1 вже відсортований, L2 відсортований з коробки)
    merged_head = SinglyLinkedList.merge_sorted(L1.head, L2.head)
    merged = SinglyLinkedList(merged_head)
    print("Злитий L:", merged.to_list())
