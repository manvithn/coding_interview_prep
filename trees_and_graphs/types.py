"""
Type definitions for tree and graph traversal algorithms.

This module defines the node types used by both the implementation
and test modules.
"""

from __future__ import annotations


class TNode:
    """Binary tree node."""

    def __init__(self, val: int) -> None:
        self.val: int = val
        self.left: TNode | None = None
        self.right: TNode | None = None


class GNode:
    """Directed graph node."""

    def __init__(self, val: int) -> None:
        self.val: int = val
        self.neighbors: list[GNode] = []
