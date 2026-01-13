"""
Tree and Graph Traversal Solutions

This module contains complete implementations of tree and graph traversal algorithms:
- Tree DFS: Preorder, Inorder, Postorder (recursive and iterative)
- Tree BFS: Level-order traversal
- Graph DFS: Recursive and iterative with visited tracking
- Graph BFS: With visited tracking

See test.py for test cases and expected results.
"""

from collections import deque
from collections.abc import Callable

from types import GNode, TNode


# Depth First Traversals


def dfs_tree_preorder_recursive(node: TNode, visit: Callable[[int], None]) -> None:
    if node:
        visit(node.val)
        dfs_tree_preorder_recursive(node.left, visit)
        dfs_tree_preorder_recursive(node.right, visit)


def dfs_tree_inorder_recursive(node: TNode, visit: Callable[[int], None]) -> None:
    if node:
        dfs_tree_inorder_recursive(node.left, visit)
        visit(node.val)
        dfs_tree_inorder_recursive(node.right, visit)


def dfs_tree_postorder_recursive(node: TNode, visit: Callable[[int], None]) -> None:
    if node:
        dfs_tree_postorder_recursive(node.left, visit)
        dfs_tree_postorder_recursive(node.right, visit)
        visit(node.val)


def dfs_tree_preorder_iterative(node: TNode, visit: Callable[[int], None]) -> None:
    if not node:
        return
    stack = [node]
    while stack:
        node = stack.pop()
        visit(node.val)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)


def dfs_tree_inorder_iterative(node: TNode, visit: Callable[[int], None]) -> None:
    if not node:
        return
    stack = [(node, False)]
    while stack:
        node, f = stack.pop()
        if not f:
            if node.right:
                stack.append((node.right, False))
            stack.append((node, True))
            if node.left:
                stack.append((node.left, False))
        else:
            visit(node.val)


def dfs_tree_postorder_iterative(node: TNode, visit: Callable[[int], None]) -> None:
    if not node:
        return
    stack = [(node, False)]
    while stack:
        node, f = stack.pop()
        if not f:
            stack.append((node, True))
            if node.right:
                stack.append((node.right, False))
            if node.left:
                stack.append((node.left, False))
        else:
            visit(node.val)


def bfs_tree(node: TNode, visit: Callable[[int], None]) -> None:
    if not node:
        return
    queue = deque([node])
    while queue:
        node = queue.popleft()
        visit(node.val)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)


# for graphs, we don't need to check for None, as neighbors are represented by a list which may be empty


def dfs_graph_recursive(nodes: list[GNode], visit: Callable[[int], None]) -> None:
    visited = set()

    def dfs_helper(node: GNode, visit: Callable[[int], None]) -> None:
        nonlocal visited
        if node not in visited:
            visited.add(node)
            visit(node.val)
            for n in node.neighbors:
                dfs_helper(n, visit)

    for node in nodes:
        dfs_helper(node, visit)


# note that "seen" is not the same as `visited`:
# `seen`` tracks when nodes are pushed onto the stack
# `visited` tracks when nodes are popped from the stack
# this leads to two valid approaches depending on the semantics of the stack


# add all nodes, check later if we've processed them
def dfs_graph_iterative1(nodes: list[GNode], visit: Callable[[int], None]) -> None:
    visited = set()
    stack = list(nodes)
    while stack:
        node = stack.pop()
        if node not in visited:
            visited.add(node)
            visit(node.val)
            for n in node.neighbors[::-1]:
                stack.append(n)


# add only nodes we haven't seen
def dfs_graph_iterative2(nodes: list[GNode], visit: Callable[[int], None]) -> None:
    seen = set(nodes)
    stack = list(nodes)
    while stack:
        node = stack.pop()
        visit(node.val)
        for n in node.neighbors[::-1]:
            if n not in seen:
                seen.add(n)
                stack.append(n)


# this does not work because we are checking "seen" when pushing onto the stack, but only updating "seen" when popping from the stack
# so by the time a node is popped and "seen", it may have already been pushed multiple times
# def dfs_graph_iterative3(nodes: list[GNode], visit: Callable[[int], None]) -> None:
#     seen = set()
#     stack = list(nodes)
#     while stack:
#         node = stack.pop()
#         seen.add(node)
#         visit(node.val)
#         for n in node.neighbors[::-1]:
#             if n not in seen:
#                 stack.append(n)


def bfs_graph1(nodes: list[GNode], visit: Callable[[int], None]) -> None:
    visited = set()
    queue = deque(nodes)
    while queue:
        node = queue.popleft()
        if node not in visited:
            visited.add(node)
            visit(node.val)
            for n in node.neighbors:
                queue.append(n)


def bfs_graph2(nodes: list[GNode], visit: Callable[[int], None]) -> None:
    seen = set(nodes)
    queue = deque(nodes)
    while queue:
        node = queue.popleft()
        visit(node.val)
        for n in node.neighbors:
            if n not in seen:
                seen.add(n)
                queue.append(n)


# same as dfs_graph_iterative3, this will not work
# def bfs_graph3(nodes: list[GNode], visit: Callable[[int], None]) -> None:
#     seen = set(nodes)
#     queue = deque(nodes)
#     while queue:
#         node = queue.popleft()
#         seen.add(node)
#         visit(node.val)
#         for n in node.neighbors:
#             if n not in seen:
#                 queue.append(n)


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
        ("Iterative1", dfs_graph_iterative1),
        ("Iterative2", dfs_graph_iterative2),
    ]

    # -------- Functions to Test: Graph BFS --------
    # Format: [(fn_name, fn), ...]
    graph_bfs_functions = [
        ("BFS1", bfs_graph1),
        ("BFS2", bfs_graph2),
    ]

    # -------- Run All Tests --------
    run_all_tests(
        tree_dfs_functions=tree_dfs_functions,
        tree_bfs_functions=tree_bfs_functions,
        graph_dfs_functions=graph_dfs_functions,
        graph_bfs_functions=graph_bfs_functions,
    )
