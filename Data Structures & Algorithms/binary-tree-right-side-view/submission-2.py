# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        output = []
        q = deque()

        if root is not None:
            q.append(root)
        
        level = 0
        while q:
            copy = q.copy()
            for i, _ in enumerate(copy):
                cur = q.popleft()
                if i == len(copy) - 1:
                    output.append(cur.val)
                if cur.left:
                    q.append(cur.left)
                if cur.right:
                    q.append(cur.right)
            level += 1

        return output