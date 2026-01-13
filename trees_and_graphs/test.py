"""
Test suite for graph and tree traversal algorithms.

This module provides a flexible testing framework that accepts lists of
functions to test against expected results.
"""

from collections.abc import Callable

from types import GNode, TNode


# ============ TEST TREES ============
# All trees return sequential integers [1, 2, 3, ...] for in-order traversal

# Test Tree 1: Simple balanced tree
# Inorder: [1, 2, 3, 4, 5]
#        3
#       / \
#      2   5
#     /   /
#    1   4
_tree1 = TNode(3)
_tree1.left = TNode(2)
_tree1.right = TNode(5)
_tree1.left.left = TNode(1)
_tree1.right.left = TNode(4)

# Test Tree 2: Left-skewed tree (linked list)
# Inorder: [1, 2, 3]
#      3
#     /
#    2
#   /
#  1
_tree2 = TNode(3)
_tree2.left = TNode(2)
_tree2.left.left = TNode(1)

# Test Tree 3: Right-skewed tree (linked list)
# Inorder: [1, 2, 3]
# 1
#  \
#   2
#    \
#     3
_tree3 = TNode(1)
_tree3.right = TNode(2)
_tree3.right.right = TNode(3)

# Test Tree 4: Single node
# Inorder: [1]
_tree4 = TNode(1)

# Test Tree 5: Complete binary tree
# Inorder: [1, 2, 3, 4, 5, 6, 7]
#         4
#       /   \
#      2     6
#     / \   / \
#    1   3 5   7
_tree5 = TNode(4)
_tree5.left = TNode(2)
_tree5.right = TNode(6)
_tree5.left.left = TNode(1)
_tree5.left.right = TNode(3)
_tree5.right.left = TNode(5)
_tree5.right.right = TNode(7)

# Test Tree 6: Empty tree
# Inorder: []
_tree6 = None

# Test Tree 7: BST (Binary Search Tree)
# Inorder: [1, 2, 3, 4, 5, 6]
#        4
#       / \
#      2   5
#     / \   \
#    1   3   6
_tree7 = TNode(4)
_tree7.left = TNode(2)
_tree7.right = TNode(5)
_tree7.left.left = TNode(1)
_tree7.left.right = TNode(3)
_tree7.right.right = TNode(6)

TEST_TREES = [
    ("Balanced tree", _tree1),
    ("Left-skewed tree", _tree2),
    ("Right-skewed tree", _tree3),
    ("Single node", _tree4),
    ("Complete binary tree", _tree5),
    ("Empty tree", _tree6),
    ("BST", _tree7),
]


# ============ TEST DIRECTED GRAPHS ============
# Combined graph test cases (DAGs and cyclic graphs)

# Graph 1: Simple linear chain
# 1 -> 2 -> 3 -> 4
_graph1_n1 = GNode(1)
_graph1_n2 = GNode(2)
_graph1_n3 = GNode(3)
_graph1_n4 = GNode(4)
_graph1_n1.neighbors = [_graph1_n2]
_graph1_n2.neighbors = [_graph1_n3]
_graph1_n3.neighbors = [_graph1_n4]

# Graph 2: Binary tree-like DAG
#       1
#      / \
#     2   3
#    / \
#   4   5
_graph2_n1 = GNode(1)
_graph2_n2 = GNode(2)
_graph2_n3 = GNode(3)
_graph2_n4 = GNode(4)
_graph2_n5 = GNode(5)
_graph2_n1.neighbors = [_graph2_n2, _graph2_n3]
_graph2_n2.neighbors = [_graph2_n4, _graph2_n5]

# Graph 3: Diamond DAG
#     1
#    / \
#   2   3
#    \ /
#     4
_graph3_n1 = GNode(1)
_graph3_n2 = GNode(2)
_graph3_n3 = GNode(3)
_graph3_n4 = GNode(4)
_graph3_n1.neighbors = [_graph3_n2, _graph3_n3]
_graph3_n2.neighbors = [_graph3_n4]
_graph3_n3.neighbors = [_graph3_n4]

# Graph 4: Single node
_graph4_n1 = GNode(42)

# Graph 5: Empty graph
_graph5_n1 = None

# Graph 6: Star graph (one node pointing to many)
#     1 -> 2, 3, 4, 5
_graph6_n1 = GNode(1)
_graph6_n2 = GNode(2)
_graph6_n3 = GNode(3)
_graph6_n4 = GNode(4)
_graph6_n5 = GNode(5)
_graph6_n1.neighbors = [_graph6_n2, _graph6_n3, _graph6_n4, _graph6_n5]

# Graph 7: Multi-level DAG
#       1
#      /|\
#     2 3 4
#     |/  |
#     5   6
#      \ /
#       7
_graph7_n1 = GNode(1)
_graph7_n2 = GNode(2)
_graph7_n3 = GNode(3)
_graph7_n4 = GNode(4)
_graph7_n5 = GNode(5)
_graph7_n6 = GNode(6)
_graph7_n7 = GNode(7)
_graph7_n1.neighbors = [_graph7_n2, _graph7_n3, _graph7_n4]
_graph7_n2.neighbors = [_graph7_n5]
_graph7_n3.neighbors = [_graph7_n5]
_graph7_n4.neighbors = [_graph7_n6]
_graph7_n5.neighbors = [_graph7_n7]
_graph7_n6.neighbors = [_graph7_n7]

# Graph 8: Simple self-loop
# 1 -> 1
_graph8_n1 = GNode(1)
_graph8_n1.neighbors = [_graph8_n1]

# Graph 9: Two-node cycle
# 1 <-> 2
_graph9_n1 = GNode(1)
_graph9_n2 = GNode(2)
_graph9_n1.neighbors = [_graph9_n2]
_graph9_n2.neighbors = [_graph9_n1]

# Graph 10: Triangle cycle
# 1 -> 2 -> 3 -> 1
_graph10_n1 = GNode(1)
_graph10_n2 = GNode(2)
_graph10_n3 = GNode(3)
_graph10_n1.neighbors = [_graph10_n2]
_graph10_n2.neighbors = [_graph10_n3]
_graph10_n3.neighbors = [_graph10_n1]

# Graph 11: Tail leading into cycle
# 1 -> 2 -> 3 -> 4 -> 2
_graph11_n1 = GNode(1)
_graph11_n2 = GNode(2)
_graph11_n3 = GNode(3)
_graph11_n4 = GNode(4)
_graph11_n1.neighbors = [_graph11_n2]
_graph11_n2.neighbors = [_graph11_n3]
_graph11_n3.neighbors = [_graph11_n4]
_graph11_n4.neighbors = [_graph11_n2]

# Graph 12: Figure-8 (two cycles sharing a node)
# 1 -> 2 -> 3 -> 1, 3 -> 4 -> 5 -> 3
_graph12_n1 = GNode(1)
_graph12_n2 = GNode(2)
_graph12_n3 = GNode(3)
_graph12_n4 = GNode(4)
_graph12_n5 = GNode(5)
_graph12_n1.neighbors = [_graph12_n2]
_graph12_n2.neighbors = [_graph12_n3]
_graph12_n3.neighbors = [_graph12_n1, _graph12_n4]
_graph12_n4.neighbors = [_graph12_n5]
_graph12_n5.neighbors = [_graph12_n3]

# Graph 13: Fully connected (complete graph K4)
_graph13_n1 = GNode(1)
_graph13_n2 = GNode(2)
_graph13_n3 = GNode(3)
_graph13_n4 = GNode(4)
_graph13_n1.neighbors = [_graph13_n2, _graph13_n3, _graph13_n4]
_graph13_n2.neighbors = [_graph13_n1, _graph13_n3, _graph13_n4]
_graph13_n3.neighbors = [_graph13_n1, _graph13_n2, _graph13_n4]
_graph13_n4.neighbors = [_graph13_n1, _graph13_n2, _graph13_n3]

# Graph 14: Long cycle
# 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 1
_graph14_n1 = GNode(1)
_graph14_n2 = GNode(2)
_graph14_n3 = GNode(3)
_graph14_n4 = GNode(4)
_graph14_n5 = GNode(5)
_graph14_n6 = GNode(6)
_graph14_n1.neighbors = [_graph14_n2]
_graph14_n2.neighbors = [_graph14_n3]
_graph14_n3.neighbors = [_graph14_n4]
_graph14_n4.neighbors = [_graph14_n5]
_graph14_n5.neighbors = [_graph14_n6]
_graph14_n6.neighbors = [_graph14_n1]

TEST_GRAPHS = [
    ("Linear chain", _graph1_n1),
    ("Binary tree-like", _graph2_n1),
    ("Diamond DAG", _graph3_n1),
    ("Single node", _graph4_n1),
    ("Empty graph", _graph5_n1),
    ("Star graph", _graph6_n1),
    ("Multi-level DAG", _graph7_n1),
    ("Self-loop", _graph8_n1),
    ("Two-node cycle", _graph9_n1),
    ("Triangle cycle", _graph10_n1),
    ("Tail with cycle", _graph11_n1),
    ("Figure-8 (two cycles)", _graph12_n1),
    ("Complete graph K4", _graph13_n1),
    ("Long cycle (6 nodes)", _graph14_n1),
]


# ============ EXPECTED RESULTS ============

TREE_DFS_EXPECTED = {
    "Preorder": {
        "Balanced tree": [3, 2, 1, 5, 4],
        "Left-skewed tree": [3, 2, 1],
        "Right-skewed tree": [1, 2, 3],
        "Single node": [1],
        "Complete binary tree": [4, 2, 1, 3, 6, 5, 7],
        "Empty tree": [],
        "BST": [4, 2, 1, 3, 5, 6],
    },
    "Inorder": {
        "Balanced tree": [1, 2, 3, 4, 5],
        "Left-skewed tree": [1, 2, 3],
        "Right-skewed tree": [1, 2, 3],
        "Single node": [1],
        "Complete binary tree": [1, 2, 3, 4, 5, 6, 7],
        "Empty tree": [],
        "BST": [1, 2, 3, 4, 5, 6],
    },
    "Postorder": {
        "Balanced tree": [1, 2, 4, 5, 3],
        "Left-skewed tree": [1, 2, 3],
        "Right-skewed tree": [3, 2, 1],
        "Single node": [1],
        "Complete binary tree": [1, 3, 2, 5, 7, 6, 4],
        "Empty tree": [],
        "BST": [1, 3, 2, 6, 5, 4],
    },
}

TREE_BFS_EXPECTED = {
    "Balanced tree": [3, 2, 5, 1, 4],
    "Left-skewed tree": [3, 2, 1],
    "Right-skewed tree": [1, 2, 3],
    "Single node": [1],
    "Complete binary tree": [4, 2, 6, 1, 3, 5, 7],
    "Empty tree": [],
    "BST": [4, 2, 5, 1, 3, 6],
}

GRAPH_DFS_EXPECTED = {
    "Linear chain": [1, 2, 3, 4],
    "Binary tree-like": [1, 2, 4, 5, 3],
    "Diamond DAG": [1, 2, 4, 3],
    "Single node": [42],
    "Empty graph": [],
    "Star graph": [1, 2, 3, 4, 5],
    "Multi-level DAG": [1, 2, 5, 7, 3, 4, 6],
    "Self-loop": [1],
    "Two-node cycle": [1, 2],
    "Triangle cycle": [1, 2, 3],
    "Tail with cycle": [1, 2, 3, 4],
    "Figure-8 (two cycles)": [1, 2, 3, 4, 5],
    "Complete graph K4": [1, 2, 3, 4],
    "Long cycle (6 nodes)": [1, 2, 3, 4, 5, 6],
}

GRAPH_BFS_EXPECTED = {
    "Linear chain": [1, 2, 3, 4],
    "Binary tree-like": [1, 2, 3, 4, 5],
    "Diamond DAG": [1, 2, 3, 4],
    "Single node": [42],
    "Empty graph": [],
    "Star graph": [1, 2, 3, 4, 5],
    "Multi-level DAG": [1, 2, 3, 4, 5, 6, 7],
    "Self-loop": [1],
    "Two-node cycle": [1, 2],
    "Triangle cycle": [1, 2, 3],
    "Tail with cycle": [1, 2, 3, 4],
    "Figure-8 (two cycles)": [1, 2, 3, 4, 5],
    "Complete graph K4": [1, 2, 3, 4],
    "Long cycle (6 nodes)": [1, 2, 3, 4, 5, 6],
}


# ============ TEST SUITE FUNCTIONS ============


def run_tree_dfs_tests(
    traversal_functions: list[tuple[str, list[tuple[str, Callable]]]],
) -> tuple[int, int]:
    """
    Run Tree DFS tests for multiple traversal types and implementations.

    Args:
        traversal_functions: List of (traversal_name, [(fn_name, fn), ...]) tuples
            e.g., [("Preorder", [("Recursive", fn1), ("Iterative", fn2)]), ...]

    Returns:
        Tuple of (passed_count, failed_count)
    """
    total_passed = 0
    total_failed = 0

    for idx, (traversal_name, functions) in enumerate(traversal_functions):
        print("=" * 60)
        print(f"SECTION 1.{idx + 1}: TREE DFS - {traversal_name.upper()}")
        print(
            f"Validating: {len(functions)} implementation(s) against expected results"
        )
        print("=" * 60)

        for tree_name, tree in TEST_TREES:
            expected = TREE_DFS_EXPECTED[traversal_name][tree_name]
            print(f"  {tree_name}:")
            print(f"    Expected:  {expected}")

            for fn_name, fn in functions:
                result = []
                fn(tree, lambda val: result.append(val))

                match = result == expected
                status = "✓ PASS" if match else "✗ FAIL"

                if match:
                    total_passed += 1
                else:
                    total_failed += 1

                print(f"    {status} {fn_name}: {result}")
        print()

    print("=" * 60)
    print("SECTION 1 SUMMARY: TREE DFS")
    print("=" * 60)
    print(f"Tests Passed: {total_passed}/{total_passed + total_failed}")
    if total_failed == 0:
        print("Result: ✓ All Tree DFS tests passed!")
    else:
        print(f"Result: ✗ {total_failed} test(s) failed!")

    return total_passed, total_failed


def run_tree_bfs_tests(
    bfs_functions: list[tuple[str, Callable]],
) -> tuple[int, int]:
    """
    Run Tree BFS tests for multiple implementations.

    Args:
        bfs_functions: List of (fn_name, fn) tuples

    Returns:
        Tuple of (passed_count, failed_count)
    """
    print("\n")
    print("=" * 60)
    print("SECTION 2: TREE BFS - LEVEL ORDER")
    print(
        f"Validating: {len(bfs_functions)} implementation(s) against expected results"
    )
    print("=" * 60)

    bfs_passed = 0
    bfs_failed = 0

    for tree_name, tree in TEST_TREES:
        expected = TREE_BFS_EXPECTED[tree_name]
        print(f"  {tree_name}:")
        print(f"    Expected: {expected}")

        for fn_name, fn in bfs_functions:
            result = []
            fn(tree, lambda val: result.append(val))

            match = result == expected
            status = "✓ PASS" if match else "✗ FAIL"

            if match:
                bfs_passed += 1
            else:
                bfs_failed += 1

            print(f"    {status} {fn_name}: {result}")

    print()
    print("=" * 60)
    print("SECTION 2 SUMMARY: TREE BFS")
    print("=" * 60)
    print(f"Tests Passed: {bfs_passed}/{bfs_passed + bfs_failed}")
    if bfs_failed == 0:
        print("Result: ✓ All Tree BFS tests passed!")
    else:
        print(f"Result: ✗ {bfs_failed} test(s) failed!")

    return bfs_passed, bfs_failed


def run_graph_dfs_tests(
    dfs_functions: list[tuple[str, Callable]],
) -> tuple[int, int]:
    """
    Run Graph DFS tests for multiple implementations.

    Args:
        dfs_functions: List of (fn_name, fn) tuples

    Returns:
        Tuple of (passed_count, failed_count)
    """
    print("\n")
    print("=" * 60)
    print("SECTION 3: GRAPH DFS")
    print(
        f"Validating: {len(dfs_functions)} implementation(s) against expected results"
    )
    print("=" * 60)

    graph_dfs_passed = 0
    graph_dfs_failed = 0

    for graph_name, graph in TEST_GRAPHS:
        expected = GRAPH_DFS_EXPECTED[graph_name]
        print(f"  {graph_name}:")
        print(f"    Expected:  {expected}")

        for fn_name, fn in dfs_functions:
            result = []
            nodes = [graph] if graph else []
            fn(nodes, lambda val: result.append(val))

            match = result == expected
            status = "✓ PASS" if match else "✗ FAIL"

            if match:
                graph_dfs_passed += 1
            else:
                graph_dfs_failed += 1

            print(f"    {status} {fn_name}: {result}")

    print()
    print("=" * 60)
    print("SECTION 3 SUMMARY: GRAPH DFS")
    print("=" * 60)
    print(f"Tests Passed: {graph_dfs_passed}/{graph_dfs_passed + graph_dfs_failed}")
    if graph_dfs_failed == 0:
        print("Result: ✓ All Graph DFS tests passed!")
    else:
        print(f"Result: ✗ {graph_dfs_failed} test(s) failed!")

    return graph_dfs_passed, graph_dfs_failed


def run_graph_bfs_tests(
    bfs_functions: list[tuple[str, Callable]],
) -> tuple[int, int]:
    """
    Run Graph BFS tests for multiple implementations.

    Args:
        bfs_functions: List of (fn_name, fn) tuples

    Returns:
        Tuple of (passed_count, failed_count)
    """
    print("\n")
    print("=" * 60)
    print("SECTION 4: GRAPH BFS")
    print(
        f"Validating: {len(bfs_functions)} implementation(s) against expected results"
    )
    print("=" * 60)

    graph_bfs_passed = 0
    graph_bfs_failed = 0

    for graph_name, graph in TEST_GRAPHS:
        expected = GRAPH_BFS_EXPECTED[graph_name]
        print(f"  {graph_name}:")
        print(f"    Expected: {expected}")

        for fn_name, fn in bfs_functions:
            result = []
            nodes = [graph] if graph else []
            fn(nodes, lambda val: result.append(val))

            match = result == expected
            status = "✓ PASS" if match else "✗ FAIL"

            if match:
                graph_bfs_passed += 1
            else:
                graph_bfs_failed += 1

            print(f"    {status} {fn_name}: {result}")

    print()
    print("=" * 60)
    print("SECTION 4 SUMMARY: GRAPH BFS")
    print("=" * 60)
    print(f"Tests Passed: {graph_bfs_passed}/{graph_bfs_passed + graph_bfs_failed}")
    if graph_bfs_failed == 0:
        print("Result: ✓ All Graph BFS tests passed!")
    else:
        print(f"Result: ✗ {graph_bfs_failed} test(s) failed!")

    return graph_bfs_passed, graph_bfs_failed


def print_overall_summary(
    tree_dfs_results: tuple[int, int],
    tree_bfs_results: tuple[int, int],
    graph_dfs_results: tuple[int, int],
    graph_bfs_results: tuple[int, int],
) -> None:
    """
    Print the overall test summary.

    Args:
        tree_dfs_results: (passed, failed) for Tree DFS tests
        tree_bfs_results: (passed, failed) for Tree BFS tests
        graph_dfs_results: (passed, failed) for Graph DFS tests
        graph_bfs_results: (passed, failed) for Graph BFS tests
    """
    tree_dfs_passed, tree_dfs_failed = tree_dfs_results
    tree_bfs_passed, tree_bfs_failed = tree_bfs_results
    graph_dfs_passed, graph_dfs_failed = graph_dfs_results
    graph_bfs_passed, graph_bfs_failed = graph_bfs_results

    print("\n")
    print("=" * 60)
    print("SECTION 5: OVERALL TEST SUMMARY")
    print("=" * 60)

    all_passed = tree_dfs_passed + tree_bfs_passed + graph_dfs_passed + graph_bfs_passed
    all_total = (
        tree_dfs_passed
        + tree_dfs_failed
        + tree_bfs_passed
        + tree_bfs_failed
        + graph_dfs_passed
        + graph_dfs_failed
        + graph_bfs_passed
        + graph_bfs_failed
    )

    print(
        f"Section 1 (Tree DFS):   {tree_dfs_passed}/{tree_dfs_passed + tree_dfs_failed} passed"
    )
    print(
        f"Section 2 (Tree BFS):   {tree_bfs_passed}/{tree_bfs_passed + tree_bfs_failed} passed"
    )
    print(
        f"Section 3 (Graph DFS):  {graph_dfs_passed}/{graph_dfs_passed + graph_dfs_failed} passed"
    )
    print(
        f"Section 4 (Graph BFS):  {graph_bfs_passed}/{graph_bfs_passed + graph_bfs_failed} passed"
    )
    print("-" * 40)
    print(f"Total Tests Passed: {all_passed}/{all_total}")

    total_failures = (
        tree_dfs_failed + tree_bfs_failed + graph_dfs_failed + graph_bfs_failed
    )
    if total_failures == 0:
        print("\nFinal Result: ✓ ALL TESTS PASSED!")
    else:
        print(f"\nFinal Result: ✗ {total_failures} test(s) failed!")


def run_all_tests(
    tree_dfs_functions: list[tuple[str, list[tuple[str, Callable]]]],
    tree_bfs_functions: list[tuple[str, Callable]],
    graph_dfs_functions: list[tuple[str, Callable]],
    graph_bfs_functions: list[tuple[str, Callable]],
) -> None:
    """
    Run all traversal tests and print overall summary.

    Args:
        tree_dfs_functions: List of (traversal_name, [(fn_name, fn), ...]) tuples
        tree_bfs_functions: List of (fn_name, fn) tuples
        graph_dfs_functions: List of (fn_name, fn) tuples
        graph_bfs_functions: List of (fn_name, fn) tuples
    """
    tree_dfs_results = run_tree_dfs_tests(tree_dfs_functions)
    tree_bfs_results = run_tree_bfs_tests(tree_bfs_functions)
    graph_dfs_results = run_graph_dfs_tests(graph_dfs_functions)
    graph_bfs_results = run_graph_bfs_tests(graph_bfs_functions)

    print_overall_summary(
        tree_dfs_results, tree_bfs_results, graph_dfs_results, graph_bfs_results
    )
