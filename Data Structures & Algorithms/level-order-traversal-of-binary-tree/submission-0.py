# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        queue = deque()

        if root is not None:
            queue.append(root)

        output = []
        sublist = 0
        while len(queue) > 0:
            output.append([])
            for i in range(len(queue)):
                curr = queue.popleft()
                output[sublist].append(curr.val)
                if curr.left:
                    queue.append(curr.left)
                if curr.right:
                    queue.append(curr.right)
            sublist += 1

        return output