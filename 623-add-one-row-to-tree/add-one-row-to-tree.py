class Solution:
    def addOneRow(self, root, val, depth):
        if depth == 1:
            new_root = TreeNode(val)
            new_root.left = root
            return new_root

        def dfs(node, level):
            if not node:
                return

            if level == depth - 1:
                left = TreeNode(val)
                right = TreeNode(val)

                left.left = node.left
                right.right = node.right

                node.left = left
                node.right = right
                return

            dfs(node.left, level + 1)
            dfs(node.right, level + 1)

        dfs(root, 1)
        return root