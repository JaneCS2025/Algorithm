"""
Example 1:
Input: root = [3,9,20,null,null,15,7]
Output: 3
Example 2:

Input: root = [1,null,2]
Output: 2

"""

#way 1
def maxDepth(root):
    if not root:
        return 0
    return 1 + max(maxDepth(root.left), maxDepth(root.right))

# time complexity O(n)
# Space complexity O(n)

#way 2
def maxDepth1(root):
    if not root:
        return 0

    depth = 0
    q = deque([root])

    while q:
        depth +=1
        for _ in range(len(q)):
            node = q.popleft()
            if node.left: q.append(node.left)
            if node.right: q.append(node.right)
    return depth

