"""
Binary Search Templates

This module contains the core binary search templates.
All variants can be derived from two fundamental templates:
1. first_true - find first index where condition becomes True
2. last_true - find last index where condition is True

See the end of file for LeetCode problems reference.
See test.py for test cases and expected results.
"""

from bisect import bisect_left, bisect_right
from typing import Callable


# Template: first_true
def first_true(nums: list[int], condition: Callable[[int], bool]) -> int:
    """
    Find the first (minimum) value where condition is True.

    Assumes: condition is monotonic (False, False, ..., False, True, True, ..., True)
    Returns: first value where condition(value) is True, or right + 1 if never True

    Common case: left=0, right=6 (7 elements)
        Index:     0     1     2     3     4     5     6
        Array:    [F,    F,    F,    F,    T,    T,    T]
                                          ^ returns 4

    Condition is always True: left=0, right=6 (7 elements)
        Index:     0     1     2     3     4     5     6
        Array:    [T,    T,    T,    T,    T,    T,    T]
                   ^ returns 0

    Condition is never True: left=0, right=6 (7 elements)
        Index:     0     1     2     3     4     5     6     7
        Array:    [F,    F,    F,    F,    F,    F,    F]
                                                             ^ returns 7

    Time: O(log n) * O(condition), Space: O(1)
    """
    pass


# =============================================================================
# Derived Functions
# =============================================================================


def last_true(nums: list[int], condition: Callable[[int], bool]) -> int:
    """
    Find the last (maximum) value where condition is True.

    Assumes: condition is monotonic (True, True, ..., True, False, False, ..., False)
    Returns: last value where condition(value) is True, or left - 1 if never True

    Note that last_true(condition) = first_true(NOT condition) - 1

    Common case: left=0, right=6 (7 elements)
        Index:          0     1     2     3     4     5     6
        condition:     [T,    T,    T,    T,    F,    F,    F]
        NOT condition: [F,    F,    F,    F,    T,    T,    T]
                                                ^ first_true returns 4
                                          ^ returns 3

    Condition is always True: left=0, right=6 (7 elements)
        Index:          0     1     2     3     4     5     6     7
        condition:     [T,    T,    T,    T,    T,    T,    T]
        NOT condition: [F,    F,    F,    F,    F,    F,    F]
                                                                  ^ first_true returns 7
                                                            ^ returns 6

    Condition is never True: left=0, right=6 (7 elements)
        Index:         -1     0     1     2     3     4     5     6
        condition:           [F,    F,    F,    F,    F,    F,    F]
        NOT condition:       [T,    T,    T,    T,    T,    T,    T]
                              ^ first_true returns 0
                        ^ returns -1

    Time: O(log n) * O(condition), Space: O(1)
    """
    pass


def lower_bound(nums: list[int], target: int) -> int:
    """
    First index where nums[i] >= target (bisect_left).

    Time: O(log n), Space: O(1)
    """
    pass


def upper_bound(nums: list[int], target: int) -> int:
    """
    First index where nums[i] > target (bisect_right).

    Time: O(log n), Space: O(1)
    """
    pass


def first_occurrence(nums: list[int], target: int) -> int:
    """
    Index of first occurrence of target, or -1 if not found.

    Time: O(log n), Space: O(1)
    """
    pass


def last_occurrence(nums: list[int], target: int) -> int:
    """
    Index of last occurrence of target, or -1 if not found.

    Time: O(log n), Space: O(1)
    """
    pass


def count_occurrences(nums: list[int], target: int) -> int:
    """
    Count occurrences of target in sorted array.

    Time: O(log n), Space: O(1)
    """
    pass


def count_in_range(nums: list[int], lo: int, hi: int) -> int:
    """
    Count elements in sorted array where lo <= element <= hi.

    Time: O(log n), Space: O(1)
    """
    pass


# =============================================================================
# Other Functions
# =============================================================================


def binary_search_exact_inline(nums: list[int], target: int) -> int:
    """
    Index of target in sorted array, or -1 if not found.
    Inline version (do not use template).

    Time: O(log n), Space: O(1)
    """
    pass


def search_space_first_true(lo: int, hi: int, condition: Callable[[int], bool]) -> int:
    """
    Binary search over a range of values (not array indices).

    Time: O(log(hi - lo)) * O(condition), Space: O(1)
    """
    pass


# =============================================================================
# Python based first_true and last_true
# =============================================================================


def first_true_python(nums: list[int], condition: Callable[[int], bool]) -> int:
    """
    Use Python's bisect functions to find the first value where condition is True.
    """
    pass


# =============================================================================
# LEETCODE PROBLEM REFERENCE
# =============================================================================
"""
Each problem maps to a template. Use the template with the appropriate condition.

BASIC (first_true / last_true):
- LC 69:  Sqrt(x)
- LC 278: First Bad Version
- LC 374: Guess Number Higher or Lower

LOWER/UPPER BOUND:
- LC 34:  First and Last Position of Element
- LC 35:  Search Insert Position
- LC 704: Binary Search
- LC 744: Find Smallest Letter Greater Than Target

ROTATED ARRAY:
- LC 33:  Search in Rotated Sorted Array
- LC 81:  Search in Rotated Sorted Array II (with duplicates)
- LC 153: Find Minimum in Rotated Sorted Array
- LC 154: Find Minimum in Rotated Sorted Array II (with duplicates)

PEAK/VALLEY:
- LC 162:  Find Peak Element
- LC 852:  Peak Index in Mountain Array
- LC 1095: Find in Mountain Array

SEARCH SPACE:
- LC 287: Find the Duplicate Number
- LC 378: Kth Smallest Element in Sorted Matrix
- LC 410: Split Array Largest Sum
- LC 668: Kth Smallest Number in Multiplication Table
- LC 719: Find K-th Smallest Pair Distance

CAPACITY/SPEED MINIMIZATION:
- LC 875:  Koko Eating Bananas
- LC 1011: Capacity to Ship Packages Within D Days
- LC 1283: Find the Smallest Divisor Given a Threshold
- LC 1482: Minimum Number of Days to Make m Bouquets

SPECIAL CASES:
- LC 4:   Median of Two Sorted Arrays
- LC 540: Single Element in Sorted Array
"""


# =============================================================================
# TEST RUNNER
# =============================================================================
if __name__ == "__main__":
    from test import run_all_tests

    run_all_tests(
        first_true_fns=[
            ("first_true", first_true),
            ("first_true_python", first_true_python),
        ],
        last_true_fns=[("last_true", last_true)],
        lower_bound_fns=[("lower_bound", lower_bound)],
        upper_bound_fns=[("upper_bound", upper_bound)],
        first_occurrence_fns=[("first_occurrence", first_occurrence)],
        last_occurrence_fns=[("last_occurrence", last_occurrence)],
        count_occurrences_fns=[("count_occurrences", count_occurrences)],
        count_in_range_fns=[("count_in_range", count_in_range)],
        binary_search_exact_fns=[
            ("binary_search_exact_inline", binary_search_exact_inline)
        ],
    )
