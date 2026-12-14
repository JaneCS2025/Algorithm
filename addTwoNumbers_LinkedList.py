"""
You are given two non-empty linked lists representing two non-negative integers. The digits are stored in reverse order, and each of their nodes contains a single digit. Add the two numbers and return the sum as a linked list.
You may assume the two numbers do not contain any leading zero, except the number 0 itself.

Input: l1 = [2,4,3], l2 = [5,6,4]
Output: [7,0,8]
Explanation: 342 + 465 = 807.

Input: l1 = [0], l2 = [0]
Output: [0]

Input: l1 = [9,9,9,9,9,9,9], l2 = [9,9,9,9]
Output: [8,9,9,9,0,0,0,1]

"""

class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# Way1
class Solution:
    def addTwoNumbers(self, l1, l2):
        dummy = ListNode()
        cur = dummy
        carry = 0
        while l1 or l2 or carry:
            total = carry
            if l1:
                total += l1.val
                l1 = l1.next
            if l2:
                total += l2.val
                l2 = l2.next
            carry = total // 10  ## total divided by 10 is the new carry for the next place
            cur.next = ListNode(total % 10) # calculate digit I write down
            cur = cur.next
        return dummy.next

def build(nums):
    dummy = ListNode()
    curr = dummy
    for n in nums:
        curr.next = ListNode(n)
        curr = curr.next
    return dummy.next

def show(node):
    result = []
    while node:
        result.append(node.val)
        node = node.next
    return result

l1 = build([9,9])
l2 = build([1])
answer = Solution().addTwoNumbers(l1, l2)
print(show(answer))



# Way2

# def addTwoNumbers(l1, l2):
#     dummy = ListNode()
#     curr = dummy
#     carrier = 0

#     while l1 or l2 or carrier:
#         total = carrier
#         if l1:
#            total += l1.val
#            l1 = l1.next
#         if l2:
#            total += l2.val
#            l2 = l2.next

#         carrier = total // 10
#         curr.next = ListNode(total % 10)
#         curr = curr.next

#     return dummy.next

# def build_list(nums):
#     dummy = ListNode()
#     curr = dummy
#     for n in nums:
#         curr.next = ListNode(n)
#         curr = curr.next
#     return dummy.next

# def to_list(node):
#     result = []
#     while node:
#         result.append(node.val)
#         node = node.next
#     return result

# print(to_list(addTwoNumbers(build_list([2,4,3]), build_list([5,6,4]))))                  # [7, 0, 8]
# print(to_list(addTwoNumbers(build_list([0]), build_list([0]))))                          # [0]
# print(to_list(addTwoNumbers(build_list([9,9,9,9,9,9,9]), build_list([9,9,9,9]))))        # [8, 9, 9, 9, 0, 0, 0, 1]
        