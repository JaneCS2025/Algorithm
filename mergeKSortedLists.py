import heapq

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def mergeKLists(lists):
        heap = []
        for i, node in enumerate(lists):
            if node:
                heapq.heappush(heap, (node.val, i, node))
        dummy = ListNode()
        tail = dummy

        while heap:
            val, i, node = heapq.heappop(heap)
            tail.next = node
            tail = tail.next
            if node.next:
                heapq.heappush(heap, (node.next.val, i, node.next))
        return dummy.next

def build(values):
    dummy = ListNode()
    tail = dummy
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next      
    
def show(head):
    parts = []
    while head:
        parts.append(str(head.val))
        head = head.next
    return "->".join(parts) + "->None" if parts else "None"

print(show(mergeKLists([build([1, 4, 5]), build([1, 3, 4]), build([2, 6])])))  # 1->1->2->3->4->4->5->6->None
print(show(mergeKLists([])))                                                   # None
print(show(mergeKLists([build([])])))                                          # None
print(show(mergeKLists([build([1]), build([]), build([0])]))) 