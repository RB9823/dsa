from typing import Optional, List, Tuple

class Node:
    def __init__(self, key: int):
        self.key = key
        self.left: Optional[Node] = None
        self.right: Optional[Node] = None
        self.height = 1

    def balance_factor(self) -> int:
        lh = self.left.height if self.left else 0
        rh = self.right.height if self.right else 0
        return lh - rh

    def update_height(self) -> None:
        lh = self.left.height if self.left else 0
        rh = self.right.height if self.right else 0
        self.height = 1 + max(lh, rh)


class AVLTree:
    def __init__(self):
        self.root: Optional[Node] = None

    def insert(self, key: int) -> None:
        self.root = self._insert(self.root, key)

    def delete(self, key: int) -> None:
        self.root = self._delete(self.root, key)

    def search(self, key: int) -> bool:
        node = self.root
        while node:
            if key < node.key:
                node = node.left
            elif key > node.key:
                node = node.right
            else:
                return True
        return False

    def _insert(self, node: Optional[Node], key: int) -> Node:
        if not node:
            return Node(key)
        if key < node.key:
            node.left = self._insert(node.left, key)
        else:
            node.right = self._insert(node.right, key)

        node.update_height()
        return self._rebalance(node)

    def _delete(self, node: Optional[Node], key: int) -> Optional[Node]:
        if not node:
            return None
        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            if not node.left:
                return node.right
            if not node.right:
                return node.left
            successor, node.right = self._pop_min(node.right)
            successor.left, successor.right = node.left, node.right
            return self._rebalance(successor)

        node.update_height()
        return self._rebalance(node)

    def _pop_min(self, node: Node) -> Tuple[Node, Optional[Node]]:
        if not node.left:
            return node, node.right
        min_node, node.left = self._pop_min(node.left)
        node.update_height()
        return min_node, self._rebalance(node)

    def _rebalance(self, node: Node) -> Node:
        balance = node.balance_factor()
        if balance > 1:
            if node.left and node.left.balance_factor() < 0:
                node.left = self._rotate_left(node.left)
            return self._rotate_right(node)
        if balance < -1:
            if node.right and node.right.balance_factor() > 0:
                node.right = self._rotate_right(node.right)
            return self._rotate_left(node)
        return node

    def _rotate_left(self, z: Node) -> Node:
        y = z.right
        z.right = y.left
        y.left = z
        z.update_height()
        y.update_height()
        return y

    def _rotate_right(self, z: Node) -> Node:
        y = z.left
        z.left = y.right
        y.right = z
        z.update_height()
        y.update_height()
        return y

    def inorder(self) -> List[int]:
        res = []
        self._inorder(self.root, res)
        return res

    def _inorder(self, node: Optional[Node], res: List[int]) -> None:
        if not node:
            return
        self._inorder(node.left, res)
        res.append(node.key)
        self._inorder(node.right, res)