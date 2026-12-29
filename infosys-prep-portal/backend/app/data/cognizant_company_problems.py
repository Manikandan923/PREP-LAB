"""Original Cognizant-style coding practice; not actual or proprietary exam content."""
from __future__ import annotations

from typing import Any


_OPERATIONS = [
    {
        "name": "Net Batch Total",
        "topic": "arrays",
        "pattern": "Array Aggregation",
        "statement": "Given n signed batch adjustments, print their total.",
        "expression": "sum(values)",
        "reference": lambda a: str(sum(a)),
        "complexity": "O(n) time and O(n) input storage.",
    },
    {
        "name": "Combined Factor",
        "topic": "arrays",
        "pattern": "Array Aggregation",
        "statement": "Given n signed integer factors, print their product.",
        "expression": "__import__('math').prod(values)",
        "reference": lambda a: str(__import__("math").prod(a)),
        "complexity": "O(n) time and O(n) input storage.",
    },
    {
        "name": "Positive Entry Count",
        "topic": "arrays",
        "pattern": "Linear Scan",
        "statement": "Count the entries whose value is strictly greater than zero.",
        "expression": "sum(value > 0 for value in values)",
        "reference": lambda a: str(sum(x > 0 for x in a)),
        "complexity": "O(n) time and O(n) input storage.",
    },
    {
        "name": "Negative Entry Count",
        "topic": "arrays",
        "pattern": "Linear Scan",
        "statement": "Count the entries whose value is strictly less than zero.",
        "expression": "sum(value < 0 for value in values)",
        "reference": lambda a: str(sum(x < 0 for x in a)),
        "complexity": "O(n) time and O(n) input storage.",
    },
    {
        "name": "Zero Marker Count",
        "topic": "arrays",
        "pattern": "Linear Scan",
        "statement": "Count how many entries are exactly zero.",
        "expression": "values.count(0)",
        "reference": lambda a: str(a.count(0)),
        "complexity": "O(n) time and O(n) input storage.",
    },
    {
        "name": "Value Spread",
        "topic": "arrays",
        "pattern": "Min-Max Scan",
        "statement": "Print the difference between the largest and smallest entries.",
        "expression": "max(values) - min(values)",
        "reference": lambda a: str(max(a) - min(a)),
        "complexity": "O(n) time and O(n) input storage.",
    },
    {
        "name": "Even Entry Count",
        "topic": "number-theory",
        "pattern": "Parity Scan",
        "statement": "Count the entries divisible by two.",
        "expression": "sum(value % 2 == 0 for value in values)",
        "reference": lambda a: str(sum(x % 2 == 0 for x in a)),
        "complexity": "O(n) time and O(n) input storage.",
    },
    {
        "name": "Odd Entry Count",
        "topic": "number-theory",
        "pattern": "Parity Scan",
        "statement": "Count the entries not divisible by two.",
        "expression": "sum(value % 2 != 0 for value in values)",
        "reference": lambda a: str(sum(x % 2 != 0 for x in a)),
        "complexity": "O(n) time and O(n) input storage.",
    },
    {
        "name": "First Maximum Position",
        "topic": "arrays",
        "pattern": "Linear Scan",
        "statement": "Print the 1-based position of the first occurrence of the maximum value.",
        "expression": "values.index(max(values)) + 1",
        "reference": lambda a: str(a.index(max(a)) + 1),
        "complexity": "O(n) time and O(n) input storage.",
    },
    {
        "name": "First Minimum Position",
        "topic": "arrays",
        "pattern": "Linear Scan",
        "statement": "Print the 1-based position of the first occurrence of the minimum value.",
        "expression": "values.index(min(values)) + 1",
        "reference": lambda a: str(a.index(min(a)) + 1),
        "complexity": "O(n) time and O(n) input storage.",
    },
    {
        "name": "Runner-Up Value",
        "topic": "sorting",
        "pattern": "Distinct Selection",
        "statement": "Print the second-largest distinct value, or NONE if fewer than two distinct values exist.",
        "expression": "(sorted(set(values))[-2] if len(set(values)) > 1 else 'NONE')",
        "reference": lambda a: str(sorted(set(a))[-2]) if len(set(a)) > 1 else "NONE",
        "complexity": "O(n log n) time and O(n) extra space.",
    },
    {
        "name": "Nearest-To-Zero Position",
        "topic": "arrays",
        "pattern": "Stable Selection",
        "statement": "Print the 1-based position of the value with the smallest absolute magnitude; ties go to the earliest position.",
        "expression": "min(range(len(values)), key=lambda i: abs(values[i])) + 1",
        "reference": lambda a: str(min(range(len(a)), key=lambda i: abs(a[i])) + 1),
        "complexity": "O(n) time and O(n) input storage.",
    },
    {
        "name": "Adjacent Rise Count",
        "topic": "arrays",
        "pattern": "Adjacent Comparison",
        "statement": "Count adjacent pairs in which the right value is strictly larger than the left value.",
        "expression": "sum(values[i] < values[i + 1] for i in range(len(values) - 1))",
        "reference": lambda a: str(sum(a[i] < a[i + 1] for i in range(len(a) - 1))),
        "complexity": "O(n) time and O(n) input storage.",
    },
    {
        "name": "Longest Constant Streak",
        "topic": "arrays",
        "pattern": "Run-Length Scan",
        "statement": "Find the length of the longest contiguous run containing one repeated value.",
        "expression": "longest_run(values)",
        "reference": lambda a: str(_longest_run(a)),
        "complexity": "O(n) time and O(1) extra space.",
    },
    {
        "name": "Alternating Checksum",
        "topic": "arrays",
        "pattern": "Indexed Aggregation",
        "statement": "Add values at even 0-based indices and subtract values at odd 0-based indices.",
        "expression": "sum(value if i % 2 == 0 else -value for i, value in enumerate(values))",
        "reference": lambda a: str(sum(x if i % 2 == 0 else -x for i, x in enumerate(a))),
        "complexity": "O(n) time and O(n) input storage.",
    },
    {
        "name": "Running Totals",
        "topic": "prefix-sums",
        "pattern": "Prefix Sum",
        "statement": "Print the cumulative sum after each entry, in the original order.",
        "expression": "' '.join(map(str, prefix_sums(values)))",
        "reference": lambda a: " ".join(map(str, _prefix_sums(a))),
        "complexity": "O(n) time and O(n) output space.",
    },
    {
        "name": "Remaining Suffix Totals",
        "topic": "prefix-sums",
        "pattern": "Suffix Sum",
        "statement": "For each position, print the sum of that value and every value after it.",
        "expression": "' '.join(map(str, suffix_sums(values)))",
        "reference": lambda a: " ".join(map(str, _suffix_sums(a))),
        "complexity": "O(n) time and O(n) output space.",
    },
    {
        "name": "Reverse Dispatch Order",
        "topic": "arrays",
        "pattern": "Array Reversal",
        "statement": "Print all entries in reverse order, separated by spaces.",
        "expression": "' '.join(map(str, values[::-1]))",
        "reference": lambda a: " ".join(map(str, a[::-1])),
        "complexity": "O(n) time and O(n) output space.",
    },
    {
        "name": "Ascending Report",
        "topic": "sorting",
        "pattern": "Comparison Sorting",
        "statement": "Print all entries in nondecreasing order, preserving duplicates.",
        "expression": "' '.join(map(str, sorted(values)))",
        "reference": lambda a: " ".join(map(str, sorted(a))),
        "complexity": "O(n log n) time and O(n) extra space.",
    },
    {
        "name": "Distinct Ascending Report",
        "topic": "sorting",
        "pattern": "Deduplication and Sorting",
        "statement": "Print each distinct value once, in increasing order.",
        "expression": "' '.join(map(str, sorted(set(values))))",
        "reference": lambda a: " ".join(map(str, sorted(set(a)))),
        "complexity": "O(n log n) time and O(n) extra space.",
    },
    {
        "name": "Distinct Value Count",
        "topic": "hashing",
        "pattern": "Hash Set",
        "statement": "Print the number of different values in the sequence.",
        "expression": "len(set(values))",
        "reference": lambda a: str(len(set(a))),
        "complexity": "O(n) expected time and O(n) extra space.",
    },
    {
        "name": "Largest Neighbor Gap",
        "topic": "arrays",
        "pattern": "Adjacent Comparison",
        "statement": "Print the largest absolute difference between neighboring entries; for a single entry print zero.",
        "expression": "max((abs(values[i] - values[i + 1]) for i in range(len(values) - 1)), default=0)",
        "reference": lambda a: str(max((abs(a[i] - a[i + 1]) for i in range(len(a) - 1)), default=0)),
        "complexity": "O(n) time and O(n) input storage.",
    },
    {
        "name": "Greatest Common Divisor",
        "topic": "number-theory",
        "pattern": "Euclidean Algorithm",
        "statement": "Print the nonnegative greatest common divisor of all sequence values.",
        "expression": "math.gcd(*values)",
        "reference": lambda a: str(__import__("math").gcd(*a)),
        "complexity": "O(n log V) time, where V is the largest absolute value.",
    },
    {
        "name": "Mirror Sequence Check",
        "topic": "arrays",
        "pattern": "Two-Pointer Comparison",
        "statement": "Print YES if the sequence reads identically from both ends, otherwise print NO.",
        "expression": "('YES' if values == values[::-1] else 'NO')",
        "reference": lambda a: "YES" if a == a[::-1] else "NO",
        "complexity": "O(n) time and O(n) input storage.",
    },
    {
        "name": "Best Contiguous Gain",
        "topic": "dynamic-programming",
        "pattern": "Kadane's Algorithm",
        "statement": "Print the maximum sum of any non-empty contiguous segment.",
        "expression": "max_subarray(values)",
        "reference": lambda a: str(_max_subarray(a)),
        "complexity": "O(n) time and O(1) extra space.",
    },
]

_EVALUATION_CODE = """
import math
import sys

def longest_run(values):
    best = current = 1
    for i in range(1, len(values)):
        current = current + 1 if values[i] == values[i - 1] else 1
        best = max(best, current)
    return best

def prefix_sums(values):
    result = []
    total = 0
    for value in values:
        total += value
        result.append(total)
    return result

def suffix_sums(values):
    result = [0] * len(values)
    total = 0
    for i in range(len(values) - 1, -1, -1):
        total += values[i]
        result[i] = total
    return result

def max_subarray(values):
    best = current = values[0]
    for value in values[1:]:
        current = max(value, current + value)
        best = max(best, current)
    return best

def solve():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    values = data[1:1 + n]
    print(EXPRESSION)

if __name__ == '__main__':
    solve()
"""

_LEVELS = [
    ("easy", "se", "Foundation", 1000, "", "Use the supplied values directly."),
    (
        "medium",
        "dse",
        "Service Operations",
        100000,
        "values = [value for i, value in enumerate(values) if i == 0 or value != values[i - 1]]\n",
        "First collapse each maximal run of adjacent equal readings to one reading, then apply the requested operation.",
    ),
    (
        "hard",
        "dse",
        "High-Volume",
        200000,
        "values = [value if i % 2 == 0 else 2 * value for i, value in enumerate(values)]\n",
        "Before applying the requested operation, double the values at odd 0-based positions; leave even-position values unchanged.",
    ),
    (
        "advanced",
        "sp",
        "Expert Analytics",
        200000,
        "values = [value + i for i, value in enumerate(values)]\n",
        "Normalize each reading by adding its 0-based position, then apply the requested operation.",
    ),
]
_TEST_ARRAYS = [
    [3, -1, 4, 4, 0],
    [5, 5, 5, 5, 5],
    [-8, -3, -9],
]


def _longest_run(values: list[int]) -> int:
    best = current = 1
    for i in range(1, len(values)):
        current = current + 1 if values[i] == values[i - 1] else 1
        best = max(best, current)
    return best


def _prefix_sums(values: list[int]) -> list[int]:
    result: list[int] = []
    total = 0
    for value in values:
        total += value
        result.append(total)
    return result


def _suffix_sums(values: list[int]) -> list[int]:
    result = [0] * len(values)
    total = 0
    for i in range(len(values) - 1, -1, -1):
        total += values[i]
        result[i] = total
    return result


def _max_subarray(values: list[int]) -> int:
    best = current = values[0]
    for value in values[1:]:
        current = max(value, current + value)
        best = max(best, current)
    return best


def _make_record(
    operation: dict[str, Any],
    difficulty: str,
    track: str,
    context: str,
    max_n: int,
    transform_code: str,
    transform_statement: str,
) -> dict[str, Any]:
    title = f"{context} {operation['name']}"
    slug_part = title.lower().replace(" ", "-")
    statement = (
        f"In a Cognizant {context.lower()} workflow, a batch is represented by an integer sequence. "
        f"{transform_statement} {operation['statement']}"
    )
    solution = _EVALUATION_CODE.replace(
        "    print(EXPRESSION)",
        f"{''.join('    ' + line if line.strip() else line for line in transform_code.splitlines(keepends=True))}"
        f"    print({operation['expression']})",
    ).lstrip()
    tests = []
    for index, values in enumerate(_TEST_ARRAYS):
        raw_input = f"{len(values)}\n{' '.join(map(str, values))}"
        if difficulty == "medium":
            effective_values = [value for i, value in enumerate(values) if i == 0 or value != values[i - 1]]
        elif difficulty == "hard":
            effective_values = [value if i % 2 == 0 else 2 * value for i, value in enumerate(values)]
        elif difficulty == "advanced":
            effective_values = [value + i for i, value in enumerate(values)]
        else:
            effective_values = values
        expected = operation["reference"](effective_values)
        tests.append((raw_input, expected, index == 2))
    return {
        "company": "cognizant",
        "category": "programming-fundamentals" if difficulty == "easy" and operation["topic"] in {"arrays", "number-theory"} else "coding",
        "track": track,
        "slug": f"company-cognizant-{slug_part}",
        "title": title,
        "topic": operation["topic"],
        "difficulty": difficulty,
        "pattern": operation["pattern"],
        "statement": statement,
        "input_format": "The first line contains n. The second line contains n space-separated integers.",
        "output_format": "Print the requested result on one line; sequence results are space-separated.",
        "constraints": [
            f"1 <= n <= {max_n}",
            "-10^9 <= each sequence value <= 10^9",
        ],
        "sample_input": tests[0][0],
        "sample_output": tests[0][1],
        "solution": solution,
        "tests": tests,
        "hints": [
            "Parse the sequence once and identify whether the result needs one pass, sorting, or a running total.",
            f"Use the {operation['pattern'].lower()} idea to process the values without changing the requested tie or ordering rules.",
            "Check the empty-range boundary where relevant and preserve the specified output format.",
        ],
        "complexity": operation["complexity"],
    }


COMPANY_PROBLEMS: list[dict[str, Any]] = [
    _record
    for difficulty, track, context, max_n, transform_code, transform_statement in _LEVELS
    for operation in _OPERATIONS
    for _record in [_make_record(operation, difficulty, track, context, max_n, transform_code, transform_statement)]
]
