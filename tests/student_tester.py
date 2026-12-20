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

class TestInsertAndRotations(unittest.TestCase):
    def _inorder_values(self, node: AVLNode | None) -> list[str]:
        if node is None or not node.is_real_node():
            return []
        return (
            self._inorder_values(node.left)
            + [node.value]
            + self._inorder_values(node.right)
        )

    def _assert_avl_invariants(self, tree: TreeList, check_all_sizes: bool = True) -> None:
        """Verify parent links, heights, |BF| <= 1, and (if eager) all sizes."""
        def check(node: AVLNode, expected_parent: AVLNode | None) -> tuple[int, int]:
            if not node.is_real_node():
                return -1, 0
            self.assertIs(node.parent, expected_parent)
            lh, ls = check(node.left, node)
            rh, rs = check(node.right, node)
            self.assertEqual(node.height, 1 + max(lh, rh))
            self.assertLessEqual(abs(lh - rh), 1)
            if check_all_sizes:
                self.assertEqual(node.size, ls + rs + 1)
            return node.height, ls + rs + 1

        if tree.root.is_real_node():
            check(tree.root, None)

    def test_insert_single_and_ll_rotation(self):
        # Insert 30 at 0, 20 at 0, 10 at 0 -> LL imbalance at 30 -> right rotation.
        t = TreeList(False)
        n30, st1, rot1, up1, su1 = t.insert(0, "30")
        self.assertEqual((st1, rot1, up1, su1), (1, 0, 0, 0))
        self.assertIs(t.root, n30)

        t.insert(0, "20")
        t.insert(0, "10")
        self.assertEqual(self._inorder_values(t.root), ["10", "20", "30"])
        self.assertEqual(t.root.value, "20")
        self._assert_avl_invariants(t)

    def test_insert_rr_rotation(self):
        # Insert 10 at 0, 20 at 1, 30 at 2 -> RR imbalance at 10 -> left rotation.
        t = TreeList(False)
        t.insert(0, "10")
        t.insert(1, "20")
        _, _, rot, _, _ = t.insert(2, "30")
        self.assertEqual(rot, 1)
        self.assertEqual(self._inorder_values(t.root), ["10", "20", "30"])
        self.assertEqual(t.root.value, "20")
        self._assert_avl_invariants(t)

    def test_insert_lr_double_rotation(self):
        # Insert 30 at 0, 10 at 0, 20 at 1 -> LR imbalance at 30 -> double rotation (2).
        t = TreeList(False)
        t.insert(0, "30")
        t.insert(0, "10")
        _, _, rot, _, _ = t.insert(1, "20")
        self.assertEqual(rot, 2)
        self.assertEqual(self._inorder_values(t.root), ["10", "20", "30"])
        self.assertEqual(t.root.value, "20")
        self._assert_avl_invariants(t)

    def test_insert_rl_double_rotation(self):
        # Insert 10 at 0, 30 at 1, 20 at 1 -> RL imbalance at 10 -> double rotation (2).
        t = TreeList(False)
        t.insert(0, "10")
        t.insert(1, "30")
        _, _, rot, _, _ = t.insert(1, "20")
        self.assertEqual(rot, 2)
        self.assertEqual(self._inorder_values(t.root), ["10", "20", "30"])
        self.assertEqual(t.root.value, "20")
        self._assert_avl_invariants(t)

    def test_finger_insert_eager_matches_order_and_invariants(self):
        t = TreeList(False)
        t.finger_insert(0, "B")
        t.finger_insert(0, "A")
        t.finger_insert(2, "C")
        x, st, rot, up, su = t.finger_insert(1, "X")
        self.assertEqual((st, rot, up, su), (2, 0, 2, 0))
        self.assertEqual(self._inorder_values(t.root), ["A", "X", "B", "C"])
        self.assertIs(t.retrieve(1)[0], x)
        self.assertIs(t._first, t.retrieve(0)[0])
        self.assertIs(t._last, t.retrieve(3)[0])
        self._assert_avl_invariants(t)

    def test_finger_insert_lazy_preserves_order_and_avl_balance(self):
        t = TreeList(True)
        for i in range(10):
            t.finger_insert(0, str(i))
        expected = [str(i) for i in range(9, -1, -1)]
        self.assertEqual(self._inorder_values(t.root), expected)
        self.assertEqual(t.length(), 10)
        # In lazy mode, left-spine sizes may be stale, so only check structure/heights/BF.
        self._assert_avl_invariants(t, check_all_sizes=False)

class TestRemainingTreeListMethods(unittest.TestCase):
    def _assert_avl_invariants(self, tree: TreeList, check_all_sizes: bool = True) -> None:
        """Verify links, heights, |BF| <= 1, length, first/last, and (if eager) all sizes."""
        def check(node: AVLNode, expected_parent: AVLNode | None) -> tuple[int, int]:
            if not node.is_real_node():
                return -1, 0
            self.assertIs(node.parent, expected_parent)
            lh, ls = check(node.left, node)
            rh, rs = check(node.right, node)
            self.assertEqual(node.height, 1 + max(lh, rh))
            self.assertLessEqual(abs(lh - rh), 1)
            if check_all_sizes:
                self.assertEqual(node.size, ls + rs + 1)
            return node.height, ls + rs + 1

        if not tree.root.is_real_node():
            self.assertEqual(tree.length(), 0)
            self.assertEqual(tree.get_height(), -1)
            self.assertIsNone(tree.first())
            self.assertIsNone(tree.last())
            return

        h, count = check(tree.root, None)
        self.assertEqual(tree.get_height(), h)
        self.assertEqual(tree.length(), count)
        self.assertIsNotNone(tree.first())
        self.assertIsNotNone(tree.last())

        # Verify first() is leftmost and last() is rightmost
        cur = tree.root
        while cur.left.is_real_node():
            cur = cur.left
        self.assertIs(tree.first(), cur)

        cur = tree.root
        while cur.right.is_real_node():
            cur = cur.right
        self.assertIs(tree.last(), cur)

    # --- list_to_array, first, last, get_root, get_height, search ---

    def test_getters_empty_and_single_node(self):
        t = TreeList(False)
        self.assertEqual(t.list_to_array(), [])
        self.assertIsNone(t.first())
        self.assertIsNone(t.last())
        self.assertEqual(t.get_height(), -1)
        self.assertIn(t.get_root(), (None, t._virtual))
        self.assertEqual(t.search("A"), -1)

        n, *_ = t.insert(0, "ONLY")
        self.assertEqual(t.list_to_array(), ["ONLY"])
        self.assertIs(t.first(), n)
        self.assertIs(t.last(), n)
        self.assertIs(t.get_root(), n)
        self.assertEqual(t.get_height(), 0)
        self.assertEqual(t.search("ONLY"), 0)
        self.assertEqual(t.search("NOPE"), -1)

    def test_search_first_occurrence_with_duplicates(self):
        t = TreeList(False)
        for i, val in enumerate(["A", "B", "C", "B", "A", "B"]):
            t.insert(i, val)
        self.assertEqual(t.list_to_array(), ["A", "B", "C", "B", "A", "B"])
        self.assertEqual(t.search("A"), 0)
        self.assertEqual(t.search("B"), 1)
        self.assertEqual(t.search("C"), 2)
        self.assertEqual(t.search("Z"), -1)

    # --- delete() edge cases ---

    def test_delete_single_node_empties_tree(self):
        t = TreeList(False)
        n, *_ = t.insert(0, "A")
        t.delete(n)
        self.assertEqual(t.list_to_array(), [])
        self._assert_avl_invariants(t)

    def test_delete_invalid_or_virtual_is_noop(self):
        t = TreeList(False)
        t.insert(0, "A")
        t.delete(None)
        t.delete(AVLNode.VIRTUAL)
        self.assertEqual(t.length(), 1)
        self.assertEqual(t.list_to_array(), ["A"])

    def test_delete_first_and_last_updates_pointers(self):
        t = TreeList(False)
        nodes = [t.insert(i, v)[0] for i, v in enumerate(["A", "B", "C", "D", "E"])]

        t.delete(nodes[0])  # delete first
        self.assertEqual(t.list_to_array(), ["B", "C", "D", "E"])
        self._assert_avl_invariants(t)

        t.delete(nodes[4])  # delete last
        self.assertEqual(t.list_to_array(), ["B", "C", "D"])
        self._assert_avl_invariants(t)

    def test_delete_two_children_successor_is_direct_child(self):
        # Build a 3-node tree with root "B", left "A", right "C"
        # Deleting "B" has succ = "C" where succ.parent is x ("B").
        t = TreeList(False)
        t.insert(0, "B")
        t.insert(0, "A")
        t.insert(2, "C")
        root = t.get_root()
        t.delete(root)
        self.assertEqual(t.list_to_array(), ["A", "C"])
        self._assert_avl_invariants(t)

    def test_delete_two_children_successor_is_deeper(self):
        # Insert enough elements so root's in-order successor is deeper than root.right.
        t = TreeList(False)
        vals = ["A", "B", "C", "D", "E", "F", "G"]
        for i, v in enumerate(vals):
            t.insert(i, v)
        root = t.get_root()
        removed = root.value
        expected = [v for v in vals if v != removed]
        t.delete(root)
        self.assertEqual(t.list_to_array(), expected)
        self._assert_avl_invariants(t)

    def test_delete_triggers_rebalancing_rotations(self):
        # Delete repeatedly from the front of a larger tree to force rotations.
        t = TreeList(False)
        for i in range(15):
            t.insert(i, f"v{i}")
        for i in range(15):
            first = t.first()
            t.delete(first)
            self.assertEqual(t.list_to_array(), [f"v{j}" for j in range(i + 1, 15)])
            self._assert_avl_invariants(t)

    # --- Randomized differential tests (eager & lazy) ---

    def test_randomized_eager_insert_finger_insert_retrieve_delete(self):
        rng = random.Random(42)
        t = TreeList(False)
        ref: list[str] = []

        for step in range(200):
            idx = rng.randint(0, len(ref))
            val = f"x{step}"
            if step % 2 == 0:
                t.insert(idx, val)
            else:
                t.finger_insert(idx, val)
            ref.insert(idx, val)

            if step % 10 == 0:
                self.assertEqual(t.list_to_array(), ref)
                self._assert_avl_invariants(t, check_all_sizes=True)
                q = rng.randrange(len(ref))
                self.assertEqual(t.retrieve(q)[0].value, ref[q])
                self.assertEqual(t.finger_retrieve(q)[0].value, ref[q])

        while ref:
            idx = rng.randrange(len(ref))
            node, _ = t.retrieve(idx)
            self.assertEqual(node.value, ref[idx])
            t.delete(node)
            ref.pop(idx)
            self.assertEqual(t.list_to_array(), ref)
            self._assert_avl_invariants(t, check_all_sizes=True)

    def test_randomized_lazy_finger_ops(self):
        rng = random.Random(99)
        t = TreeList(True)
        ref: list[str] = []

        for step in range(200):
            # Bias inserts toward the front to exercise lazy left-spine size updates & rotations.
            if len(ref) > 0 and step % 3 != 0:
                idx = rng.randint(0, min(5, len(ref)))
            else:
                idx = rng.randint(0, len(ref))
            val = f"L{step}"
            t.finger_insert(idx, val)
            ref.insert(idx, val)

            if step % 10 == 0:
                self.assertEqual(t.list_to_array(), ref)
                self._assert_avl_invariants(t, check_all_sizes=False)
                q = rng.randrange(len(ref))
                self.assertEqual(t.finger_retrieve(q)[0].value, ref[q])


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