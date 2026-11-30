"""二叉树遍历：练习模板。请在 pass 处完成实现，不导入任何库。"""


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# 示例树（节点 4 是节点 2 的右孩子）：
# root = TreeNode(1, TreeNode(2, right=TreeNode(4)), TreeNode(3))


# 题目：给定二叉树根节点，按「根、左、右」返回节点值。空树返回 []。
# assert preorder_traversal(root) == [1, 2, 4, 3]
# assert preorder_traversal(None) == []
def preorder_traversal(root):
    pass


# 题目：给定二叉树根节点，按「左、根、右」返回节点值。空树返回 []。
# assert inorder_traversal(root) == [2, 4, 1, 3]
# assert inorder_traversal(None) == []
def inorder_traversal(root):
    pass


# 题目：给定二叉树根节点，按「左、右、根」返回节点值。空树返回 []。
# assert postorder_traversal(root) == [4, 2, 3, 1]
# assert postorder_traversal(None) == []
def postorder_traversal(root):
    pass


# 题目：给定二叉树根节点，从上到下逐层返回节点值，每层从左到右。空树返回 []。
# assert level_order_traversal(root) == [[1], [2, 3], [4]]
# assert level_order_traversal(None) == []
def level_order_traversal(root):
    pass
