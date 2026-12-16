from typing import Callable, Any

class BinaryTree:
    node: int
    left: BinaryTree | None
    right: BinaryTree | None
    def __init__(self, node: int, left: BinaryTree | None = None, right: BinaryTree | None = None):
        self.node = node
        self.left = left
        self.right = right
    @staticmethod
    def search_tree(tree: BinaryTree | None, x: int) -> bool:
        if tree is None: return False
        if tree.node == x: return True
        return BinaryTree.search_tree(tree.left, x) or BinaryTree.search_tree(tree.right, x)
    @staticmethod
    def prefix(tree: BinaryTree | None, method: Callable[[BinaryTree|None], Any]) -> None:
        if tree is None: return
        method(tree)
        BinaryTree.prefix(tree.left, method)
        BinaryTree.prefix(tree.right, method)
    @staticmethod
    def infix(tree: BinaryTree | None, method: Callable[[BinaryTree|None], Any]) -> None:
        if tree is None: return
        BinaryTree.infix(tree.left, method)
        method(tree)
        BinaryTree.infix(tree.right, method)
    @staticmethod
    def postfix(tree: BinaryTree | None, method: Callable[[BinaryTree|None], Any]) -> None:
        if tree is None: return
        BinaryTree.postfix(tree.left, method)
        BinaryTree.postfix(tree.right, method)
        method(tree)
    @staticmethod
    def height(tree: BinaryTree|None) -> int:
        if tree is None: return -1
        return 1 + max(BinaryTree.height(tree.left), BinaryTree.height(tree.right))