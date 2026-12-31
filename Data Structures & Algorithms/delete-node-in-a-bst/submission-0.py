# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        if root is None:
            return None

        # search for the node
        if key < root.val:
            root.left = self.deleteNode(root.left, key)
        elif key > root.val:
            root.right = self.deleteNode(root.right, key)
        else:
            # found the node

            # node has 0 or 1 children
            if root.left is None:
                return root.right
            elif root.right is None:
                return root.left
            else:
                # node has 2 children
                cur = root.right
                while cur.left is not None:
                    cur = cur.left
                root.val = cur.val
                root.right = self.deleteNode(root.right, root.val)

        return root
