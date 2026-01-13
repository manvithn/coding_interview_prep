"""
Test suite for binary search algorithms.

This module provides a flexible testing framework that accepts lists of
functions to test against expected results.
"""

from collections.abc import Callable
from typing import List


# =============================================================================
# TEST ARRAYS
# =============================================================================

# Sorted arrays for testing
TEST_ARRAYS = {
    # Edge cases: empty and single
    "empty": [],
    "single": [5],
    # Two elements
    "two_distinct": [1, 3],
    "two_same": [2, 2],
    # Three elements - various patterns
    "three_distinct": [1, 2, 3],
    "three_dup_start": [1, 1, 3],
    "three_dup_end": [1, 3, 3],
    "three_all_same": [2, 2, 2],
    # Four elements - various patterns
    "four_distinct": [1, 2, 3, 4],
    "four_dup_start": [1, 1, 3, 4],
    "four_dup_middle": [1, 2, 2, 4],
    "four_dup_end": [1, 2, 4, 4],
    "four_all_same": [3, 3, 3, 3],
    # Five elements
    "five_distinct": [1, 2, 3, 4, 5],
    "five_dup_middle": [1, 2, 2, 2, 3],
    # Larger arrays
    "large_gaps": [1, 10, 100, 1000],
    "negative": [-5, -3, -1, 0, 2, 4],
}


# =============================================================================
# EXPECTED RESULTS
# =============================================================================

FIRST_TRUE_EXPECTED = {
    # (array_name, condition_desc, condition, expected)
    # Uses array indices, condition operates on array values
    # Empty array
    ("empty", ">= 0"): (lambda x: x >= 0, 0),
    # Single element
    ("single", ">= 5"): (lambda x: x >= 5, 0),  # [5] - 5 >= 5 is True at index 0
    ("single", ">= 10"): (lambda x: x >= 10, 1),  # [5] - never True, returns len
    # Two distinct [1, 3]
    ("two_distinct", ">= 1"): (lambda x: x >= 1, 0),  # True at index 0
    ("two_distinct", ">= 2"): (lambda x: x >= 2, 1),  # True at index 1 (value 3)
    ("two_distinct", ">= 3"): (lambda x: x >= 3, 1),  # True at index 1
    ("two_distinct", ">= 5"): (lambda x: x >= 5, 2),  # never True
    # Three distinct [1, 2, 3]
    ("three_distinct", ">= 1"): (lambda x: x >= 1, 0),
    ("three_distinct", ">= 2"): (lambda x: x >= 2, 1),
    ("three_distinct", ">= 3"): (lambda x: x >= 3, 2),
    ("three_distinct", ">= 4"): (lambda x: x >= 4, 3),
    # Four distinct [1, 2, 3, 4]
    ("four_distinct", ">= 3"): (lambda x: x >= 3, 2),
    ("four_distinct", ">= 1"): (lambda x: x >= 1, 0),
    # Negative numbers [-5, -3, -1, 0, 2, 4]
    ("negative", ">= 0"): (lambda x: x >= 0, 3),
    ("negative", ">= -3"): (lambda x: x >= -3, 1),
    ("negative", ">= 5"): (lambda x: x >= 5, 6),
}

LAST_TRUE_EXPECTED = {
    # (array_name, condition_desc): (condition, expected)
    # Uses array indices, condition operates on array values
    # Empty array
    ("empty", "<= 10"): (lambda x: x <= 10, -1),
    # Single element [5]
    ("single", "<= 5"): (lambda x: x <= 5, 0),  # 5 <= 5 is True at index 0
    ("single", "<= 4"): (lambda x: x <= 4, -1),  # never True
    # Two distinct [1, 3]
    ("two_distinct", "<= 3"): (lambda x: x <= 3, 1),  # True at index 1
    ("two_distinct", "<= 2"): (lambda x: x <= 2, 0),  # True at index 0 (value 1)
    ("two_distinct", "<= 1"): (lambda x: x <= 1, 0),  # True at index 0
    ("two_distinct", "<= 0"): (lambda x: x <= 0, -1),  # never True
    # Three distinct [1, 2, 3]
    ("three_distinct", "<= 3"): (lambda x: x <= 3, 2),
    ("three_distinct", "<= 2"): (lambda x: x <= 2, 1),
    ("three_distinct", "<= 1"): (lambda x: x <= 1, 0),
    ("three_distinct", "<= 0"): (lambda x: x <= 0, -1),
    # Four distinct [1, 2, 3, 4]
    ("four_distinct", "<= 2"): (lambda x: x <= 2, 1),
    ("four_distinct", "<= 4"): (lambda x: x <= 4, 3),
    # Negative numbers [-5, -3, -1, 0, 2, 4]
    ("negative", "<= 0"): (lambda x: x <= 0, 3),
    ("negative", "<= -2"): (lambda x: x <= -2, 1),
    ("negative", "<= -6"): (lambda x: x <= -6, -1),
}

LOWER_BOUND_EXPECTED = {
    # (array_name, target): expected_index
    # Empty array
    ("empty", 5): 0,
    # Single element
    ("single", 3): 0,  # target < element
    ("single", 5): 0,  # target == element
    ("single", 7): 1,  # target > element
    # Two elements - distinct
    ("two_distinct", 0): 0,  # before all
    ("two_distinct", 1): 0,  # first element
    ("two_distinct", 2): 1,  # between
    ("two_distinct", 3): 1,  # last element
    ("two_distinct", 5): 2,  # after all
    # Two elements - same
    ("two_same", 1): 0,  # before all
    ("two_same", 2): 0,  # equal to elements
    ("two_same", 3): 2,  # after all
    # Three elements - distinct
    ("three_distinct", 0): 0,
    ("three_distinct", 1): 0,
    ("three_distinct", 2): 1,
    ("three_distinct", 3): 2,
    ("three_distinct", 4): 3,
    # Three elements - duplicates at start
    ("three_dup_start", 1): 0,  # first occurrence of dup
    ("three_dup_start", 2): 2,  # between
    ("three_dup_start", 3): 2,
    # Three elements - duplicates at end
    ("three_dup_end", 1): 0,
    ("three_dup_end", 2): 1,
    ("three_dup_end", 3): 1,  # first occurrence of dup
    # Three elements - all same
    ("three_all_same", 1): 0,
    ("three_all_same", 2): 0,
    ("three_all_same", 3): 3,
    # Four elements - distinct
    ("four_distinct", 1): 0,
    ("four_distinct", 2): 1,
    ("four_distinct", 3): 2,
    ("four_distinct", 4): 3,
    ("four_distinct", 5): 4,
    # Four elements - duplicates in middle
    ("four_dup_middle", 2): 1,  # first of duplicates
    ("four_dup_middle", 3): 3,
    # Large gaps
    ("large_gaps", 1): 0,
    ("large_gaps", 5): 1,
    ("large_gaps", 10): 1,
    ("large_gaps", 50): 2,
    ("large_gaps", 100): 2,
    ("large_gaps", 500): 3,
    # Negative numbers
    ("negative", -6): 0,
    ("negative", -5): 0,
    ("negative", -4): 1,
    ("negative", 0): 3,
    ("negative", 5): 6,
}

UPPER_BOUND_EXPECTED = {
    # (array_name, target): expected_index
    # Empty array
    ("empty", 5): 0,
    # Single element
    ("single", 3): 0,  # target < element
    ("single", 5): 1,  # target == element
    ("single", 7): 1,  # target > element
    # Two elements - distinct
    ("two_distinct", 0): 0,
    ("two_distinct", 1): 1,  # after first
    ("two_distinct", 2): 1,
    ("two_distinct", 3): 2,  # after last
    ("two_distinct", 5): 2,
    # Two elements - same
    ("two_same", 1): 0,
    ("two_same", 2): 2,  # after all dups
    ("two_same", 3): 2,
    # Three elements - distinct
    ("three_distinct", 0): 0,
    ("three_distinct", 1): 1,
    ("three_distinct", 2): 2,
    ("three_distinct", 3): 3,
    ("three_distinct", 4): 3,
    # Three elements - duplicates at start
    ("three_dup_start", 1): 2,  # after all dups
    ("three_dup_start", 2): 2,
    ("three_dup_start", 3): 3,
    # Three elements - duplicates at end
    ("three_dup_end", 1): 1,
    ("three_dup_end", 2): 1,
    ("three_dup_end", 3): 3,  # after all dups
    # Three elements - all same
    ("three_all_same", 1): 0,
    ("three_all_same", 2): 3,
    ("three_all_same", 3): 3,
    # Four elements - distinct
    ("four_distinct", 1): 1,
    ("four_distinct", 2): 2,
    ("four_distinct", 3): 3,
    ("four_distinct", 4): 4,
    ("four_distinct", 5): 4,
    # Four elements - duplicates in middle
    ("four_dup_middle", 2): 3,  # after all dups
    ("four_dup_middle", 3): 3,
    # Negative numbers
    ("negative", -5): 1,
    ("negative", 0): 4,
    ("negative", 4): 6,
}

FIRST_OCCURRENCE_EXPECTED = {
    # (array_name, target): expected_index (-1 if not found)
    ("empty", 5): -1,
    ("single", 5): 0,
    ("single", 3): -1,
    # Two same elements
    ("two_same", 2): 0,
    ("two_same", 3): -1,
    # Three elements with dups
    ("three_dup_start", 1): 0,  # first of 2 dups
    ("three_dup_start", 3): 2,
    ("three_dup_end", 3): 1,  # first of 2 dups
    ("three_dup_end", 1): 0,
    ("three_all_same", 2): 0,
    ("three_all_same", 3): -1,
    # Four elements with dups
    ("four_dup_start", 1): 0,
    ("four_dup_middle", 2): 1,  # first of 2 dups
    ("four_dup_end", 4): 2,  # first of 2 dups
    ("four_all_same", 3): 0,
    # Five elements
    ("five_dup_middle", 2): 1,  # first of 3 dups
    ("five_dup_middle", 1): 0,
    ("five_dup_middle", 3): 4,
}

LAST_OCCURRENCE_EXPECTED = {
    # (array_name, target): expected_index (-1 if not found)
    ("empty", 5): -1,
    ("single", 5): 0,
    ("single", 3): -1,
    # Two same elements
    ("two_same", 2): 1,
    ("two_same", 3): -1,
    # Three elements with dups
    ("three_dup_start", 1): 1,  # last of 2 dups
    ("three_dup_start", 3): 2,
    ("three_dup_end", 3): 2,  # last of 2 dups
    ("three_dup_end", 1): 0,
    ("three_all_same", 2): 2,
    ("three_all_same", 3): -1,
    # Four elements with dups
    ("four_dup_start", 1): 1,
    ("four_dup_middle", 2): 2,  # last of 2 dups
    ("four_dup_end", 4): 3,  # last of 2 dups
    ("four_all_same", 3): 3,
    # Five elements
    ("five_dup_middle", 2): 3,  # last of 3 dups
    ("five_dup_middle", 1): 0,
    ("five_dup_middle", 3): 4,
}

COUNT_OCCURRENCES_EXPECTED = {
    # (array_name, target): expected_count
    ("empty", 5): 0,
    ("single", 5): 1,
    ("single", 3): 0,
    # Two same
    ("two_same", 2): 2,
    ("two_same", 3): 0,
    # Three elements
    ("three_distinct", 2): 1,
    ("three_dup_start", 1): 2,
    ("three_dup_end", 3): 2,
    ("three_all_same", 2): 3,
    # Four elements
    ("four_dup_middle", 2): 2,
    ("four_all_same", 3): 4,
    # Five elements
    ("five_dup_middle", 2): 3,
    ("five_dup_middle", 1): 1,
}

COUNT_IN_RANGE_EXPECTED = {
    # (array_name, lo, hi): expected_count
    ("empty", 1, 5): 0,
    ("single", 1, 10): 1,
    ("single", 6, 10): 0,
    ("single", 5, 5): 1,
    # Two elements
    ("two_distinct", 1, 3): 2,
    ("two_distinct", 1, 2): 1,
    ("two_distinct", 2, 2): 0,
    ("two_distinct", 0, 5): 2,
    ("two_same", 2, 2): 2,
    # Three elements
    ("three_distinct", 1, 3): 3,
    ("three_distinct", 2, 2): 1,
    ("three_dup_start", 1, 1): 2,
    ("three_dup_end", 3, 3): 2,
    # Four elements
    ("four_distinct", 2, 3): 2,
    ("four_dup_middle", 1, 4): 4,
    ("four_dup_middle", 2, 2): 2,
    # Negative numbers
    ("negative", -5, 0): 4,
    ("negative", -3, 2): 4,
    ("negative", 0, 4): 3,
    ("negative", -10, 10): 6,
}

BINARY_SEARCH_EXACT_EXPECTED = {
    # (array_name, target): expected_index (-1 if not found)
    # Empty array
    ("empty", 5): -1,
    # Single element
    ("single", 5): 0,
    ("single", 3): -1,
    ("single", 7): -1,
    # Two elements - distinct
    ("two_distinct", 1): 0,  # first
    ("two_distinct", 3): 1,  # last
    ("two_distinct", 2): -1,  # not found (between)
    ("two_distinct", 0): -1,  # not found (before)
    ("two_distinct", 5): -1,  # not found (after)
    # Three elements - distinct
    ("three_distinct", 1): 0,
    ("three_distinct", 2): 1,
    ("three_distinct", 3): 2,
    ("three_distinct", 0): -1,
    ("three_distinct", 4): -1,
    # Four elements - distinct
    ("four_distinct", 1): 0,
    ("four_distinct", 2): 1,
    ("four_distinct", 3): 2,
    ("four_distinct", 4): 3,
    ("four_distinct", 0): -1,
    ("four_distinct", 5): -1,
    # Large gaps
    ("large_gaps", 1): 0,
    ("large_gaps", 10): 1,
    ("large_gaps", 100): 2,
    ("large_gaps", 1000): 3,
    ("large_gaps", 50): -1,
    # Negative numbers
    ("negative", -5): 0,
    ("negative", 0): 3,
    ("negative", 4): 5,
    ("negative", -4): -1,
}


# =============================================================================
# TEST RUNNER FUNCTIONS
# =============================================================================


def run_first_true_tests(
    functions: list[tuple[str, Callable]],
) -> tuple[int, int]:
    """
    Run first_true tests for multiple implementations.

    Args:
        functions: List of (fn_name, fn) tuples

    Returns:
        Tuple of (passed_count, failed_count)
    """
    print("=" * 60)
    print("SECTION 1: FIRST_TRUE")
    print(f"Testing {len(functions)} implementation(s)")
    print("=" * 60)

    passed = 0
    failed = 0

    for (array_name, cond_desc), (condition, expected) in FIRST_TRUE_EXPECTED.items():
        nums = TEST_ARRAYS[array_name]
        print(f"\n  {array_name}, condition: {cond_desc}:")
        print(f"    Array: {nums}")
        print(f"    Expected: {expected}")

        for fn_name, fn in functions:
            result = fn(nums, condition)
            match = result == expected
            status = "✓ PASS" if match else "✗ FAIL"

            if match:
                passed += 1
            else:
                failed += 1

            print(f"    {status} {fn_name}: {result}")

    print("\n" + "=" * 60)
    print(f"SECTION 1 SUMMARY: {passed}/{passed + failed} passed")
    print("=" * 60)

    return passed, failed


def run_last_true_tests(
    functions: list[tuple[str, Callable]],
) -> tuple[int, int]:
    """
    Run last_true tests for multiple implementations.

    Args:
        functions: List of (fn_name, fn) tuples

    Returns:
        Tuple of (passed_count, failed_count)
    """
    print("\n" + "=" * 60)
    print("SECTION 2: LAST_TRUE")
    print(f"Testing {len(functions)} implementation(s)")
    print("=" * 60)

    passed = 0
    failed = 0

    for (array_name, cond_desc), (condition, expected) in LAST_TRUE_EXPECTED.items():
        nums = TEST_ARRAYS[array_name]
        print(f"\n  {array_name}, condition: {cond_desc}:")
        print(f"    Array: {nums}")
        print(f"    Expected: {expected}")

        for fn_name, fn in functions:
            result = fn(nums, condition)
            match = result == expected
            status = "✓ PASS" if match else "✗ FAIL"

            if match:
                passed += 1
            else:
                failed += 1

            print(f"    {status} {fn_name}: {result}")

    print("\n" + "=" * 60)
    print(f"SECTION 2 SUMMARY: {passed}/{passed + failed} passed")
    print("=" * 60)

    return passed, failed


def run_lower_bound_tests(
    functions: list[tuple[str, Callable]],
) -> tuple[int, int]:
    """
    Run lower_bound tests for multiple implementations.

    Args:
        functions: List of (fn_name, fn) tuples

    Returns:
        Tuple of (passed_count, failed_count)
    """
    print("\n" + "=" * 60)
    print("SECTION 3: LOWER_BOUND")
    print(f"Testing {len(functions)} implementation(s)")
    print("=" * 60)

    passed = 0
    failed = 0

    for (array_name, target), expected in LOWER_BOUND_EXPECTED.items():
        nums = TEST_ARRAYS[array_name]
        print(f"\n  {array_name}, target={target}:")
        print(f"    Array: {nums}")
        print(f"    Expected: {expected}")

        for fn_name, fn in functions:
            result = fn(nums, target)
            match = result == expected
            status = "✓ PASS" if match else "✗ FAIL"

            if match:
                passed += 1
            else:
                failed += 1

            print(f"    {status} {fn_name}: {result}")

    print("\n" + "=" * 60)
    print(f"SECTION 3 SUMMARY: {passed}/{passed + failed} passed")
    print("=" * 60)

    return passed, failed


def run_upper_bound_tests(
    functions: list[tuple[str, Callable]],
) -> tuple[int, int]:
    """
    Run upper_bound tests for multiple implementations.

    Args:
        functions: List of (fn_name, fn) tuples

    Returns:
        Tuple of (passed_count, failed_count)
    """
    print("\n" + "=" * 60)
    print("SECTION 4: UPPER_BOUND")
    print(f"Testing {len(functions)} implementation(s)")
    print("=" * 60)

    passed = 0
    failed = 0

    for (array_name, target), expected in UPPER_BOUND_EXPECTED.items():
        nums = TEST_ARRAYS[array_name]
        print(f"\n  {array_name}, target={target}:")
        print(f"    Array: {nums}")
        print(f"    Expected: {expected}")

        for fn_name, fn in functions:
            result = fn(nums, target)
            match = result == expected
            status = "✓ PASS" if match else "✗ FAIL"

            if match:
                passed += 1
            else:
                failed += 1

            print(f"    {status} {fn_name}: {result}")

    print("\n" + "=" * 60)
    print(f"SECTION 4 SUMMARY: {passed}/{passed + failed} passed")
    print("=" * 60)

    return passed, failed


def run_first_occurrence_tests(
    functions: list[tuple[str, Callable]],
) -> tuple[int, int]:
    """
    Run first_occurrence tests for multiple implementations.

    Args:
        functions: List of (fn_name, fn) tuples

    Returns:
        Tuple of (passed_count, failed_count)
    """
    print("\n" + "=" * 60)
    print("SECTION 5: FIRST_OCCURRENCE")
    print(f"Testing {len(functions)} implementation(s)")
    print("=" * 60)

    passed = 0
    failed = 0

    for (array_name, target), expected in FIRST_OCCURRENCE_EXPECTED.items():
        nums = TEST_ARRAYS[array_name]
        print(f"\n  {array_name}, target={target}:")
        print(f"    Array: {nums}")
        print(f"    Expected: {expected}")

        for fn_name, fn in functions:
            result = fn(nums, target)
            match = result == expected
            status = "✓ PASS" if match else "✗ FAIL"

            if match:
                passed += 1
            else:
                failed += 1

            print(f"    {status} {fn_name}: {result}")

    print("\n" + "=" * 60)
    print(f"SECTION 5 SUMMARY: {passed}/{passed + failed} passed")
    print("=" * 60)

    return passed, failed


def run_last_occurrence_tests(
    functions: list[tuple[str, Callable]],
) -> tuple[int, int]:
    """
    Run last_occurrence tests for multiple implementations.

    Args:
        functions: List of (fn_name, fn) tuples

    Returns:
        Tuple of (passed_count, failed_count)
    """
    print("\n" + "=" * 60)
    print("SECTION 6: LAST_OCCURRENCE")
    print(f"Testing {len(functions)} implementation(s)")
    print("=" * 60)

    passed = 0
    failed = 0

    for (array_name, target), expected in LAST_OCCURRENCE_EXPECTED.items():
        nums = TEST_ARRAYS[array_name]
        print(f"\n  {array_name}, target={target}:")
        print(f"    Array: {nums}")
        print(f"    Expected: {expected}")

        for fn_name, fn in functions:
            result = fn(nums, target)
            match = result == expected
            status = "✓ PASS" if match else "✗ FAIL"

            if match:
                passed += 1
            else:
                failed += 1

            print(f"    {status} {fn_name}: {result}")

    print("\n" + "=" * 60)
    print(f"SECTION 6 SUMMARY: {passed}/{passed + failed} passed")
    print("=" * 60)

    return passed, failed


def run_count_occurrences_tests(
    functions: list[tuple[str, Callable]],
) -> tuple[int, int]:
    """
    Run count_occurrences tests for multiple implementations.

    Args:
        functions: List of (fn_name, fn) tuples

    Returns:
        Tuple of (passed_count, failed_count)
    """
    print("\n" + "=" * 60)
    print("SECTION 7: COUNT_OCCURRENCES")
    print(f"Testing {len(functions)} implementation(s)")
    print("=" * 60)

    passed = 0
    failed = 0

    for (array_name, target), expected in COUNT_OCCURRENCES_EXPECTED.items():
        nums = TEST_ARRAYS[array_name]
        print(f"\n  {array_name}, target={target}:")
        print(f"    Array: {nums}")
        print(f"    Expected: {expected}")

        for fn_name, fn in functions:
            result = fn(nums, target)
            match = result == expected
            status = "✓ PASS" if match else "✗ FAIL"

            if match:
                passed += 1
            else:
                failed += 1

            print(f"    {status} {fn_name}: {result}")

    print("\n" + "=" * 60)
    print(f"SECTION 7 SUMMARY: {passed}/{passed + failed} passed")
    print("=" * 60)

    return passed, failed


def run_count_in_range_tests(
    functions: list[tuple[str, Callable]],
) -> tuple[int, int]:
    """
    Run count_in_range tests for multiple implementations.

    Args:
        functions: List of (fn_name, fn) tuples

    Returns:
        Tuple of (passed_count, failed_count)
    """
    print("\n" + "=" * 60)
    print("SECTION 8: COUNT_IN_RANGE")
    print(f"Testing {len(functions)} implementation(s)")
    print("=" * 60)

    passed = 0
    failed = 0

    for (array_name, lo, hi), expected in COUNT_IN_RANGE_EXPECTED.items():
        nums = TEST_ARRAYS[array_name]
        print(f"\n  {array_name}, range=[{lo}, {hi}]:")
        print(f"    Array: {nums}")
        print(f"    Expected: {expected}")

        for fn_name, fn in functions:
            result = fn(nums, lo, hi)
            match = result == expected
            status = "✓ PASS" if match else "✗ FAIL"

            if match:
                passed += 1
            else:
                failed += 1

            print(f"    {status} {fn_name}: {result}")

    print("\n" + "=" * 60)
    print(f"SECTION 8 SUMMARY: {passed}/{passed + failed} passed")
    print("=" * 60)

    return passed, failed


def run_binary_search_exact_tests(
    functions: list[tuple[str, Callable]],
) -> tuple[int, int]:
    """
    Run binary_search_exact tests for multiple implementations.

    Args:
        functions: List of (fn_name, fn) tuples

    Returns:
        Tuple of (passed_count, failed_count)
    """
    print("\n" + "=" * 60)
    print("SECTION 9: BINARY_SEARCH_EXACT")
    print(f"Testing {len(functions)} implementation(s)")
    print("=" * 60)

    passed = 0
    failed = 0

    for (array_name, target), expected in BINARY_SEARCH_EXACT_EXPECTED.items():
        nums = TEST_ARRAYS[array_name]
        print(f"\n  {array_name}, target={target}:")
        print(f"    Array: {nums}")
        print(f"    Expected: {expected}")

        for fn_name, fn in functions:
            result = fn(nums, target)
            match = result == expected
            status = "✓ PASS" if match else "✗ FAIL"

            if match:
                passed += 1
            else:
                failed += 1

            print(f"    {status} {fn_name}: {result}")

    print("\n" + "=" * 60)
    print(f"SECTION 9 SUMMARY: {passed}/{passed + failed} passed")
    print("=" * 60)

    return passed, failed


def print_overall_summary(results: list[tuple[str, int, int]]) -> None:
    """
    Print the overall test summary.

    Args:
        results: List of (section_name, passed, failed) tuples
    """
    print("\n" + "=" * 60)
    print("OVERALL TEST SUMMARY")
    print("=" * 60)

    total_passed = 0
    total_failed = 0

    for section_name, passed, failed in results:
        total_passed += passed
        total_failed += failed
        print(f"  {section_name}: {passed}/{passed + failed} passed")

    print("-" * 40)
    print(f"  Total: {total_passed}/{total_passed + total_failed} passed")

    if total_failed == 0:
        print("\n✓ ALL TESTS PASSED!")
    else:
        print(f"\n✗ {total_failed} test(s) failed!")


def run_all_tests(
    first_true_fns: list[tuple[str, Callable]] = None,
    last_true_fns: list[tuple[str, Callable]] = None,
    lower_bound_fns: list[tuple[str, Callable]] = None,
    upper_bound_fns: list[tuple[str, Callable]] = None,
    first_occurrence_fns: list[tuple[str, Callable]] = None,
    last_occurrence_fns: list[tuple[str, Callable]] = None,
    count_occurrences_fns: list[tuple[str, Callable]] = None,
    count_in_range_fns: list[tuple[str, Callable]] = None,
    binary_search_exact_fns: list[tuple[str, Callable]] = None,
) -> None:
    """
    Run all binary search tests and print overall summary.

    Args:
        Each argument is a list of (fn_name, fn) tuples for that test section.
        Pass None to skip a section.
    """
    results = []

    if first_true_fns:
        p, f = run_first_true_tests(first_true_fns)
        results.append(("first_true", p, f))

    if last_true_fns:
        p, f = run_last_true_tests(last_true_fns)
        results.append(("last_true", p, f))

    if lower_bound_fns:
        p, f = run_lower_bound_tests(lower_bound_fns)
        results.append(("lower_bound", p, f))

    if upper_bound_fns:
        p, f = run_upper_bound_tests(upper_bound_fns)
        results.append(("upper_bound", p, f))

    if first_occurrence_fns:
        p, f = run_first_occurrence_tests(first_occurrence_fns)
        results.append(("first_occurrence", p, f))

    if last_occurrence_fns:
        p, f = run_last_occurrence_tests(last_occurrence_fns)
        results.append(("last_occurrence", p, f))

    if count_occurrences_fns:
        p, f = run_count_occurrences_tests(count_occurrences_fns)
        results.append(("count_occurrences", p, f))

    if count_in_range_fns:
        p, f = run_count_in_range_tests(count_in_range_fns)
        results.append(("count_in_range", p, f))

    if binary_search_exact_fns:
        p, f = run_binary_search_exact_tests(binary_search_exact_fns)
        results.append(("binary_search_exact", p, f))

    if results:
        print_overall_summary(results)
    else:
        print("No test functions provided.")
