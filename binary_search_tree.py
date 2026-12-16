from typing import Callable, Any

class BST:
    node: int
    left: BST | None
    right: BST | None
    def __init__(self, node: int, left: BST | None = None, right: BST | None = None):
        self.node = node
        self.left = left
        self.right = right
    @staticmethod
    def search_tree(tree: BST | None, x: int) -> bool:
        if tree is None: return False
        if tree.node == x: return True
        if x <= tree.node: return BST.search_tree(tree.left, x)
        return BST.search_tree(tree.right, x)
    @staticmethod
    def prefix(tree: BST | None, method: Callable[[BST|None], Any]) -> None:
        if tree is None: return
        method(tree)
        BST.prefix(tree.left, method)
        BST.prefix(tree.right, method)
    @staticmethod
    def infix(tree: BST | None, method: Callable[[BST|None], Any]) -> None:
        if tree is None: return
        BST.infix(tree.left, method)
        method(tree)
        BST.infix(tree.right, method)
    @staticmethod
    def postfix(tree: BST | None, method: Callable[[BST|None], Any]) -> None:
        if tree is None: return
        BST.postfix(tree.left, method)
        BST.postfix(tree.right, method)
        method(tree)
    @staticmethod
    def height(tree: BST|None) -> int:
        if tree is None: return -1
        return 1 + max(BST.height(tree.left), BST.height(tree.right))
    @staticmethod
    def insert(tree: BST|None, x: int) -> None:
        if tree is None: tree = BST(x)
        if x <= tree.node: return BST.insert(tree.left, x)
        return BST.insert(tree.right, x)
    @staticmethod
    def min(tree: BST|None) -> int | None:
        if tree is not None:
            if tree.left is None: return tree.node
            return BST.min(tree.left)
    @staticmethod
    def max(tree: BST|None) -> int | None:
        if tree is not None:
            if tree.right is None: return tree.node
            return BST.max(tree.right)