"""二叉树遍历：前序、中序、后序和层序。"""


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
    order = []

    def visit(node):
        if node is None:
            return
        order.append(node.val)
        visit(node.left)
        visit(node.right)

    visit(root)
    return order


# 题目：给定二叉树根节点，按「左、根、右」返回节点值。空树返回 []。
# assert inorder_traversal(root) == [2, 4, 1, 3]
# assert inorder_traversal(None) == []
def inorder_traversal(root):
    order = []

    def visit(node):
        if node is None:
            return
        visit(node.left)
        order.append(node.val)
        visit(node.right)

    visit(root)
    return order


# 题目：给定二叉树根节点，按「左、右、根」返回节点值。空树返回 []。
# assert postorder_traversal(root) == [4, 2, 3, 1]
# assert postorder_traversal(None) == []
def postorder_traversal(root):
    order = []

    def visit(node):
        if node is None:
            return
        visit(node.left)
        visit(node.right)
        order.append(node.val)

    visit(root)
    return order


# 题目：给定二叉树根节点，从上到下逐层返回节点值，每层从左到右。空树返回 []。
# assert level_order_traversal(root) == [[1], [2, 3], [4]]
# assert level_order_traversal(None) == []
def level_order_traversal(root):
    if root is None:
        return []

    levels = []
    current_level = [root]
    while current_level:
        values = []
        next_level = []
        for node in current_level:
            values.append(node.val)
            if node.left is not None:
                next_level.append(node.left)
            if node.right is not None:
                next_level.append(node.right)
        levels.append(values)
        current_level = next_level
    return levels
