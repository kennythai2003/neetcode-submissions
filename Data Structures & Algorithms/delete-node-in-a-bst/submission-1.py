# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        # base case
        if root is None:
            return None
        
        # find the node
        if key < root.val:
            root.left = self.deleteNode(root.left, key)
        elif key > root.val:
            root.right = self.deleteNode(root.right, key)
        
        # found the node
        else:
            # 0 or 1 children
            if root.right is None:
                return root.left
            elif root.left is None:
                return root.right

            # 2 children
            cur = root.right

            # find min node of right subtree
            while cur.left is not None:
                cur = cur.left
            
            # replace the value of the root of subtree
            root.val = cur.val

            # delete 'cur'
            root.right = self.deleteNode(root.right, cur.val)
                
                
        return root