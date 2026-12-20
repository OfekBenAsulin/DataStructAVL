"""Part A starter for the AVL tree list assignment.

Use Python 3.15.2. Complete the constructors and implement each method
marked with pass. Keep the supplied method
signatures and fields. You may add helper methods and fields.
"""

# ofekb - university username of the first student
# 213232366       - ID number of the first student
# Ofek Ben Asulin     - full name of the first student
# username2 - university username of the second student, if applicable
# id2       - ID number of the second student, if applicable
# name2     - full name of the second student, if applicable


class AVLNode:
    """A real AVL node or the shared virtual node."""

    VIRTUAL: "AVLNode"

    def __init__(self, value: str | None, is_real: bool | None = None):
        """Store value and initialize the node's links, height, and size."""
        self.value = value
        self._is_real = (value is not None) if is_real is None else is_real
        self.parent = None

        if self._is_real:
            self.left = AVLNode.VIRTUAL
            self.right = AVLNode.VIRTUAL
            self.height = 0
            self.size = 1
        else:
            self.left = None
            self.right = None
            self.height = -1
            self.size = 0

    def is_real_node(self) -> bool:
        """Return True for a real node and False for the virtual node."""
        return self._is_real

    def balance_factor(self) -> int:
        """Return left.height - right.height for a real node (0 for virtual)."""
        if not self._is_real:
            return 0
        return self.left.height - self.right.height

    def update_height(self) -> bool:
        """Recompute height from direct children; return True if height changed."""
        if not self._is_real:
            return False
        new_height = 1 + max(self.left.height, self.right.height)
        changed = new_height != self.height
        self.height = new_height
        return changed

    def update_size(self) -> None:
        """Recompute subtree size from direct children."""
        if self._is_real:
            self.size = self.left.size + self.right.size + 1


AVLNode.VIRTUAL = AVLNode(None, is_real=False)

    


class TreeList:
    """A zero-indexed list backed by an AVL tree.

    Eager trees maintain every subtree size. Lazy trees may leave the stored
    sizes on the left spine stale and use the finger methods for indexed
    retrieval and insertion.
    """

    def __init__(self, is_lazy: bool):
        """Initialize an empty tree with one shared virtual node."""
        # is_lazy is True for a lazy tree and False for an eager (not lazy) tree.
        self.is_lazy = is_lazy
        self._virtual = AVLNode.VIRTUAL
        self.root = self._virtual
        self._first: AVLNode | None = None
        self._last: AVLNode | None = None
        self._length = 0


    def length(self) -> int:
        """Return the number of items."""
        return self._length

    def _select_from(self, curr: AVLNode, i: int, search_time: int) -> tuple[AVLNode | None, int]:
            """Descend from real node curr looking for 0-based index i in its subtree."""
            k = i
            while True:
                left_size = curr.left.size
                if k == left_size:
                    return curr, search_time
                if k < left_size:
                    curr = curr.left
                else:
                    k -= left_size + 1
                    curr = curr.right

                if not curr.is_real_node():
                    return None, search_time + 1
                search_time += 1

    def retrieve(self, i: int) -> tuple[AVLNode | None, int]:
        """Return (node, search_time), searching from the root.

        For an invalid index, return None as the node and count the path
        through the virtual gap. An empty tree has search_time 1.
        """
        if not self.root.is_real_node():
            return None, 1
        return self._select_from(self.root, i, 1)

    def finger_retrieve(self, i: int) -> tuple[AVLNode | None, int]:
        """Return (node, search_time) for index i, starting at the first node.

        Use the same conventions as retrieve for missing indices and empty trees.
        """
        if self._first is None:
            return None, 1

        curr = self._first
        search_time = 1
        if self.is_lazy:
            curr.update_size()

        while i >= curr.size and curr.parent is not None:
            curr = curr.parent
            search_time += 1
            if self.is_lazy:
                curr.update_size()

        return self._select_from(curr, i, search_time)

    def insert(self, i: int, s: str) -> tuple[AVLNode, int, int, int, int]:
        """Insert value s at index i, starting the search at the root.

        Return (node, search_time, rotations, upwards_traversals, size_updates).
        The node in the result is the newly inserted node.
        """
        pass

    def finger_insert(self, i: int, s: str) -> tuple[AVLNode, int, int, int, int]:
        """Insert value s at index i, starting the search at the first node.

        Return the same five items as insert.
        """
        pass

    def delete(self, x: AVLNode):
        """Delete the given node by reference."""
        pass

    def list_to_array(self) -> list[str]:
        """Return values in index order."""
        pass

    def first(self) -> AVLNode | None:
        """Return the first node, or None if empty."""
        pass

    def last(self) -> AVLNode | None:
        """Return the last node, or None if empty."""
        pass

    def get_root(self) -> AVLNode | None:
        """return the root of the tree"""
        pass

    def get_height(self) -> int:
        """Return the tree height, or -1 if empty."""
        pass

    def search(self, val: str) -> int:
        """Return the first index containing val, or -1 if absent."""
        pass
