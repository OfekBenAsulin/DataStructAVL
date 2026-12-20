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

# helper method for retrieve and finger_retrieve ---------------------------------------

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

#---------------------------------------------------------------------------------------                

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

# helper methods for rotations and rebalancing ------------------------------------------------

    def _rotate_right(self, y: AVLNode) -> AVLNode:
        """Perform a right rotation around y and return the new subtree root."""
        x = y.left
        b = x.right
        parent = y.parent

        x.parent = parent
        if parent is None:
            self.root = x
        elif parent.left is y:
            parent.left = x
        else:
            parent.right = x

        x.right = y
        y.parent = x

        y.left = b
        if b.is_real_node():
            b.parent = y

        y.update_height()
        y.update_size()
        x.update_height()
        x.update_size()
        return x

    def _rotate_left(self, x: AVLNode) -> AVLNode:
        """Perform a left rotation around x and return the new subtree root."""
        y = x.right
        b = y.left
        parent = x.parent

        y.parent = parent
        if parent is None:
            self.root = y
        elif parent.left is x:
            parent.left = y
        else:
            parent.right = y

        y.left = x
        x.parent = y

        x.right = b
        if b.is_real_node():
            b.parent = x

        x.update_height()
        x.update_size()
        y.update_height()
        y.update_size()
        return y

    def _rebalance_node(self, y: AVLNode) -> tuple[AVLNode, int]:
        """Fix an imbalanced node (|BF| == 2); return (new_subroot, rotations_done)."""
        bf = y.balance_factor()
        if bf == 2:
            if y.left.balance_factor() < 0:
                self._rotate_left(y.left)
                return self._rotate_right(y), 2
            return self._rotate_right(y), 1
        if y.right.balance_factor() > 0:
            self._rotate_right(y.right)
            return self._rotate_left(y), 2
        return self._rotate_left(y), 1

    def _rebalance_after_insert(self, start: AVLNode | None, stop_node: AVLNode | None) -> tuple[int, int, int]:
        """Rebalance upwards after insertion and return (rotations, upwards_traversals, size_updates)."""
        rotations = 0
        upwards_traversals = 0
        size_updates = 0
        reached_left_spine = False

        y = start
        while y is not None:
            if y is stop_node:
                reached_left_spine = True

            if abs(y.balance_factor()) == 2:
                subroot, rot = self._rebalance_node(y)
                rotations += rot
                y = subroot.parent
                break

            height_changed = y.update_height()
            y.update_size()
            if not height_changed:
                y = y.parent
                break

            upwards_traversals += 1
            y = y.parent

        if not (self.is_lazy and reached_left_spine):
            while y is not None:
                if self.is_lazy and y is stop_node:
                    break
                y.update_size()
                size_updates += 1
                y = y.parent

        return rotations, upwards_traversals, size_updates

    def _insert_from(self, curr: AVLNode, i: int, s: str, search_time: int, stop_node: AVLNode | None) -> tuple[AVLNode, int, int, int, int]:
        """Descend from real node curr to insert s at global index i."""
        k = i
        while True:
            left_size = curr.left.size
            if k <= left_size:
                if not curr.left.is_real_node():
                    new_node = AVLNode(s)
                    curr.left = new_node
                    new_node.parent = curr
                    search_time += 1
                    break
                curr = curr.left
                search_time += 1
            else:
                k -= left_size + 1
                if not curr.right.is_real_node():
                    new_node = AVLNode(s)
                    curr.right = new_node
                    new_node.parent = curr
                    search_time += 1
                    break
                curr = curr.right
                search_time += 1

        if i == 0:
            self._first = new_node
        if i == self._length:
            self._last = new_node
        self._length += 1

        rotations, upwards_traversals, size_updates = self._rebalance_after_insert(new_node.parent, stop_node)
        return new_node, search_time, rotations, upwards_traversals, size_updates

#--------------------------------------------------------------------------------

    def insert(self, i: int, s: str) -> tuple[AVLNode, int, int, int, int]:
        """Insert value s at index i, starting the search at the root.

        Return (node, search_time, rotations, upwards_traversals, size_updates).
        The node in the result is the newly inserted node.
        """
        if not self.root.is_real_node():
            new_node = AVLNode(s)
            self.root = new_node
            self._first = new_node
            self._last = new_node
            self._length = 1
            return new_node, 1, 0, 0, 0

        return self._insert_from(self.root, i, s, 1, None)

    def finger_insert(self, i: int, s: str) -> tuple[AVLNode, int, int, int, int]:
        """Insert value s at index i, starting the search at the first node.

        Return the same five items as insert.
        """
        if self._first is None:
            new_node = AVLNode(s)
            self.root = new_node
            self._first = new_node
            self._last = new_node
            self._length = 1
            return new_node, 1, 0, 0, 0

        curr = self._first
        search_time = 1
        if self.is_lazy:
            curr.update_size()

        while i > curr.size and curr.parent is not None:
            curr = curr.parent
            search_time += 1
            if self.is_lazy:
                curr.update_size()

        return self._insert_from(curr, i, s, search_time, curr)

#helper method for delete --------------------------------------------------------------

    def _replace_child(self, parent: AVLNode | None, old_child: AVLNode, new_child: AVLNode) -> None:
        """Replace old_child with new_child under parent (or at self.root)."""
        if parent is None:
            self.root = new_child
        elif parent.left is old_child:
            parent.left = new_child
        else:
            parent.right = new_child
        if new_child.is_real_node():
            new_child.parent = parent

#---------------------------------------------------------------------------------------

    def delete(self, x: AVLNode):
        """Delete the given node by reference."""
        if x is None or not x.is_real_node():
            return

        if x is self._first:
            if x.right.is_real_node():
                nxt = x.right
                while nxt.left.is_real_node():
                    nxt = nxt.left
                self._first = nxt
            else:
                self._first = x.parent

        if x is self._last:
            if x.left.is_real_node():
                prv = x.left
                while prv.right.is_real_node():
                    prv = prv.right
                self._last = prv
            else:
                self._last = x.parent

        if not x.left.is_real_node() or not x.right.is_real_node():
            child = x.left if x.left.is_real_node() else x.right
            rebalance_start = x.parent
            self._replace_child(x.parent, x, child)
        else:
            succ = x.right
            while succ.left.is_real_node():
                succ = succ.left

            if succ.parent is x:
                rebalance_start = succ
                self._replace_child(x.parent, x, succ)
                succ.left = x.left
                succ.left.parent = succ
            else:
                rebalance_start = succ.parent
                self._replace_child(succ.parent, succ, succ.right)
                self._replace_child(x.parent, x, succ)
                succ.left = x.left
                succ.left.parent = succ
                succ.right = x.right
                succ.right.parent = succ
                succ.height = x.height
                succ.size = x.size

        x.left = self._virtual
        x.right = self._virtual
        x.parent = None
        self._length -= 1

        y = rebalance_start
        while y is not None:
            if abs(y.balance_factor()) == 2:
                y, _ = self._rebalance_node(y)
            else:
                y.update_height()
                y.update_size()
            y = y.parent

    def list_to_array(self) -> list[str]:
        """Return values in index order."""
        result = []
        stack = []
        curr = self.root
        while stack or curr.is_real_node():
            while curr.is_real_node():
                stack.append(curr)
                curr = curr.left
            curr = stack.pop()
            result.append(curr.value)
            curr = curr.right
        return result

    def first(self) -> AVLNode | None:
        """Return the first node, or None if empty."""
        return self._first

    def last(self) -> AVLNode | None:
        """Return the last node, or None if empty."""
        return self._last

    def get_root(self) -> AVLNode | None:
        """return the root of the tree"""
        return self.root

    def get_height(self) -> int:
        """Return the tree height, or -1 if empty."""
        return self.root.height

    def search(self, val: str) -> int:
        """Return the first index containing val, or -1 if absent."""
        stack = []
        curr = self.root
        index = 0
        while stack or curr.is_real_node():
            while curr.is_real_node():
                stack.append(curr)
                curr = curr.left
            curr = stack.pop()
            if curr.value == val:
                return index
            index += 1
            curr = curr.right
        return -1
      
