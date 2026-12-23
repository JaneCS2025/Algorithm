class ListNode:
    def __init__(self, data=0, next=None):
        self.data = data
        self.next = next
    
def removeNthFromEnd(head, n):
    dummy = ListNode()
    fast = dummy
    slow = dummy
    dummy.next = head

    for _ in range(n+1):
        fast = fast.next

    while fast:
        fast = fast.next
        slow = slow.next
    
    slow.next = slow.next.next

    return head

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
        parts.append(str(head.data))
        head = head.next
    
    return '->'.join(parts) + '->None' if parts else 'None'

print(show(removeNthFromEnd(build([1, 2, 3, 4, 5]), 2)))  # 1->2->3->5->None
print(show(removeNthFromEnd(build([1]), 1)))               # None
print(show(removeNthFromEnd(build([1, 2]), 1)))            # 1->None
print(show(removeNthFromEnd(build([1, 2]), 2)))  