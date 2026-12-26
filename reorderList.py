class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# def reorderList(head):
#     if not head or not head.next:
#         return

#     # 1. find middle: slow ends at end of first half
#     slow = head
#     fast = head
#     while fast.next and fast.next.next:
#         slow = slow.next
#         fast = fast.next.next


#     second = slow.next
#     slow.next = None

#     prev = None
#     cur = second      # 3-> 4-> None      prev: 3->None   curr: 4->None   prev: 4->3->None
#     while cur:           
#         nxt = cur.next
#         cur.next = prev   
#         prev = cur
#         cur = nxt
#     second = prev # 4->3->None

#     # 3. merge alternately
#     first = head # 1->2->3->4->None
#     while second:   # 4->3->None            
#         n1 = first.next #2
#         n2 = second.next #3
#         first.next = second #1->4->2->3
#         second.next = n1 
#         first = n1
#         second = n2 


def reorderList(head):
    if not head or not head.next:
        return 

    slow = head
    fast = head

    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next
    
    second = slow.next
    slow.next = None

    curr = second
    prev = None
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    
    second = prev
    first = head

    while second:
        n1 = first.next
        n2 = second.next
        first.next = second
        second.next = n1
        first = n1
        second = n2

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


for vals in [[1, 2, 3, 4], [1, 2, 3, 4, 5], [1], [1, 2]]:
    h = build(vals)
    reorderList(h)
    print(show(h))
# 1->4->2->3->None
# 1->5->2->4->3->None
# 1->None
# 1->2->None