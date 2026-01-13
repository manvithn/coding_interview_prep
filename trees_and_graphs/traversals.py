"""
Tree and Graph Traversal Templates

This module contains stub implementations for tree and graph traversal algorithms.
Implement the functions and run the file to test your implementations.

Templates to implement:
- Tree DFS: Preorder, Inorder, Postorder (recursive and iterative)
- Tree BFS: Level-order traversal
- Graph DFS: Recursive and iterative with visited tracking
- Graph BFS: With visited tracking

See test.py for test cases and expected results.
"""

from collections import deque
from typing import Callable

from types import GNode, TNode


# Depth First Traversals


def dfs_tree_preorder_recursive(node: TNode, visit: Callable[[int], None]) -> None:
    pass


def dfs_tree_inorder_recursive(node: TNode, visit: Callable[[int], None]) -> None:
    pass


def dfs_tree_postorder_recursive(node: TNode, visit: Callable[[int], None]) -> None:
    pass


def dfs_tree_preorder_iterative(node: TNode, visit: Callable[[int], None]) -> None:
    pass


# optional
def dfs_tree_inorder_iterative(node: TNode, visit: Callable[[int], None]) -> None:
    pass


# optional
def dfs_tree_postorder_iterative(node: TNode, visit: Callable[[int], None]) -> None:
    pass


def bfs_tree(node: TNode, visit: Callable[[int], None]) -> None:
    pass


def dfs_graph_recursive(nodes: list[GNode], visit: Callable[[int], None]) -> None:
    pass


def dfs_graph_iterative(nodes: list[GNode], visit: Callable[[int], None]) -> None:
    pass


def bfs_graph(nodes: list[GNode], visit: Callable[[int], None]) -> None:
    pass


# ============ TEST RUNNER ============
# Runs all traversal tests when executed directly.
# Calls into test.py with lists of functions to test.
if __name__ == "__main__":
    from test import run_all_tests

    # -------- Functions to Test: Tree DFS --------
    # Format: [(traversal_name, [(fn_name, fn), ...]), ...]
    tree_dfs_functions = [
        (
            "Preorder",
            [
                ("Recursive", dfs_tree_preorder_recursive),
                ("Iterative", dfs_tree_preorder_iterative),
            ],
        ),
        (
            "Inorder",
            [
                ("Recursive", dfs_tree_inorder_recursive),
                ("Iterative", dfs_tree_inorder_iterative),
            ],
        ),
        (
            "Postorder",
            [
                ("Recursive", dfs_tree_postorder_recursive),
                ("Iterative", dfs_tree_postorder_iterative),
            ],
        ),
    ]

    # -------- Functions to Test: Tree BFS --------
    # Format: [(fn_name, fn), ...]
    tree_bfs_functions = [
        ("BFS", bfs_tree),
    ]

    # -------- Functions to Test: Graph DFS --------
    # Format: [(fn_name, fn), ...]
    graph_dfs_functions = [
        ("Recursive", dfs_graph_recursive),
        ("Iterative", dfs_graph_iterative),
    ]

    # -------- Functions to Test: Graph BFS --------
    # Format: [(fn_name, fn), ...]
    graph_bfs_functions = [
        ("BFS", bfs_graph),
    ]

    # -------- Run All Tests --------
    run_all_tests(
        tree_dfs_functions=tree_dfs_functions,
        tree_bfs_functions=tree_bfs_functions,
        graph_dfs_functions=graph_dfs_functions,
        graph_bfs_functions=graph_bfs_functions,
    )
