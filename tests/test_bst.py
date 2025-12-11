# tests/test_bst.py

import pytest
from bst import BinarySearchTree


def test_insert_and_search():
    bst = BinarySearchTree()
    bst.insert(10, "A")
    bst.insert(5, "B")
    bst.insert(15, "C")

    assert bst.search(10) == "A"
    assert bst.search(5) == "B"
    assert bst.search(15) == "C"
    assert bst.search(20) is None


def test_update_on_insert():
    bst = BinarySearchTree()
    bst.insert(10, "Old")
    bst.insert(10, "New")
    assert bst.search(10) == "New"


def test_delete_leaf():
    bst = BinarySearchTree()
    bst.insert(10, "A")
    bst.insert(5, "B")
    bst.delete(5)
    assert bst.search(5) is None
    assert bst.search(10) == "A"


def test_delete_node_with_one_child():
    bst = BinarySearchTree()
    bst.insert(10, "A")
    bst.insert(5, "B")
    bst.insert(3, "C")
    bst.delete(5)
    assert bst.search(5) is None
    assert bst.search(3) == "C"
    assert bst.search(10) == "A"


def test_delete_node_with_two_children():
    bst = BinarySearchTree()
    bst.insert(10, "A")
    bst.insert(5, "B")
    bst.insert(15, "C")
    bst.insert(12, "D")
    bst.delete(10)

    assert bst.search(10) is None
    assert bst.search(12) == "D"
    assert bst.search(15) == "C"
    assert bst.search(5) == "B"


def test_height():
    bst = BinarySearchTree()
    assert bst.height() == -1

    bst.insert(10, "A")
    assert bst.height() == 0

    bst.insert(5, "B")
    assert bst.height() == 1

    bst.insert(15, "C")
    assert bst.height() == 1

    bst.insert(20, "D")
    assert bst.height() == 2


def test_is_balanced():
    bst = BinarySearchTree()
    assert bst.is_balanced()

    bst.insert(10, "A")
    bst.insert(5, "B")
    bst.insert(15, "C")
    assert bst.is_balanced()

    bst.insert(20, "D")
    bst.insert(25, "E")
    assert not bst.is_balanced()