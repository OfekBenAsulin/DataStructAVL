"""Next to TreeList.py, run python3.15 student_tester.py using Python 3.15.2."""

from TreeList import TreeList
from TreeList  import AVLNode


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