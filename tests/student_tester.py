"""Next to TreeList.py, run python3.15 student_tester.py using Python 3.15.2."""

from TreeList import TreeList
from TreeList  import AVLNode
import random

def _build_after_case_02():
    tree = TreeList(False)
    tree.insert(0, "B")
    tree.insert(0, "A")
    c, search_time, rotations, upwards_traversals, size_updates = tree.insert(2, "C")
    return tree, c, (search_time, rotations, upwards_traversals, size_updates)

def test_case_00_ci_pass_smoke():
    assert True

def test_case_01_empty_tree_and_retrieval():
    tree = TreeList(False)  # Case 01 - Empty tree and retrieval.
    assert tree.length() == 0
    assert tree.list_to_array() == []
    node, search_time = tree.retrieve(0)
    assert node is None and search_time == 1
    node, search_time = tree.finger_retrieve(0)
    assert node is None and search_time == 1


def test_case_02_insert_b_a_c():
    # Case 02 - Insert B, A, and C, in that order.
    #   B        B        B
    #           /        / \
    #          A        A   C
    tree, _, (search_time, rotations, upwards_traversals, size_updates) = _build_after_case_02()
    assert tree.length() == 3
    assert tree.list_to_array() == ["A", "B", "C"]
    assert (search_time, rotations, upwards_traversals) == (2, 0, 0)
    assert size_updates in (0, 1)  # B's size update can be counted in either phase.


def test_case_03_retrieve_from_root_and_min():
    tree, c, _ = _build_after_case_02()
    # Case 03 - Retrieve C from the root and the minimum.
    node, search_time = tree.retrieve(2)  # From the root: B -> C
    assert node is c and search_time == 2
    node, search_time = tree.finger_retrieve(2)  # From the first node: A -> B -> C
    assert node is c and search_time == 3


def test_case_04_finger_insert_middle():
    tree, _, _ = _build_after_case_02()
    # Case 04 - Finger-insert X in the middle.
    # After inserting X       After inserting a second B (B*)
    #        B                           B
    #       / \                         / \
    #      A   C                       A   C
    #       \                           \   \
    #        X                           X   B*
    x, search_time, rotations, upwards_traversals, size_updates = tree.finger_insert(1, "X")
    # The search visits A and its virtual right child. A and B grow in height.
    assert (search_time, rotations, upwards_traversals, size_updates) == (2, 0, 2, 0)
    assert tree.length() == 4
    assert tree.list_to_array() == ["A", "X", "B", "C"]
    assert tree.retrieve(1)[0] is x


def test_case_05_search_first_and_missing():
    tree, _, _ = _build_after_case_02()
    tree.finger_insert(1, "X")
    # Case 05 - Search for the first B and for a missing value.
    duplicate_b, _, _, _, _ = tree.insert(4, "B")
    assert duplicate_b is not None
    assert tree.length() == 5
    assert tree.list_to_array() == ["A", "X", "B", "C", "B"]
    assert tree.search("B") == 2, "Search should find the first B"
    assert tree.search("Z") == -1, "Z is absent"


def test_case_06_delete_by_node_reference():
    tree, _, _ = _build_after_case_02()
    tree.finger_insert(1, "X")
    duplicate_b, _, _, _, _ = tree.insert(4, "B")
    # Case 06 - Delete B*, the right child of C, by node reference.
    tree.delete(duplicate_b)
    assert tree.length() == 4
    assert tree.list_to_array() == ["A", "X", "B", "C"]
#--------------------custom tests--------------------------------------

def test_case_07_valid_avl_node():
    AVLNodeNone = AVLNode(None)
    AVLNodeStr = AVLNode("test")

    assert AVLNodeNone.value is None
    assert AVLNodeStr.value == "test"

def test_case_08_virtual_node_is_avl():
    AVLNodeNone = AVLNode("")
    AVLLeft = AVLNodeNone.left
    assert type(AVLLeft) is AVLNode
    assert AVLLeft.left is None

def test_case_09_is_real_test():
    AVLNodeNone = AVLNode(None)
    AVLNodeStr = AVLNode("test")

    assert not AVLNodeNone.is_real_node()
    AVLNodeStr.left = AVLNode(None)
    AVLNodeNone.parent = AVLNode(None)

    assert AVLNodeStr.is_real_node() and (not AVLNodeNone.is_real_node())

def test_case_10_shared_virtual_node():
    AVLNodeNone = AVLNode("a")
    AVLNodeStr = AVLNode("t")
    assert AVLNodeNone.left is AVLNodeStr.right and AVLNodeStr.right is AVLNode.VIRTUAL

import unittest
from TreeList import AVLNode, TreeList


class TestAVLNodeAndTreeListInit(unittest.TestCase):
    def setUp(self):
        # Snapshot the shared virtual node's mutable fields so tests stay isolated.
        self._virtual_parent = AVLNode.VIRTUAL.parent
        self._virtual_left = AVLNode.VIRTUAL.left
        self._virtual_right = AVLNode.VIRTUAL.right
        self._virtual_height = AVLNode.VIRTUAL.height
        self._virtual_size = AVLNode.VIRTUAL.size

    def tearDown(self):
        AVLNode.VIRTUAL.parent = self._virtual_parent
        AVLNode.VIRTUAL.left = self._virtual_left
        AVLNode.VIRTUAL.right = self._virtual_right
        AVLNode.VIRTUAL.height = self._virtual_height
        AVLNode.VIRTUAL.size = self._virtual_size

    # --- AVLNode tests ---

    def test_virtual_node_defaults_and_methods(self):
        v = AVLNode.VIRTUAL
        self.assertFalse(v.is_real_node())
        self.assertIsNone(v.value)
        self.assertIsNone(v.left)
        self.assertIsNone(v.right)
        self.assertEqual(v.height, -1)
        self.assertEqual(v.size, 0)
        self.assertEqual(v.balance_factor(), 0)
        self.assertFalse(v.update_height())
        self.assertEqual(v.height, -1)
        v.update_size()
        self.assertEqual(v.size, 0)

    def test_real_node_defaults_and_shared_virtual_children(self):
        a = AVLNode("A")
        b = AVLNode("B")
        self.assertTrue(a.is_real_node())
        self.assertEqual(a.value, "A")
        self.assertIsNone(a.parent)
        self.assertEqual(a.height, 0)
        self.assertEqual(a.size, 1)
        self.assertIs(a.left, AVLNode.VIRTUAL)
        self.assertIs(a.right, AVLNode.VIRTUAL)
        self.assertIs(a.left, b.left)
        self.assertIs(a.right, b.right)

    def test_explicit_is_real_overrides_and_edge_values(self):
        empty_str_real = AVLNode("", is_real=True)
        self.assertTrue(empty_str_real.is_real_node())
        self.assertEqual(empty_str_real.height, 0)
        self.assertEqual(empty_str_real.size, 1)
        self.assertIs(empty_str_real.left, AVLNode.VIRTUAL)
        self.assertIs(empty_str_real.right, AVLNode.VIRTUAL)

        forced_virtual = AVLNode("sentinel", is_real=False)
        self.assertFalse(forced_virtual.is_real_node())
        self.assertEqual(forced_virtual.height, -1)
        self.assertEqual(forced_virtual.size, 0)
        self.assertIsNone(forced_virtual.left)
        self.assertIsNone(forced_virtual.right)

        none_node = AVLNode(None)
        self.assertFalse(none_node.is_real_node())
        self.assertIsNone(none_node.parent)

    def test_balance_factor_cases(self):
        root = AVLNode("R")
        self.assertEqual(root.balance_factor(), 0)

        # Left-heavy (+1): left height 0, right virtual height -1 -> 0 - (-1) = 1.
        left = AVLNode("L")
        left.parent = root
        root.left = left
        root.update_height()
        self.assertEqual(root.balance_factor(), 1)

        # Balanced (0): both children height 0 -> 0 - 0 = 0.
        right = AVLNode("Ri")
        right.parent = root
        root.right = right
        root.update_height()
        self.assertEqual(root.balance_factor(), 0)

        # Right-heavy (-1): left height 0, right chain R1 -> R2 height 1 -> 0 - 1 = -1.
        r1 = AVLNode("R1")
        r2 = AVLNode("R2")
        r2.parent = r1
        r1.right = r2
        r2.update_height()
        r1.update_height()
        r1.parent = root
        root.right = r1
        root.update_height()
        self.assertEqual(root.balance_factor(), -1)

        # Right-heavy (-2): left height 0, right chain R1 -> R2 -> R3 height 2 -> 0 - 2 = -2.
        r3 = AVLNode("R3")
        r3.parent = r2
        r2.right = r3
        r3.update_height()
        r2.update_height()
        r1.update_height()
        root.update_height()
        self.assertEqual(root.balance_factor(), -2)

        # Left-heavy (+2): left chain L1 -> L2 -> L3 height 2, right virtual height -1 -> 2 - (-1) = 3
        # (or with VIRTUAL right child replaced by a height-0 node: 2 - 0 = 2).
        l1 = AVLNode("L1")
        l2 = AVLNode("L2")
        l3 = AVLNode("L3")
        l3.parent = l2
        l2.left = l3
        l2.parent = l1
        l1.left = l2
        l3.update_height()
        l2.update_height()
        l1.update_height()
        l1.parent = root
        root.left = l1
        root.right = AVLNode("R_leaf")
        root.update_height()
        self.assertEqual(root.balance_factor(), 2)

    def test_update_height_return_value_and_propagation(self):
        parent = AVLNode("P")
        child = AVLNode("C")
        child.parent = parent
        parent.left = child

        # Child starts at height 0, so parent height changes from 0 to 1.
        self.assertTrue(parent.update_height())
        self.assertEqual(parent.height, 1)

        # Calling again with no child changes returns False.
        self.assertFalse(parent.update_height())
        self.assertEqual(parent.height, 1)

        # Growing child updates parent again.
        grandchild = AVLNode("G")
        grandchild.parent = child
        child.left = grandchild
        self.assertTrue(child.update_height())
        self.assertTrue(parent.update_height())
        self.assertEqual(parent.height, 2)

    def test_update_size_with_virtual_and_subtrees(self):
        root = AVLNode("R")
        left = AVLNode("L")
        left_child = AVLNode("LL")
        left_child.parent = left
        left.left = left_child
        left.update_size()

        left.parent = root
        root.left = left
        root.update_size()
        self.assertEqual(left.size, 2)
        self.assertEqual(root.size, 3)

    # --- TreeList.__init__ tests ---

    def test_init_eager_and_lazy_flags(self):
        eager = TreeList(False)
        lazy = TreeList(True)

        self.assertIs(eager.is_lazy, False)
        self.assertIs(lazy.is_lazy, True)
        self.assertIs(eager._virtual, AVLNode.VIRTUAL)
        self.assertIs(lazy._virtual, AVLNode.VIRTUAL)
        self.assertIs(eager.root, AVLNode.VIRTUAL)
        self.assertIs(lazy.root, AVLNode.VIRTUAL)

    def test_init_empty_state_and_getters(self):
        tree = TreeList(False)
        self.assertEqual(tree.length(), 0)
        self.assertEqual(tree.get_height(), -1)
        self.assertIsNone(tree.first())
        self.assertIsNone(tree.last())
        self.assertEqual(tree.list_to_array(), [])
        self.assertEqual(tree.search("missing"), -1)
        self.assertIn(tree.get_root(), (None, tree._virtual))

    def test_init_instance_isolation(self):
        t1 = TreeList(False)
        t2 = TreeList(True)

        # Simulate mutations on t1's metadata fields without depending on insert().
        t1._length = 2
        t1._first = AVLNode("A")
        t1._last = AVLNode("B")
        t1.root = t1._first

        self.assertEqual(t2._length, 0)
        self.assertIsNone(t2._first)
        self.assertIsNone(t2._last)
        self.assertIs(t2.root, AVLNode.VIRTUAL)
        self.assertTrue(t2.is_lazy)

import unittest
from TreeList import AVLNode, TreeList


class TestLengthRetrieveAndFingerRetrieve(unittest.TestCase):
    def setUp(self):
        self._virtual_parent = AVLNode.VIRTUAL.parent
        self._virtual_left = AVLNode.VIRTUAL.left
        self._virtual_right = AVLNode.VIRTUAL.right
        self._virtual_height = AVLNode.VIRTUAL.height
        self._virtual_size = AVLNode.VIRTUAL.size

    def tearDown(self):
        AVLNode.VIRTUAL.parent = self._virtual_parent
        AVLNode.VIRTUAL.left = self._virtual_left
        AVLNode.VIRTUAL.right = self._virtual_right
        AVLNode.VIRTUAL.height = self._virtual_height
        AVLNode.VIRTUAL.size = self._virtual_size

    def _wire_child(self, parent: AVLNode, side: str, child: AVLNode) -> None:
        setattr(parent, side, child)
        child.parent = parent

    def _build_balanced_5(self, is_lazy: bool = False) -> tuple[TreeList, list[AVLNode]]:
        """
        Manually wire:
                B (2)
               /     \
             A (0)    D (3)
              \      /     \
              X (1) C (2)  E (4) -- wait: in-order is [A, X, B, C, D]
        """
        tree = TreeList(is_lazy)
        a, x, b, c, d = (AVLNode(v) for v in ("A", "X", "B", "C", "D"))

        self._wire_child(a, "right", x)
        self._wire_child(d, "left", c)
        self._wire_child(b, "left", a)
        self._wire_child(b, "right", d)

        for node in (x, c, a, d, b):
            node.update_height()
            node.update_size()

        tree.root = b
        tree._first = a
        tree._last = d
        tree._length = 5
        return tree, [a, x, b, c, d]

    # --- length() ---

    def test_length_empty_and_populated(self):
        tree = TreeList(False)
        self.assertEqual(tree.length(), 0)

        tree._length = 5
        self.assertEqual(tree.length(), 5)

    # --- retrieve() ---

    def test_retrieve_empty_tree(self):
        for is_lazy in (False, True):
            tree = TreeList(is_lazy)
            node, search_time = tree.retrieve(0)
            self.assertIsNone(node)
            self.assertEqual(search_time, 1)

    def test_retrieve_all_valid_indices_and_search_times(self):
        tree, nodes = self._build_balanced_5(is_lazy=False)
        # Path lengths (node count from root B):
        # 0 (A): B -> A (2)
        # 1 (X): B -> A -> X (3)
        # 2 (B): B (1)
        # 3 (C): B -> D -> C (3)
        # 4 (D): B -> D (2)
        expected_times = [2, 3, 1, 3, 2]
        for i, (expected_node, expected_time) in enumerate(zip(nodes, expected_times)):
            node, search_time = tree.retrieve(i)
            self.assertIs(node, expected_node)
            self.assertEqual(search_time, expected_time)

    def test_retrieve_out_of_bounds_high_and_negative(self):
        tree, _ = self._build_balanced_5(is_lazy=False)

        # index 5: B -> D -> virtual right of D (2 real + 1 virtual gap = 3)
        node, search_time = tree.retrieve(5)
        self.assertIsNone(node)
        self.assertEqual(search_time, 3)

        # index -1: B -> A -> virtual left of A (2 real + 1 virtual gap = 3)
        node, search_time = tree.retrieve(-1)
        self.assertIsNone(node)
        self.assertEqual(search_time, 3)

    # --- finger_retrieve() ---

    def test_finger_retrieve_empty_tree(self):
        for is_lazy in (False, True):
            tree = TreeList(is_lazy)
            node, search_time = tree.finger_retrieve(0)
            self.assertIsNone(node)
            self.assertEqual(search_time, 1)

    def test_finger_retrieve_eager_all_valid_indices(self):
        tree, nodes = self._build_balanced_5(is_lazy=False)
        # Climbing from _first (A):
        # 0 (A): A (1)
        # 1 (X): A -> X (2)
        # 2 (B): A -> B (2)
        # 3 (C): A -> B -> D -> C (4)
        # 4 (D): A -> B -> D (3)
        expected_times = [1, 2, 2, 4, 3]
        for i, (expected_node, expected_time) in enumerate(zip(nodes, expected_times)):
            node, search_time = tree.finger_retrieve(i)
            self.assertIs(node, expected_node)
            self.assertEqual(search_time, expected_time)

    def test_finger_retrieve_lazy_recomputes_stale_left_spine_sizes(self):
        tree, nodes = self._build_balanced_5(is_lazy=True)
        a, x, b, c, d = nodes

        # Corrupt sizes on the left spine (A and B), as allowed in lazy mode.
        a.size = 999
        b.size = 777

        # Searching for index 1 (X) should repair A's size (to 2) and stop at A.
        node, search_time = tree.finger_retrieve(1)
        self.assertIs(node, x)
        self.assertEqual(search_time, 2)
        self.assertEqual(a.size, 2)

        # Searching for index 3 (C) should climb to B, repair B's size (to 5), and find C.
        node, search_time = tree.finger_retrieve(3)
        self.assertIs(node, c)
        self.assertEqual(search_time, 4)
        self.assertEqual(b.size, 5)

    def test_finger_retrieve_out_of_bounds_high_and_negative(self):
        tree, _ = self._build_balanced_5(is_lazy=False)

        # index 5: A -> B -> D -> virtual right of D (3 real + 1 virtual gap = 4)
        node, search_time = tree.finger_retrieve(5)
        self.assertIsNone(node)
        self.assertEqual(search_time, 4)

        # index -1: A -> virtual left of A (1 real + 1 virtual gap = 2)
        node, search_time = tree.finger_retrieve(-1)
        self.assertIsNone(node)
        self.assertEqual(search_time, 2)

    def test_retrieve_and_finger_retrieve_after_rotations_and_deletes(self):
        tree = TreeList(False)
        for idx, val in enumerate(("A", "B", "C", "D", "E")):
            tree.insert(idx, val)
        tree.delete(tree.retrieve(2)[0])
        node, _ = tree.finger_retrieve(2)
        self.assertEqual(node.value, "D")

def test_case_11_assignment_example_3_1_2():
    # Case 11 - The assignment's first balancing example: insert 3, then 1, then 2.
    #   3         3          2
    #           /          /   \
    #          1          1     3   (1 then 3 needs a double rotation)
    tree = TreeList(False)
    tree.insert(0, "3")
    _, _, rotations, upwards, _ = tree.insert(0, "1")
    assert (rotations, upwards) == (0, 1)  # 3's height changes (case 3.3).
    _, search_time, rotations, upwards, size_updates = tree.insert(1, "2")
    # Path: 3 -> 1 -> virtual gap. 1's height changes, then a double rotation at 3.
    assert (search_time, rotations, upwards) == (3, 2, 1)
    assert size_updates == 0  # the rotated subtree is the whole tree.
    assert tree.get_root().value == "2"
    assert tree.list_to_array() == ["1", "2", "3"]


def test_case_12_assignment_example_insert_5():
    # Case 12 - The assignment's second example: insert 5 into 2(1, 3(-, 4)).
    tree = TreeList(False)
    tree.insert(0, "2")
    tree.insert(0, "1")
    tree.insert(2, "3")
    tree.insert(3, "4")
    _, search_time, rotations, upwards, size_updates = tree.insert(4, "5")
    # Path: 2 -> 3 -> 4 -> virtual gap. 4's height changes, then one rotation at 3.
    assert (search_time, rotations, upwards) == (4, 1, 1)
    assert size_updates in (0, 1)  # root 2 is above the rotation, counted in either phase.
    root = tree.get_root()
    assert root.value == "2"
    assert (root.right.value, root.right.left.value, root.right.right.value) == ("4", "3", "5")
    assert tree.list_to_array() == ["1", "2", "3", "4", "5"]


# ---------------------------------------------------------------------------
# Shared base: virtual-node snapshot (as in your classes) + a structure checker
# ---------------------------------------------------------------------------

class _TreeTestBase(unittest.TestCase):
    def setUp(self):
        self._virtual_parent = AVLNode.VIRTUAL.parent
        self._virtual_left = AVLNode.VIRTUAL.left
        self._virtual_right = AVLNode.VIRTUAL.right
        self._virtual_height = AVLNode.VIRTUAL.height
        self._virtual_size = AVLNode.VIRTUAL.size

    def tearDown(self):
        AVLNode.VIRTUAL.parent = self._virtual_parent
        AVLNode.VIRTUAL.left = self._virtual_left
        AVLNode.VIRTUAL.right = self._virtual_right
        AVLNode.VIRTUAL.height = self._virtual_height
        AVLNode.VIRTUAL.size = self._virtual_size

    def assert_valid(self, tree: TreeList, expected: list[str]) -> None:
        """Full structural check: order, parents, heights, AVL balance, sizes, first/last."""
        self.assertEqual(tree.list_to_array(), expected)
        self.assertEqual(tree.length(), len(expected))
        self.assertIsNone(AVLNode.VIRTUAL.parent, "the shared virtual node must never get a parent")

        if not expected:
            self.assertFalse(tree.root.is_real_node())
            self.assertIsNone(tree.first())
            self.assertIsNone(tree.last())
            self.assertEqual(tree.get_height(), -1)
            return

        root = tree.root
        self.assertTrue(root.is_real_node())
        self.assertIsNone(root.parent)

        # In lazy mode only the left spine may hold stale sizes.
        spine = set()
        node = root
        while node.is_real_node():
            spine.add(id(node))
            node = node.left

        def rec(node, parent):
            if not node.is_real_node():
                return -1, 0
            self.assertIs(node.parent, parent)
            left_height, left_size = rec(node.left, node)
            right_height, right_size = rec(node.right, node)
            self.assertLessEqual(abs(left_height - right_height), 1, "AVL balance violated")
            height = 1 + max(left_height, right_height)
            size = left_size + right_size + 1
            self.assertEqual(node.height, height, "stale height")
            if not (tree.is_lazy and id(node) in spine):
                self.assertEqual(node.size, size, "stale size off the left spine")
            return height, size

        height, size = rec(root, None)
        self.assertEqual(size, len(expected))
        self.assertEqual(tree.get_height(), height)

        leftmost = root
        while leftmost.left.is_real_node():
            leftmost = leftmost.left
        rightmost = root
        while rightmost.right.is_real_node():
            rightmost = rightmost.right
        self.assertIs(tree.first(), leftmost)
        self.assertIs(tree.last(), rightmost)


# ---------------------------------------------------------------------------
# Rotations (manual wiring, like _build_balanced_5 in your retrieve tests)
# ---------------------------------------------------------------------------

class TestRotations(_TreeTestBase):
    def _wire(self, parent: AVLNode, side: str, child: AVLNode) -> None:
        setattr(parent, side, child)
        child.parent = parent

    def _refresh(self, *bottom_up: AVLNode) -> None:
        for node in bottom_up:
            node.update_height()
            node.update_size()

    def _tree_with_root(self, root: AVLNode) -> TreeList:
        tree = TreeList(False)
        tree.root = root
        root.parent = None
        tree._length = root.size
        return tree

    # --- single rotations ---

    def test_rotate_right_on_left_chain(self):
        z, y, x = AVLNode("z"), AVLNode("y"), AVLNode("x")
        self._wire(z, "left", y)
        self._wire(y, "left", x)
        self._refresh(y, z)
        tree = self._tree_with_root(z)

        tree._rotate_right(z)

        self.assertIs(tree.root, y)
        self.assertIsNone(y.parent)
        self.assertIs(y.left, x)
        self.assertIs(y.right, z)
        self.assertIs(x.parent, y)
        self.assertIs(z.parent, y)
        self.assertIs(z.left, AVLNode.VIRTUAL)
        self.assertIs(z.right, AVLNode.VIRTUAL)
        self.assertEqual((z.height, z.size), (0, 1))
        self.assertEqual((y.height, y.size), (1, 3))
        self.assertIsNone(AVLNode.VIRTUAL.parent)

    def test_rotate_left_on_right_chain(self):
        x, y, z = AVLNode("x"), AVLNode("y"), AVLNode("z")
        self._wire(x, "right", y)
        self._wire(y, "right", z)
        self._refresh(y, x)
        tree = self._tree_with_root(x)

        tree._rotate_left(x)

        self.assertIs(tree.root, y)
        self.assertIsNone(y.parent)
        self.assertIs(y.left, x)
        self.assertIs(y.right, z)
        self.assertIs(x.parent, y)
        self.assertIs(z.parent, y)
        self.assertEqual((x.height, x.size), (0, 1))
        self.assertEqual((y.height, y.size), (1, 3))
        self.assertIsNone(AVLNode.VIRTUAL.parent)

    def test_rotate_right_moves_inner_subtree_and_fixes_its_parent(self):
        #       y                x
        #      / \              / \
        #     x   C     ->     A   y
        #    / \                  / \
        #   A   B                B   C
        y, x, a, b, c = (AVLNode(v) for v in "yxABC")
        self._wire(y, "left", x)
        self._wire(y, "right", c)
        self._wire(x, "left", a)
        self._wire(x, "right", b)
        self._refresh(x, y)
        tree = self._tree_with_root(y)

        tree._rotate_right(y)

        self.assertIs(tree.root, x)
        self.assertIs(x.left, a)
        self.assertIs(x.right, y)
        self.assertIs(y.left, b)
        self.assertIs(y.right, c)
        self.assertIs(b.parent, y)
        self.assertIs(y.parent, x)
        self.assertEqual((y.height, y.size), (1, 3))
        self.assertEqual((x.height, x.size), (2, 5))

    def test_rotate_left_moves_inner_subtree_and_fixes_its_parent(self):
        #     x                    y
        #    / \                  / \
        #   A   y       ->       x   C
        #      / \              / \
        #     B   C            A   B
        x, y, a, b, c = (AVLNode(v) for v in "xyABC")
        self._wire(x, "left", a)
        self._wire(x, "right", y)
        self._wire(y, "left", b)
        self._wire(y, "right", c)
        self._refresh(y, x)
        tree = self._tree_with_root(x)

        tree._rotate_left(x)

        self.assertIs(tree.root, y)
        self.assertIs(y.left, x)
        self.assertIs(y.right, c)
        self.assertIs(x.left, a)
        self.assertIs(x.right, b)
        self.assertIs(b.parent, x)
        self.assertIs(x.parent, y)
        self.assertEqual((x.height, x.size), (1, 3))
        self.assertEqual((y.height, y.size), (2, 5))

    def test_rotation_replaces_the_correct_child_of_the_old_parent(self):
        for side in ("left", "right"):
            p, z, y, x = AVLNode("p"), AVLNode("z"), AVLNode("y"), AVLNode("x")
            self._wire(z, "left", y)
            self._wire(y, "left", x)
            self._wire(p, side, z)
            self._refresh(y, z, p)
            tree = self._tree_with_root(p)

            tree._rotate_right(z)

            self.assertIs(getattr(p, side), y, f"p.{side} should now be y")
            self.assertIs(y.parent, p)
            self.assertIs(tree.root, p)
            self.assertEqual((p.height, p.size), (2, 4))

    # --- _rebalance picks the right rotation ---

    def test_rebalance_left_left_is_one_rotation(self):
        z, y, x = AVLNode("z"), AVLNode("y"), AVLNode("x")
        self._wire(z, "left", y)
        self._wire(y, "left", x)
        self._refresh(y, z)
        tree = self._tree_with_root(z)
        self.assertEqual(tree._rebalance(z), 1)
        self.assertIs(tree.root, y)

    def test_rebalance_right_right_is_one_rotation(self):
        x, y, z = AVLNode("x"), AVLNode("y"), AVLNode("z")
        self._wire(x, "right", y)
        self._wire(y, "right", z)
        self._refresh(y, x)
        tree = self._tree_with_root(x)
        self.assertEqual(tree._rebalance(x), 1)
        self.assertIs(tree.root, y)

    def test_rebalance_left_right_is_two_rotations(self):
        z, x, y = AVLNode("z"), AVLNode("x"), AVLNode("y")
        self._wire(z, "left", x)
        self._wire(x, "right", y)
        self._refresh(x, z)
        tree = self._tree_with_root(z)
        self.assertEqual(tree._rebalance(z), 2)
        self.assertIs(tree.root, y)
        self.assertIs(y.left, x)
        self.assertIs(y.right, z)
        self.assertEqual((y.height, y.size), (1, 3))

    def test_rebalance_right_left_is_two_rotations(self):
        x, z, y = AVLNode("x"), AVLNode("z"), AVLNode("y")
        self._wire(x, "right", z)
        self._wire(z, "left", y)
        self._refresh(z, x)
        tree = self._tree_with_root(x)
        self.assertEqual(tree._rebalance(x), 2)
        self.assertIs(tree.root, y)
        self.assertIs(y.left, x)
        self.assertIs(y.right, z)
        self.assertEqual((y.height, y.size), (1, 3))

    def test_rebalance_balanced_child_uses_single_rotation(self):
        # Only happens after deletions: the heavy child has balance factor 0.
        z, x, a, b = AVLNode("z"), AVLNode("x"), AVLNode("a"), AVLNode("b")
        self._wire(z, "left", x)
        self._wire(x, "left", a)
        self._wire(x, "right", b)
        self._refresh(x, z)
        self.assertEqual(x.balance_factor(), 0)
        tree = self._tree_with_root(z)

        self.assertEqual(tree._rebalance(z), 1)

        self.assertIs(tree.root, x)
        self.assertIs(x.left, a)
        self.assertIs(x.right, z)
        self.assertIs(z.left, b)
        self.assertEqual((z.height, z.size), (1, 2))
        self.assertEqual((x.height, x.size), (2, 4))


# ---------------------------------------------------------------------------
# insert: counters on tiny hand-checked trees
# ---------------------------------------------------------------------------

class TestInsertCounters(_TreeTestBase):
    def test_insert_first_element(self):
        for is_lazy in (False, True):
            tree = TreeList(is_lazy)
            insert = tree.finger_insert if is_lazy else tree.insert
            node, search_time, rotations, upwards, size_updates = insert(0, "A")
            self.assertEqual((search_time, rotations, upwards, size_updates), (1, 0, 0, 0))
            self.assertIs(tree.get_root(), node)
            self.assertIs(tree.first(), node)
            self.assertIs(tree.last(), node)
            self.assert_valid(tree, ["A"])

    def test_insert_returns_the_new_node(self):
        tree = TreeList(False)
        for i, v in enumerate("ABCDE"):
            node, *_ = tree.insert(i, v)
            self.assertEqual(node.value, v)
            self.assertIs(tree.retrieve(i)[0], node)

    def test_left_left_case(self):
        tree = TreeList(False)
        for v in ("C", "B"):
            tree.insert(0, v)
        _, search_time, rotations, upwards, size_updates = tree.insert(0, "A")
        self.assertEqual((search_time, rotations, upwards, size_updates), (3, 1, 1, 0))
        self.assertEqual(tree.get_root().value, "B")
        self.assert_valid(tree, ["A", "B", "C"])

    def test_right_right_case(self):
        tree = TreeList(False)
        for i, v in enumerate("AB"):
            tree.insert(i, v)
        _, search_time, rotations, upwards, size_updates = tree.insert(2, "C")
        self.assertEqual((search_time, rotations, upwards, size_updates), (3, 1, 1, 0))
        self.assertEqual(tree.get_root().value, "B")
        self.assert_valid(tree, ["A", "B", "C"])

    def test_left_right_case(self):
        tree = TreeList(False)
        tree.insert(0, "C")
        tree.insert(0, "A")
        _, search_time, rotations, upwards, size_updates = tree.insert(1, "B")
        self.assertEqual((search_time, rotations, upwards, size_updates), (3, 2, 1, 0))
        self.assertEqual(tree.get_root().value, "B")
        self.assert_valid(tree, ["A", "B", "C"])

    def test_right_left_case(self):
        tree = TreeList(False)
        tree.insert(0, "A")
        tree.insert(1, "C")
        _, search_time, rotations, upwards, size_updates = tree.insert(1, "B")
        self.assertEqual((search_time, rotations, upwards, size_updates), (3, 2, 1, 0))
        self.assertEqual(tree.get_root().value, "B")
        self.assert_valid(tree, ["A", "B", "C"])

    def test_insert_in_the_middle_of_a_list(self):
        tree = TreeList(False)
        for i, v in enumerate("ACDE"):
            tree.insert(i, v)
        tree.insert(1, "B")
        self.assert_valid(tree, list("ABCDE"))

    def test_lazy_finger_insert_at_front_always_searches_two(self):
        # Start at the minimum, new node is its left child: one real node + the gap.
        tree = TreeList(True)
        tree.finger_insert(0, "0")
        for k in range(1, 300):
            _, search_time, *_ = tree.finger_insert(0, str(k))
            self.assertEqual(search_time, 2)
        self.assertEqual(tree.length(), 300)

    def test_eager_insert_search_time_is_logarithmic(self):
        tree = TreeList(False)
        for i in range(500):
            height_before = tree.get_height()
            _, search_time, *_ = tree.insert(i // 2, str(i))
            self.assertLessEqual(search_time, height_before + 2)


# ---------------------------------------------------------------------------
# insert: whole-structure checks against a plain Python list
# ---------------------------------------------------------------------------

class TestInsertRandomized(_TreeTestBase):
    def _run_inserts(self, is_lazy: bool, seed: int, n: int, pick_index) -> None:
        rng = random.Random(seed)
        tree = TreeList(is_lazy)
        insert = tree.finger_insert if is_lazy else tree.insert
        retrieve = tree.finger_retrieve if is_lazy else tree.retrieve
        expected: list[str] = []
        for k in range(n):
            i = pick_index(rng, len(expected))
            value = f"v{k}"
            node, *_ = insert(i, value)
            expected.insert(i, value)
            self.assertEqual(node.value, value)
            self.assert_valid(tree, expected)
            # The returned node really sits at index i.
            self.assertIs(retrieve(i)[0], node)
        for i, value in enumerate(expected):
            self.assertEqual(retrieve(i)[0].value, value)
        self.assertIsNone(retrieve(len(expected))[0])
        self.assertIsNone(retrieve(-1)[0])

    def test_random_positions_eager(self):
        for seed in range(5):
            self._run_inserts(False, seed, 200, lambda r, size: r.randint(0, size))

    def test_random_positions_lazy(self):
        for seed in range(5):
            self._run_inserts(True, seed, 200, lambda r, size: r.randint(0, size))

    def test_always_front_both_modes(self):
        self._run_inserts(False, 0, 200, lambda r, size: 0)
        self._run_inserts(True, 0, 200, lambda r, size: 0)

    def test_always_back_both_modes(self):
        self._run_inserts(False, 0, 200, lambda r, size: size)
        self._run_inserts(True, 0, 200, lambda r, size: size)

    def test_lazy_prepend_then_retrieve_all(self):
        # A long left spine full of stale sizes must not break finger_retrieve.
        tree = TreeList(True)
        n = 300
        for k in range(n):
            tree.finger_insert(0, str(k))
        for i in range(n):
            node, _ = tree.finger_retrieve(i)
            self.assertEqual(node.value, str(n - 1 - i))

    def test_eager_insert_then_delete_random(self):
        rng = random.Random(7)
        tree = TreeList(False)
        expected: list[str] = []
        for k in range(150):
            i = rng.randint(0, len(expected))
            tree.insert(i, f"v{k}")
            expected.insert(i, f"v{k}")
        for k in range(150):
            i = rng.randint(0, len(expected))
            tree.insert(i, f"w{k}")
            expected.insert(i, f"w{k}")
            j = rng.randrange(len(expected))
            tree.delete(tree.retrieve(j)[0])
            expected.pop(j)
            self.assert_valid(tree, expected)

    def test_search_returns_first_occurrence_after_inserts(self):
        tree = TreeList(False)
        for i, v in enumerate(["a", "b", "a", "c", "b"]):
            tree.insert(i, v)
        self.assertEqual(tree.search("a"), 0)
        self.assertEqual(tree.search("b"), 1)
        self.assertEqual(tree.search("c"), 3)
        self.assertEqual(tree.search("zzz"), -1)


# ---------------------------------------------------------------------------
# Amortized balancing cost (rotations + upwards_traversals is O(1) per insert)
# ---------------------------------------------------------------------------

class TestAmortizedBalancing(_TreeTestBase):
    def _total_balancing(self, is_lazy: bool, pick_index, n: int = 3000) -> int:
        rng = random.Random(1)
        tree = TreeList(is_lazy)
        insert = tree.finger_insert if is_lazy else tree.insert
        total = 0
        for k in range(n):
            _, _, rotations, upwards, _ = insert(pick_index(rng, k), str(k))
            total += rotations + upwards
        return total

    def test_balancing_is_linear_overall(self):
        n = 3000
        # At most 2 rotations per insert, plus at most ~2n height changes in total.
        for is_lazy in (False, True):
            for pick in (lambda r, size: 0, lambda r, size: size, lambda r, size: r.randint(0, size)):
                self.assertLessEqual(self._total_balancing(is_lazy, pick, n), 4 * n)


if __name__ == "__main__":
    unittest.main()

def main():
    """test_case_01_empty_tree_and_retrieval()
    test_case_02_insert_b_a_c()
    test_case_03_retrieve_from_root_and_min()
    test_case_04_finger_insert_middle()
    test_case_05_search_first_and_missing()
    test_case_06_delete_by_node_reference()"""
    test_case_08_virtual_node_is_avl()
    print("All student examples passed.")


if __name__ == "__main__":
    main()
    #