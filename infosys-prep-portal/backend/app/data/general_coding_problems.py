"""Original general-coding practice problems for reusable DSA patterns."""
from __future__ import annotations

from textwrap import dedent


_TRACK_FOR_DIFFICULTY = {
    "easy": "se",
    "medium": "dse",
    "hard": "dse",
    "advanced": "sp",
}

_CONSTRAINTS_FOR_DIFFICULTY = {
    "easy": ["1 <= n <= 100000", "-10^9 <= each input integer <= 10^9"],
    "medium": ["1 <= n <= 200000", "-10^9 <= each input integer <= 10^9"],
    "hard": ["1 <= n <= 200000", "-10^9 <= each input integer <= 10^9"],
    "advanced": ["1 <= n <= 200000", "-10^9 <= each input integer <= 10^9"],
}


def _record(
    difficulty: str,
    slug: str,
    title: str,
    topic: str,
    pattern: str,
    statement: str,
    sample_input: str,
    sample_output: str,
    body: str,
    extra_tests: list[tuple[str, str]],
    hints: tuple[str, str, str],
    complexity: str,
    *,
    input_format: str = "Whitespace-separated input; any parameters precede the data values in the order described in the statement.",
    output_format: str = "Print the requested result; print sequences space-separated and multiple query results one per line.",
    constraints: list[str] | None = None,
    category: str = "dsa",
) -> dict:
    program = "import sys\n\n" + dedent(body).strip() + "\n"
    tests = [(sample_input, sample_output, False)]
    tests.extend((test_input, expected, index == len(extra_tests) - 1)
                 for index, (test_input, expected) in enumerate(extra_tests))
    return {
        "company": "general-coding",
        "category": category,
        "track": _TRACK_FOR_DIFFICULTY[difficulty],
        "slug": f"company-general-{slug}",
        "title": title,
        "topic": topic,
        "difficulty": difficulty,
        "pattern": pattern,
        "statement": statement,
        "input_format": input_format,
        "output_format": output_format,
        "constraints": constraints or list(_CONSTRAINTS_FOR_DIFFICULTY[difficulty]),
        "sample_input": sample_input,
        "sample_output": sample_output,
        "solution": program,
        "tests": tests,
        "hints": list(hints),
        "complexity": complexity,
    }


COMPANY_PROBLEMS: list[dict] = [
    _record("easy", "range-band-count", "Count Values in a Band", "arrays", "Linear Scan",
            "Given n, inclusive bounds low and high, and n measurements, count how many measurements lie in [low, high].",
            "6 3 7\n1 3 7 8 5 2", "3",
            """
            d = list(map(int, sys.stdin.buffer.read().split()))
            n, low, high = d[:3]
            a = d[3:3+n]
            print(sum(low <= x <= high for x in a))
            """,
            [("4 -2 2\n-3 -2 0 3", "2"), ("3 5 1\n1 2 3", "0")],
            ("Read the two bounds before scanning the measurements.",
             "Both endpoints belong to the requested band.",
             "A single Boolean count over the array is sufficient."),
            "O(n) time and O(n) input storage.", input_format="The first line contains n, low, and high; the next line contains n integers."),
    _record("easy", "alternating-checksum", "Alternating Position Checksum", "arrays", "Index Parity",
            "For a list of n ledger entries, add entries at even zero-based positions and subtract entries at odd positions.",
            "5\n4 8 -2 3 6", "-3",
            """
            d = list(map(int, sys.stdin.buffer.read().split()))
            n = d[0]
            a = d[1:1+n]
            print(sum(x if i % 2 == 0 else -x for i, x in enumerate(a)))
            """,
            [("4\n1 1 1 1", "0"), ("1\n-9", "-9")],
            ("Use zero-based positions as stated.",
             "The sign alternates after every item.",
             "Accumulate the signed values in one pass."),
            "O(n) time and O(n) input storage."),
    _record("easy", "longest-nondecreasing-streak", "Longest Nondecreasing Streak", "arrays", "Adjacent Comparison",
            "Find the length of the longest contiguous run in which each value is at least the value immediately before it.",
            "7\n2 2 1 3 5 4 4", "3",
            """
            d = list(map(int, sys.stdin.buffer.read().split()))
            n = d[0]
            a = d[1:1+n]
            best = run = 1
            for i in range(1, n):
                run = run + 1 if a[i] >= a[i-1] else 1
                best = max(best, run)
            print(best)
            """,
            [("5\n9 8 7 6 5", "1"), ("4\n-2 -2 0 0", "4")],
            ("A run is contiguous; values cannot be skipped.",
             "Equal neighboring values keep the run going.",
             "Reset the current run to one when an adjacent comparison fails."),
            "O(n) time and O(n) input storage."),
    _record("easy", "strict-valley-count", "Count Strict Valleys", "arrays", "Local Comparison",
            "A position is a strict valley when it is lower than both immediate neighbors. Count such interior positions.",
            "7\n8 3 5 2 6 1 4", "3",
            """
            d = list(map(int, sys.stdin.buffer.read().split()))
            n = d[0]
            a = d[1:1+n]
            print(sum(a[i] < a[i-1] and a[i] < a[i+1] for i in range(1, n-1)))
            """,
            [("3\n2 1 2", "1"), ("5\n1 1 1 1 1", "0")],
            ("Only interior positions have two neighbors.",
             "The comparisons must both be strict.",
             "Test each eligible index once."),
            "O(n) time and O(n) input storage."),
    _record("easy", "earliest-minimum-index", "Earliest Minimum Position", "arrays", "Linear Scan",
            "Print the zero-based position of the first occurrence of the smallest value in a non-empty list.",
            "6\n5 -1 4 -1 3 0", "1",
            """
            d = list(map(int, sys.stdin.buffer.read().split()))
            n = d[0]
            a = d[1:1+n]
            print(min(range(n), key=lambda i: a[i]))
            """,
            [("4\n7 2 3 1", "3"), ("3\n0 0 0", "0")],
            ("The requested index is zero-based.",
             "A tie must preserve the earliest position.",
             "Track the best index while scanning from left to right."),
            "O(n) time and O(n) input storage."),
    _record("easy", "cyclic-left-shift", "Cyclic Left Shift", "arrays", "Array Rotation",
            "Rotate an integer list left by r positions; r may be larger than n.",
            "5 7\n10 20 30 40 50", "30 40 50 10 20",
            """
            d = list(map(int, sys.stdin.buffer.read().split()))
            n, r = d[:2]
            a = d[2:2+n]
            r %= n
            print(*(a[r:] + a[:r]))
            """,
            [("4 0\n1 2 3 4", "1 2 3 4"), ("3 8\n5 6 7", "7 5 6")],
            ("A left rotation moves the first item toward the end.",
             "Reduce r modulo the list length.",
             "Join the suffix beginning at r with the preceding prefix."),
            "O(n) time and O(n) extra space.", input_format="The first line contains n and r; the next line contains n integers."),
    _record("easy", "adjacent-change-count", "Count Adjacent Changes", "arrays", "Linear Scan",
            "Count neighboring pairs in a sequence whose values are different.",
            "6\n2 2 5 5 1 3", "3",
            """
            d = list(map(int, sys.stdin.buffer.read().split()))
            n = d[0]
            a = d[1:1+n]
            print(sum(a[i] != a[i-1] for i in range(1, n)))
            """,
            [("1\n9", "0"), ("5\n1 2 1 2 1", "4")],
            ("Compare each position with its immediate predecessor.",
             "A change is counted per boundary, not per distinct value.",
             "There are no boundaries when n is one."),
            "O(n) time and O(n) input storage."),
    _record("easy", "total-neighbor-jump", "Total Neighbor Jump", "arrays", "Adjacent Difference",
            "For a route given by integer checkpoints, sum the absolute change between each pair of consecutive checkpoints.",
            "5\n4 9 2 2 8", "18",
            """
            d = list(map(int, sys.stdin.buffer.read().split()))
            n = d[0]
            a = d[1:1+n]
            print(sum(abs(a[i] - a[i-1]) for i in range(1, n)))
            """,
            [("1\n12", "0"), ("4\n-3 -1 2 -2", "9")],
            ("Only consecutive checkpoints contribute.",
             "Distance is the absolute difference, regardless of direction.",
             "Sum the n - 1 adjacent distances."),
            "O(n) time and O(n) input storage."),
    _record("easy", "longest-equal-block", "Longest Equal Block", "arrays", "Run Length",
            "Find the maximum length of a contiguous block containing one repeated integer.",
            "8\n4 4 4 2 2 7 7 7", "3",
            """
            d = list(map(int, sys.stdin.buffer.read().split()))
            n = d[0]
            a = d[1:1+n]
            best = run = 1
            for i in range(1, n):
                run = run + 1 if a[i] == a[i-1] else 1
                best = max(best, run)
            print(best)
            """,
            [("5\n1 2 3 4 5", "1"), ("6\n-1 -1 0 0 0 2", "3")],
            ("A block must consist of consecutive items.",
             "Compare each value to the previous one.",
             "Keep the maximum run length seen so far."),
            "O(n) time and O(n) input storage."),
    _record("easy", "sign-transition-count", "Count Sign Transitions", "arrays", "State Tracking",
            "Treat zero as its own sign. Count how many times the sign category changes between neighboring measurements.",
            "6\n-2 -1 0 3 -4 -5", "3",
            """
            d = list(map(int, sys.stdin.buffer.read().split()))
            n = d[0]
            a = d[1:1+n]
            sign = lambda x: (x > 0) - (x < 0)
            print(sum(sign(a[i]) != sign(a[i-1]) for i in range(1, n)))
            """,
            [("4\n0 0 1 1", "1"), ("3\n-1 -2 -3", "0")],
            ("Map each value to negative, zero, or positive.",
             "Count changed categories at adjacent positions.",
             "Do not treat zero as either positive or negative."),
            "O(n) time and O(n) input storage."),
    _record("easy", "alternating-parity-run", "Longest Alternating-Parity Run", "arrays", "Run Tracking",
            "Find the longest contiguous segment whose neighboring integers alternate between even and odd.",
            "7\n2 5 8 3 7 4 6", "4",
            """
            d = list(map(int, sys.stdin.buffer.read().split()))
            n = d[0]
            a = d[1:1+n]
            best = run = 1
            for i in range(1, n):
                run = run + 1 if (a[i] - a[i-1]) % 2 else 1
                best = max(best, run)
            print(best)
            """,
            [("5\n2 4 6 8 10", "1"), ("4\n1 2 3 4", "4")],
            ("Negative and positive integers still have a parity.",
             "Two neighboring values alternate exactly when their parity differs.",
             "Reset the run at the first same-parity neighbor."),
            "O(n) time and O(n) input storage."),
    _record("easy", "prefix-record-count", "Count Prefix Records", "arrays", "Running Maximum",
            "A value is a prefix record if it is strictly greater than every earlier value. Count records, including the first value.",
            "7\n3 5 4 8 8 9 2", "4",
            """
            d = list(map(int, sys.stdin.buffer.read().split()))
            n = d[0]
            a = d[1:1+n]
            high = None
            count = 0
            for x in a:
                if high is None or x > high:
                    count += 1
                    high = x
            print(count)
            """,
            [("4\n-5 -4 -3 -2", "4"), ("5\n9 9 8 9 10", "2")],
            ("The first value is automatically a record.",
             "A tie with the running maximum is not a new strict record.",
             "Maintain the largest value seen so far."),
            "O(n) time and O(n) input storage."),
    _record("easy", "count-prime-measurements", "Count Prime Measurements", "number-theory", "Trial Division",
            "Count how many values in the list are prime. Values below two are not prime.",
            "6\n-3 1 2 9 11 15", "2",
            """
            d = list(map(int, sys.stdin.buffer.read().split()))
            n = d[0]
            a = d[1:1+n]
            def prime(x):
                if x < 2:
                    return False
                k = 2
                while k * k <= x:
                    if x % k == 0:
                        return False
                    k += 1
                return True
            print(sum(prime(x) for x in a))
            """,
            [("4\n2 3 4 5", "3"), ("3\n0 1 -7", "0")],
            ("Prime numbers are integers greater than one.",
             "A composite number has a divisor no larger than its square root.",
             "Test each listed value independently."),
            "O(n sqrt(m)) time where m is the largest absolute input value; O(n) input storage.",
            constraints=["1 <= n <= 1000", "-10^9 <= each input integer <= 10^9"]),
    _record("easy", "strict-record-count", "Count Strict Records", "arrays", "Running Minimum",
            "Scan values from left to right and count entries that are smaller than every preceding entry; include the first.",
            "7\n8 5 6 3 3 2 4", "4",
            """
            d = list(map(int, sys.stdin.buffer.read().split()))
            n = d[0]
            a = d[1:1+n]
            low = None
            count = 0
            for x in a:
                if low is None or x < low:
                    count += 1
                    low = x
            print(count)
            """,
            [("5\n1 2 3 4 5", "1"), ("4\n4 3 2 1", "4")],
            ("The first entry starts the record sequence.",
             "Only a strictly lower value updates the record.",
             "Keep the minimum prefix value."),
            "O(n) time and O(n) input storage."),
    _record("easy", "half-sum-balance", "Compare the Two Halves", "arrays", "Array Aggregation",
            "For an even-length list, print LEFT if the sum of its first half exceeds the sum of its second half, RIGHT if smaller, otherwise TIE.",
            "6\n4 1 2 3 2 2", "TIE",
            """
            d = list(map(int, sys.stdin.buffer.read().split()))
            n = d[0]
            a = d[1:1+n]
            left = sum(a[:n//2])
            right = sum(a[n//2:])
            print("LEFT" if left > right else "RIGHT" if left < right else "TIE")
            """,
            [("4\n9 0 1 1", "LEFT"), ("2\n-3 2", "RIGHT")],
            ("Split at exactly n divided by two.",
             "Compare sums, not the individual positions.",
             "Negative entries contribute normally."),
            "O(n) time and O(n) input storage.", constraints=["2 <= n <= 100000; n is even", "-10^9 <= each input integer <= 10^9"]),
    _record("easy", "mode-occurrence-total", "How Often Does the Mode Occur?", "hashing", "Frequency Counting",
            "Find the largest frequency of any value in a non-empty list and print that frequency.",
            "8\n2 3 2 4 3 2 4 4", "3",
            """
            from collections import Counter
            d = list(map(int, sys.stdin.buffer.read().split()))
            n = d[0]
            print(max(Counter(d[1:1+n]).values()))
            """,
            [("5\n7 7 7 7 7", "5"), ("4\n1 2 3 4", "1")],
            ("Count occurrences by value.",
             "The answer is a frequency, not the most frequent value.",
             "Take the largest count in the frequency table."),
            "O(n) expected time and O(n) space."),
    _record("easy", "one-turn-sequence", "Check for at Most One Turn", "arrays", "Monotonicity",
            "Print YES if the sequence is nondecreasing up to some position and nonincreasing afterward; either part may be empty.",
            "7\n1 3 6 6 4 2 0", "YES",
            """
            d = list(map(int, sys.stdin.buffer.read().split()))
            n = d[0]
            a = d[1:1+n]
            i = 1
            while i < n and a[i] >= a[i-1]:
                i += 1
            while i < n and a[i] <= a[i-1]:
                i += 1
            print("YES" if i == n else "NO")
            """,
            [("4\n1 2 3 4", "YES"), ("4\n1 3 2 4", "NO")],
            ("The sequence can switch direction at most once.",
             "Equal neighbors fit either monotone section.",
             "After the first decrease, any later increase makes the answer NO."),
            "O(n) time and O(n) input storage."),
    _record("easy", "sum-divisible-values", "Sum Values Divisible by a Key", "arrays", "Filtering",
            "Given a positive key k and n integers, sum only the values divisible by k.",
            "6 4\n3 8 -4 5 12 7", "16",
            """
            d = list(map(int, sys.stdin.buffer.read().split()))
            n, k = d[:2]
            a = d[2:2+n]
            print(sum(x for x in a if x % k == 0))
            """,
            [("4 3\n1 2 3 6", "9"), ("3 10\n1 2 3", "0")],
            ("The key is positive, so remainder is well-defined.",
             "Negative multiples are divisible as well.",
             "Filter first, then sum the retained values."),
            "O(n) time and O(n) input storage.", input_format="The first line contains n and positive key k; the next line contains n integers."),
    _record("easy", "circular-neighbor-difference", "Circular Neighbor Difference", "arrays", "Circular Array",
            "For a circular list, sum absolute differences between every item and its next item, including the last-to-first edge.",
            "4\n1 4 2 7", "16",
            """
            d = list(map(int, sys.stdin.buffer.read().split()))
            n = d[0]
            a = d[1:1+n]
            print(sum(abs(a[i] - a[(i+1) % n]) for i in range(n)))
            """,
            [("1\n8", "0"), ("3\n0 2 5", "10")],
            ("A circular list has n edges.",
             "The final edge connects the last entry back to the first.",
             "Modulo indexing selects the wrapped neighbor."),
            "O(n) time and O(n) input storage."),
    _record("easy", "first-above-prefix-average", "First Above the Earlier Average", "arrays", "Prefix Aggregation",
            "Print the zero-based index of the first value strictly greater than the average of all earlier values; print -1 if none exists.",
            "6\n2 4 3 8 5 9", "1",
            """
            d = list(map(int, sys.stdin.buffer.read().split()))
            n = d[0]
            a = d[1:1+n]
            total = a[0]
            answer = -1
            for i in range(1, n):
                if a[i] * i > total:
                    answer = i
                    break
                total += a[i]
            print(answer)
            """,
            [("4\n5 4 3 2", "-1"), ("3\n1 3 2", "1")],
            ("The first value has no earlier average to compare against.",
             "Compare a[i] times the number of earlier values with their sum.",
             "Stop at the first qualifying index."),
            "O(n) time and O(n) input storage."),
    _record("easy", "largest-gap-after-sort", "Largest Gap After Ordering", "sorting-and-intervals", "Sorting",
            "Sort the given values conceptually and report the largest difference between adjacent sorted values.",
            "6\n5 1 12 4 8 7", "4",
            """
            d = list(map(int, sys.stdin.buffer.read().split()))
            n = d[0]
            a = sorted(d[1:1+n])
            print(max((a[i] - a[i-1] for i in range(1, n)), default=0))
            """,
            [("1\n99", "0"), ("5\n-4 -1 2 8 10", "6")],
            ("Order the values before measuring adjacent gaps.",
             "Only neighboring values in sorted order matter.",
             "A single value has no gaps, so report zero."),
            "O(n log n) time and O(n) space."),
    _record("easy", "count-positive-prefixes", "Count Positive Prefix Totals", "prefix-sums", "Running Sum",
            "Starting from the first value, count how many cumulative prefix sums are strictly positive.",
            "6\n2 -5 4 1 -1 2", "5",
            """
            d = list(map(int, sys.stdin.buffer.read().split()))
            n = d[0]
            total = count = 0
            for x in d[1:1+n]:
                total += x
                count += total > 0
            print(count)
            """,
            [("4\n-1 -2 4 0", "2"), ("3\n1 1 1", "3")],
            ("A prefix ends at each position in turn.",
             "Update the cumulative total before checking it.",
             "Zero is not a positive total."),
            "O(n) time and O(n) input storage."),
    _record("easy", "median-of-three-values", "Median of Three Measurements", "sorting-and-intervals", "Order Statistics",
            "Print the middle value among three integer measurements, even when some values are equal.",
            "9 2 5", "5",
            """
            a, b, c = map(int, sys.stdin.buffer.read().split())
            print(sorted((a, b, c))[1])
            """,
            [("4 4 10", "4"), ("-8 0 -3", "-3")],
            ("The median is neither necessarily the minimum nor maximum.",
             "Sorting three values places the median at index one.",
             "Duplicates require no special case."),
            "O(1) time and O(1) extra space.", input_format="One line contains exactly three integers."),
    _record("easy", "exactly-one-neighbor-match", "Count Single-Sided Matches", "arrays", "Neighborhood Scan",
            "Count interior positions that equal exactly one of their two immediate neighbors.",
            "7\n1 1 2 2 2 3 3", "4",
            """
            d = list(map(int, sys.stdin.buffer.read().split()))
            n = d[0]
            a = d[1:1+n]
            print(sum((a[i] == a[i-1]) != (a[i] == a[i+1]) for i in range(1, n-1)))
            """,
            [("5\n1 1 1 2 3", "1"), ("4\n4 4 4 4", "0")],
            ("Only interior positions have both neighbors.",
             "The position must match one neighbor but not both.",
             "Exclusive-or expresses the exactly-one condition."),
            "O(n) time and O(n) input storage."),
    _record("easy", "rotate-right-one", "Rotate a Queue by One", "arrays", "Queue Rotation",
            "Move the last value of a non-empty list to its beginning and print the resulting sequence.",
            "5\n3 8 1 4 6", "6 3 8 1 4",
            """
            d = list(map(int, sys.stdin.buffer.read().split()))
            n = d[0]
            a = d[1:1+n]
            print(*(a[-1:] + a[:-1]))
            """,
            [("1\n7", "7"), ("4\n1 2 3 4", "4 1 2 3")],
            ("Keep the original order of all other values.",
             "The last value becomes the new first value.",
             "Slicing handles a one-element list naturally."),
            "O(n) time and O(n) extra space."),
    _record("medium", "nonzero-segment-count", "Count Nonzero Segments", "arrays", "Run Counting",
            "Count maximal contiguous segments of nonzero values in a list.",
            "8\n0 3 2 0 -1 0 4 5", "3",
            """
            d = list(map(int, sys.stdin.buffer.read().split()))
            n = d[0]
            a = d[1:1+n]
            print(sum(x != 0 and (i == 0 or a[i-1] == 0) for i, x in enumerate(a)))
            """,
            [("5\n0 0 0 0 0", "0"), ("4\n2 -2 3 0", "1")],
            ("A segment begins at a nonzero value preceded by zero or the list boundary.",
             "Adjacent nonzero values belong to the same segment.",
             "Count only each segment's first position."),
            "O(n) time and O(n) input storage."),
    _record("medium", "minimum-absolute-entry", "Closest Reading to Zero", "arrays", "Minimum by Key",
            "Print the value with the smallest absolute value; if tied, print the numerically smaller value.",
            "6\n-8 3 -2 2 9 -1", "-1",
            """
            d = list(map(int, sys.stdin.buffer.read().split()))
            n = d[0]
            print(min(d[1:1+n], key=lambda x: (abs(x), x)))
            """,
            [("4\n-5 5 7 -7", "-5"), ("3\n6 1 3", "1")],
            ("Distance from zero is absolute value.",
             "Apply the stated numeric tie-break after absolute distance.",
             "A tuple key orders by distance first, then value."),
            "O(n) time and O(n) input storage."),
    _record("medium", "best-fixed-window-total", "Best Fixed-Width Window", "sliding-window", "Sliding Window",
            "Given n values and a width k, find the largest sum among all contiguous windows of exactly k values.",
            "7 3\n2 -1 4 3 -2 5 1", "6",
            """
            d = list(map(int, sys.stdin.buffer.read().split()))
            n, k = d[:2]
            a = d[2:2+n]
            total = sum(a[:k])
            best = total
            for i in range(k, n):
                total += a[i] - a[i-k]
                best = max(best, total)
            print(best)
            """,
            [("5 2\n-8 -3 -5 -1 -4", "-5"), ("4 4\n1 2 3 4", "10")],
            ("Compute the first window sum directly.",
             "Slide by adding the new right value and removing the old left value.",
             "Keep the maximum among all window totals."),
            "O(n) time and O(n) input storage.", input_format="The first line contains n and window width k; the next line contains n integers.", constraints=["1 <= k <= n <= 200000", "-10^9 <= each value <= 10^9"]),
    _record("medium", "subarrays-equal-target", "Count Subarrays with a Given Total", "prefix-sums", "Prefix Frequency",
            "Count contiguous subarrays whose sum equals target. Values may be negative.",
            "6 3\n1 2 -1 2 1 -2", "4",
            """
            from collections import defaultdict
            d = list(map(int, sys.stdin.buffer.read().split()))
            n, target = d[:2]
            a = d[2:2+n]
            freq = defaultdict(int)
            freq[0] = 1
            total = answer = 0
            for x in a:
                total += x
                answer += freq[total-target]
                freq[total] += 1
            print(answer)
            """,
            [("4 0\n1 -1 1 -1", "4"), ("3 10\n1 2 3", "0")],
            ("Use a running prefix sum.",
             "A prior prefix p forms a target-sum subarray when current_sum - p equals target.",
             "Store how many times each prefix has appeared."),
            "O(n) expected time and O(n) space.", input_format="The first line contains n and target; the next line contains n integers."),
    _record("medium", "longest-zero-sum-span", "Longest Zero-Sum Span", "prefix-sums", "Prefix Indexing",
            "Return the maximum length of a contiguous subarray whose sum is zero.",
            "7\n2 -2 3 1 -1 -3 4", "6",
            """
            d = list(map(int, sys.stdin.buffer.read().split()))
            n = d[0]
            first = {0: -1}
            total = best = 0
            for i, x in enumerate(d[1:1+n]):
                total += x
                if total in first:
                    best = max(best, i-first[total])
                else:
                    first[total] = i
            print(best)
            """,
            [("4\n1 2 3 4", "0"), ("5\n1 -1 2 -2 3", "4")],
            ("Equal prefix sums enclose a zero-sum span.",
             "Remember the earliest index for each prefix value.",
             "Treat the prefix before index zero as sum zero at index -1."),
            "O(n) expected time and O(n) space."),
    _record("medium", "equilibrium-position", "Find an Equilibrium Position", "prefix-sums", "Running Totals",
            "Print the smallest zero-based index where the sum strictly before it equals the sum strictly after it, or -1.",
            "4\n1 2 3 3", "2",
            """
            d = list(map(int, sys.stdin.buffer.read().split()))
            n = d[0]
            a = d[1:1+n]
            right = sum(a)
            left = 0
            answer = -1
            for i, x in enumerate(a):
                right -= x
                if left == right:
                    answer = i
                    break
                left += x
            print(answer)
            """,
            [("3\n1 2 3", "-1"), ("5\n1 3 5 2 2", "2")],
            ("Keep a running left sum and the not-yet-consumed right sum.",
             "Remove the current value from the right before comparing.",
             "Scan left to right to obtain the smallest valid position."),
            "O(n) time and O(n) input storage."),
    _record("medium", "minimum-positive-window", "Shortest Window Meeting a Target", "sliding-window", "Variable Window",
            "All values are positive. Find the minimum length of a contiguous window with sum at least target, or print 0 if no such window exists.",
            "7 7\n2 3 1 2 4 3 1", "2",
            """
            d = list(map(int, sys.stdin.buffer.read().split()))
            n, target = d[:2]
            a = d[2:2+n]
            left = total = 0
            best = n + 1
            for right, x in enumerate(a):
                total += x
                while total >= target:
                    best = min(best, right-left+1)
                    total -= a[left]
                    left += 1
            print(0 if best == n+1 else best)
            """,
            [("4 20\n1 2 3 4", "0"), ("5 7\n2 2 2 2 2", "4")],
            ("Positive values make the window sum grow on expansion and shrink on contraction.",
             "Once the total meets target, try removing values from the left.",
             "Keep the shortest valid window encountered."),
            "O(n) time and O(n) input storage.", input_format="The first line contains n and target; the next line contains n positive integers.", constraints=["1 <= n <= 200000", "1 <= each value <= 10^9"]),
    _record("medium", "count-divisible-prefix-spans", "Count Divisible-Sum Spans", "prefix-sums", "Prefix Remainders",
            "Count non-empty contiguous subarrays whose sum is divisible by positive integer k.",
            "5 4\n2 2 1 3 2", "4",
            """
            from collections import defaultdict
            d = list(map(int, sys.stdin.buffer.read().split()))
            n, k = d[:2]
            a = d[2:2+n]
            freq = defaultdict(int)
            freq[0] = 1
            rem = answer = 0
            for x in a:
                rem = (rem + x) % k
                answer += freq[rem]
                freq[rem] += 1
            print(answer)
            """,
            [("4 3\n1 2 3 4", "4"), ("3 5\n1 1 1", "0")],
            ("A subarray sum divisible by k has equal prefix remainders.",
             "Normalize each remainder with modulo k.",
             "Each repeated remainder contributes one span per earlier occurrence."),
            "O(n) expected time and O(min(n, k)) space.", input_format="The first line contains n and positive divisor k; the next line contains n integers."),
    _record("medium", "longest-unique-value-stretch", "Longest Stretch of Unique Values", "sliding-window", "Hash Set Window",
            "Find the largest length of a contiguous segment in which no integer appears twice.",
            "8\n4 2 4 3 2 1 5 3", "5",
            """
            d = list(map(int, sys.stdin.buffer.read().split()))
            n = d[0]
            a = d[1:1+n]
            last = {}
            left = best = 0
            for right, x in enumerate(a):
                if x in last and last[x] >= left:
                    left = last[x] + 1
                last[x] = right
                best = max(best, right-left+1)
            print(best)
            """,
            [("5\n7 7 7 7 7", "1"), ("6\n1 2 3 4 5 6", "6")],
            ("Maintain a window containing no repeated value.",
             "Remember the latest index of every value.",
             "When a repeated value is inside the window, move the left edge past it."),
            "O(n) expected time and O(n) space."),
    _record("medium", "sorted-insertion-position", "Sorted Insertion Position", "binary-search", "Lower Bound",
            "Given a nondecreasing list and target x, return the first index at which x can be inserted without breaking order.",
            "6 5\n1 3 5 5 8 9", "2",
            """
            d=list(map(int,sys.stdin.buffer.read().split())); n,x=d[:2]; a=d[2:2+n]
            lo,hi=0,n
            while lo<hi:
                m=(lo+hi)//2
                if a[m]<x: lo=m+1
                else: hi=m
            print(lo)
            """,
            [("3 9\n1 4 7", "3"), ("4 0\n0 0 2 3", "0")],
            ("The requested position is the lower bound.",
             "Search a half-open interval [lo, hi).",
             "Move right only when the middle value is strictly less than x."),
            "O(log n) time and O(n) input storage.", input_format="The first line contains n and target x; the second line contains n sorted integers."),
    _record("medium", "count-increasing-subarrays", "Count Strictly Increasing Subarrays", "arrays", "Run Aggregation",
            "Count all non-empty contiguous subarrays whose values strictly increase from left to right.",
            "5\n1 3 2 4 6", "9",
            """
            d=list(map(int,sys.stdin.buffer.read().split())); n=d[0]; a=d[1:1+n]
            run=answer=0
            for i,x in enumerate(a):
                run=run+1 if i and x>a[i-1] else 1
                answer+=run
            print(answer)
            """,
            [("4\n4 3 2 1", "4"), ("4\n1 2 3 4", "10")],
            ("Every increasing subarray ends at some position.",
             "Track how many increasing suffixes end at the current position.",
             "Add that suffix count to the total at each step."),
            "O(n) time and O(n) input storage."),
    _record("medium", "max-profit-single-trade", "Best Single Buy-and-Sell Gain", "arrays", "Running Minimum",
            "Given a time-ordered price list, find the largest positive gain from buying before selling; print 0 if no profitable trade exists.",
            "6\n9 2 7 1 8 3", "7",
            """
            d=list(map(int,sys.stdin.buffer.read().split())); n=d[0]; a=d[1:1+n]
            low=a[0]; best=0
            for price in a[1:]:
                best=max(best,price-low); low=min(low,price)
            print(best)
            """,
            [("4\n9 7 5 2", "0"), ("5\n1 5 2 8 3", "7")],
            ("A sale must occur after the purchase.",
             "For each day, compare its price with the lowest earlier price.",
             "Never let a negative gain lower the answer below zero."),
            "O(n) time and O(n) input storage."),
    _record("medium", "closest-pair-at-least-target", "Closest Pair Sum Above a Target", "two-pointers", "Two Pointers",
            "Find the smallest sum of two distinct values that is at least target. Print NONE if no pair qualifies.",
            "6 10\n1 4 6 8 9 12", "10",
            """
            d=list(map(int,sys.stdin.buffer.read().split())); n,t=d[:2]; a=sorted(d[2:2+n])
            l,r=0,n-1; best=None
            while l<r:
                s=a[l]+a[r]
                if s>=t:
                    best=s if best is None else min(best,s); r-=1
                else: l+=1
            print(best if best is not None else "NONE")
            """,
            [("4 20\n1 2 3 4", "NONE"), ("5 5\n-4 2 3 8 9", "5")],
            ("Sort the values and start one pointer at each end.",
             "If a pair qualifies, a smaller right value may improve the sum.",
             "If it is too small, increase the left value."),
            "O(n log n) time and O(n) space.", input_format="The first line contains n and target; the second line contains n integers."),
    _record("medium", "longest-bounded-difference-window", "Longest Bounded-Spread Window", "sliding-window", "Monotonic Deques",
            "Find the longest contiguous window whose maximum minus minimum is at most limit.",
            "7 3\n1 3 2 5 4 4 7", "5",
            """
            from collections import deque
            d=list(map(int,sys.stdin.buffer.read().split())); n,lim=d[:2]; a=d[2:2+n]
            lows=deque(); highs=deque(); left=best=0
            for r,x in enumerate(a):
                while lows and a[lows[-1]]>x: lows.pop()
                while highs and a[highs[-1]]<x: highs.pop()
                lows.append(r); highs.append(r)
                while a[highs[0]]-a[lows[0]]>lim:
                    left+=1
                    if lows[0]<left: lows.popleft()
                    if highs[0]<left: highs.popleft()
                best=max(best,r-left+1)
            print(best)
            """,
            [("5 0\n2 2 2 2 2", "5"), ("4 1\n1 5 2 6", "1")],
            ("Track candidate minimum and maximum indices in monotonic deques.",
             "Expand the right edge, then shrink the left until the spread is valid.",
             "Discard deque indices that fall before the current window."),
            "O(n) time and O(n) space.", input_format="The first line contains n and nonnegative limit; the next line contains n integers."),
    _record("medium", "count-xor-target-spans", "Count Subarrays with a Target XOR", "prefix-xor", "Prefix XOR Frequency",
            "Count contiguous subarrays whose bitwise XOR equals target.",
            "6 5\n4 1 2 3 5 1", "4",
            """
            from collections import defaultdict
            d=list(map(int,sys.stdin.buffer.read().split())); n,t=d[:2]; a=d[2:2+n]
            f=defaultdict(int); f[0]=1; x=ans=0
            for v in a:
                x^=v; ans+=f[x^t]; f[x]+=1
            print(ans)
            """,
            [("4 0\n1 1 2 2", "3"), ("3 7\n1 2 4", "1")],
            ("XOR of a span equals the XOR of its two prefix values.",
             "For current prefix x, a matching prior prefix is x XOR target.",
             "Count prefix XOR frequencies as the scan proceeds."),
            "O(n) expected time and O(n) space.", input_format="The first line contains n and target; the next line contains n nonnegative integers."),
    _record("medium", "minimum-swaps-to-group-small-values", "Minimum Swaps to Group Small Values", "sliding-window", "Fixed Window",
            "Given threshold t, use swaps of any two positions to make all values at most t contiguous. Find the minimum swaps required.",
            "7 5\n2 7 9 5 8 7 4", "2",
            """
            d=list(map(int,sys.stdin.buffer.read().split())); n,t=d[:2]; a=d[2:2+n]
            k=sum(x<=t for x in a)
            if not k: print(0)
            else:
                bad=sum(x>t for x in a[:k]); best=bad
                for i in range(k,n):
                    bad+=(a[i]>t)-(a[i-k]>t); best=min(best,bad)
                print(best)
            """,
            [("5 3\n4 5 6 7 8", "0"), ("6 10\n1 20 2 30 3 40", "1")],
            ("The final block must have as many positions as there are qualifying values.",
             "A bad value inside that block needs one swap with a qualifying value outside.",
             "Slide the block and minimize its bad-value count."),
            "O(n) time and O(n) input storage."),
    _record("medium", "count-distinct-per-window", "Distinct Count for Every Window", "sliding-window", "Frequency Window",
            "For each contiguous window of width k, print how many distinct values it contains.",
            "7 3\n1 2 1 3 4 3 3", "2 3 3 2 2",
            """
            from collections import defaultdict
            d=list(map(int,sys.stdin.buffer.read().split())); n,k=d[:2]; a=d[2:2+n]
            f=defaultdict(int); out=[]
            for i,x in enumerate(a):
                f[x]+=1
                if i>=k:
                    y=a[i-k]; f[y]-=1
                    if not f[y]: del f[y]
                if i>=k-1: out.append(str(len(f)))
            print(" ".join(out))
            """,
            [("4 1\n8 8 9 8", "1 1 1 1"), ("5 5\n1 1 2 2 3", "3")],
            ("Maintain a frequency map for the active window.",
             "Remove the value leaving the window and delete zero counts.",
             "Emit a result after the window reaches width k."),
            "O(n) expected time and O(k) space.", input_format="The first line contains n and width k; the next line contains n integers.", output_format="Print one distinct-count integer per window, separated by spaces."),
    _record("medium", "alternating-sign-rearrangement", "Rearrange Signs Alternately", "arrays", "Stable Partition",
            "Reorder values so positive and negative entries alternate, preserving order within each sign; zeros are omitted. Start with the sign that has more values, or positive on a tie.",
            "6\n-2 4 -1 3 -5 8", "4 -2 3 -1 8 -5",
            """
            d=list(map(int,sys.stdin.buffer.read().split())); n=d[0]; a=d[1:1+n]
            p=[x for x in a if x>0]; q=[x for x in a if x<0]; i=j=0; out=[]
            positive=len(p)>=len(q)
            while i<len(p) or j<len(q):
                if positive:
                    if i<len(p): out.append(p[i]); i+=1
                    if j<len(q): out.append(q[j]); j+=1
                else:
                    if j<len(q): out.append(q[j]); j+=1
                    if i<len(p): out.append(p[i]); i+=1
            print(*out)
            """,
            [("4\n-1 -2 3 4", "3 -1 4 -2"), ("3\n0 0 0", "")],
            ("Separate positive and negative values while preserving their order.",
             "Choose the starting sign using the specified count rule.",
             "Append an available value from each side of the alternating pattern."),
            "O(n) time and O(n) space."),
    _record("medium", "best-circular-segment-sum", "Best Circular Segment Sum", "prefix-sums", "Circular Kadane",
            "Find the maximum sum of a non-empty contiguous segment in a circular list; a segment may wrap around the end.",
            "5\n8 -3 4 -2 1", "11",
            """
            d=list(map(int,sys.stdin.buffer.read().split())); n=d[0]; a=d[1:1+n]
            total=sum(a); me=mi=mx=mn=a[0]
            for x in a[1:]:
                me=max(x,me+x); mx=max(mx,me)
                mi=min(x,mi+x); mn=min(mn,mi)
            print(mx if mx<0 else max(mx,total-mn))
            """,
            [("4\n-5 -2 -8 -1", "-1"), ("4\n5 -2 3 4", "12")],
            ("The best wrapping segment is total sum minus a minimum-sum middle segment.",
             "Also compute the ordinary maximum subarray.",
             "If every value is negative, do not choose an empty wrapping segment."),
            "O(n) time and O(n) input storage."),
    _record("medium", "nearest-greater-distance", "Distance to the Previous Greater Value", "stacks", "Monotonic Stack",
            "For every value, print the number of positions since the nearest previous strictly greater value, or -1 if none exists.",
            "7\n6 3 5 2 4 1 7", "-1 1 2 1 2 1 -1",
            """
            d=list(map(int,sys.stdin.buffer.read().split())); n=d[0]; a=d[1:1+n]; st=[]; out=[]
            for i,x in enumerate(a):
                while st and a[st[-1]]<=x: st.pop()
                out.append(str(i-st[-1] if st else -1)); st.append(i)
            print(" ".join(out))
            """,
            [("4\n1 2 3 4", "-1 -1 -1 -1"), ("5\n9 6 6 7 2", "-1 1 2 3 1")],
            ("Keep candidate positions in a decreasing stack of values.",
             "Equal or smaller values cannot be the strictly greater answer.",
             "The remaining stack top is the closest valid position."),
            "O(n) time and O(n) space.", output_format="Print one distance per input value, separated by spaces."),
    _record("medium", "minimum-partition-largest-sum", "Split into k Parts with Smallest Limit", "binary-search", "Answer-Space Search",
            "Split a nonnegative sequence into at most k non-empty contiguous parts. Minimize the largest part sum.",
            "5 3\n7 2 5 10 8", "14",
            """
            d=list(map(int,sys.stdin.buffer.read().split())); n,k=d[:2]; a=d[2:2+n]
            lo,hi=max(a),sum(a)
            while lo<hi:
                cap=(lo+hi)//2; parts=1; total=0
                for x in a:
                    if total+x>cap: parts+=1; total=0
                    total+=x
                if parts<=k: hi=cap
                else: lo=cap+1
            print(lo)
            """,
            [("4 1\n1 2 3 4", "10"), ("4 4\n2 5 1 3", "5")],
            ("The answer lies between the largest item and the total sum.",
             "For a candidate cap, greedily count how many parts are required.",
             "Feasibility is monotone, so binary-search the smallest feasible cap."),
            "O(n log(sum(a))) time and O(n) input storage.", input_format="The first line contains n and k; the next line contains n nonnegative values.", constraints=["1 <= k <= n <= 200000", "0 <= each value <= 10^9"]),
    _record("medium", "minimum-range-after-adjustment", "Minimum Range After One Adjustment", "sorting-and-intervals", "Sort and Examine Boundaries",
            "Each height may independently be increased or decreased by exactly k. Find the smallest possible difference between the maximum and minimum adjusted heights.",
            "5 3\n1 5 8 10 12", "5",
            """
            d=list(map(int,sys.stdin.buffer.read().split())); n,k=d[:2]; a=sorted(d[2:2+n])
            ans=a[-1]-a[0]
            for i in range(n-1):
                low=min(a[0]+k,a[i+1]-k); high=max(a[i]+k,a[-1]-k)
                ans=min(ans,high-low)
            print(ans)
            """,
            [("1 10\n7", "0"), ("4 2\n1 5 8 10", "5")],
            ("Sorting lets each split separate values adjusted upward from those adjusted downward.",
             "For every split, compare the new global low and high.",
             "Keep the best range, including the no-change baseline."),
            "O(n log n) time and O(n) space."),
    _record("medium", "count-subarrays-at-most-distinct", "Count Windows with at Most k Distinct Values", "sliding-window", "Frequency Window",
            "Count all non-empty contiguous subarrays containing at most k distinct values.",
            "6 2\n1 2 1 3 4 3", "13",
            """
            from collections import defaultdict
            d=list(map(int,sys.stdin.buffer.read().split())); n,k=d[:2]; a=d[2:2+n]
            f=defaultdict(int); left=ans=0
            for right,x in enumerate(a):
                f[x]+=1
                while len(f)>k:
                    y=a[left]; f[y]-=1
                    if not f[y]: del f[y]
                    left+=1
                ans+=right-left+1
            print(ans)
            """,
            [("4 1\n5 5 5 5", "10"), ("3 0\n1 2 3", "0")],
            ("Maintain the smallest left index that keeps the window valid.",
             "When distinct count exceeds k, remove values from the left.",
             "Every valid suffix ending at right contributes right-left+1 subarrays."),
            "O(n) expected time and O(n) space.", input_format="The first line contains n and nonnegative k; the next line contains n integers."),
    _record("medium", "maximum-subarray-with-one-removal", "Best Segment After One Optional Removal", "dynamic-programming", "State Dynamic Programming",
            "Find the maximum sum of a non-empty contiguous segment when you may remove at most one element from inside it.",
            "5\n1 -2 0 3 -1", "4",
            """
            d=list(map(int,sys.stdin.buffer.read().split())); n=d[0]; a=d[1:1+n]
            keep=drop=best=a[0]
            for x in a[1:]:
                drop=max(keep,drop+x)
                keep=max(x,keep+x)
                best=max(best,keep,drop)
            print(best)
            """,
            [("4\n-5 -2 -8 -1", "-1"), ("4\n2 -1 2 3", "7")],
            ("Track the best segment ending here with no removal and with one removal.",
             "A removal state can start by dropping the current value or extend an earlier removed segment.",
             "Keep the answer non-empty even when all values are negative."),
            "O(n) time and O(1) extra space."),
    _record("medium", "kth-largest-observation", "Find the kth Largest Observation", "heaps", "Heap Selection",
            "Given n values and valid rank k, print the kth largest value, counting duplicates as separate observations.",
            "7 3\n4 9 1 9 5 2 7", "7",
            """
            import heapq
            d=list(map(int,sys.stdin.buffer.read().split())); n,k=d[:2]
            print(heapq.nlargest(k,d[2:2+n])[-1])
            """,
            [("5 1\n-4 -1 -9 0 3", "3"), ("4 4\n8 8 8 8", "8")],
            ("Sort or select values in descending order.",
             "Equal values occupy separate ranks.",
             "The requested answer is the final value among the k largest."),
            "O(n log k) time and O(k) extra space.", input_format="The first line contains n and rank k; the second line contains n integers.", constraints=["1 <= k <= n <= 200000", "-10^9 <= each value <= 10^9"]),
    _record("hard", "increasing-subsequence-length", "Longest Rising Subsequence Length", "dynamic-programming", "Patience Sorting",
            "Find the length of the longest subsequence whose values strictly increase; selected values need not be adjacent.",
            "8\n5 1 6 2 3 4 0 7", "5",
            """
            from bisect import bisect_left
            d=list(map(int,sys.stdin.buffer.read().split())); n=d[0]; tails=[]
            for x in d[1:1+n]:
                i=bisect_left(tails,x)
                if i==len(tails): tails.append(x)
                else: tails[i]=x
            print(len(tails))
            """,
            [("5\n9 8 7 6 5", "1"), ("6\n1 2 3 4 5 6", "6")],
            ("Subsequence values retain their original order but may skip positions.",
             "Maintain the smallest possible tail for each subsequence length.",
             "Binary search the first tail that is at least the new value."),
            "O(n log n) time and O(n) space."),
    _record("hard", "weighted-job-value", "Maximum Value from Nonoverlapping Jobs", "dynamic-programming", "Weighted Interval Scheduling",
            "Each job has start, finish, and value. Select nonoverlapping jobs to maximize total value; a job starting exactly when another finishes is allowed.",
            "4\n1 3 5\n2 5 6\n4 6 5\n6 7 4", "14",
            """
            from bisect import bisect_right
            lines=sys.stdin.buffer.read().splitlines(); n=int(lines[0]); jobs=[tuple(map(int,x.split())) for x in lines[1:n+1]]
            jobs.sort(key=lambda x:x[1]); ends=[j[1] for j in jobs]; dp=[0]*(n+1)
            for i,(s,e,v) in enumerate(jobs,1):
                p=bisect_right(ends,s,0,i-1)
                dp[i]=max(dp[i-1],dp[p]+v)
            print(dp[n])
            """,
            [("3\n1 2 4\n2 3 5\n1 3 10", "10"), ("2\n1 4 7\n4 6 8", "15")],
            ("Sort jobs by finish time.",
             "For each job, binary-search the number of earlier jobs ending by its start.",
             "Choose between taking the job after that compatible prefix or skipping it."),
            "O(n log n) time and O(n) space.", input_format="The first line contains n. Each following line contains start, finish, value.", constraints=["1 <= n <= 200000", "0 <= start < finish <= 10^9", "1 <= value <= 10^9"]),
    _record("hard", "largest-histogram-block", "Largest Rectangle Under a Skyline", "stacks", "Monotonic Stack",
            "Given nonnegative bar heights of unit width, find the largest rectangle that fits entirely beneath the histogram.",
            "7\n2 1 5 6 2 3 1", "10",
            """
            d=list(map(int,sys.stdin.buffer.read().split())); n=d[0]; h=d[1:1+n]; st=[]; ans=0
            for i in range(n+1):
                cur=h[i] if i<n else 0
                while st and h[st[-1]]>cur:
                    height=h[st.pop()]
                    left=st[-1]+1 if st else 0
                    ans=max(ans,height*(i-left))
                st.append(i)
            print(ans)
            """,
            [("4\n2 2 2 2", "8"), ("5\n1 2 3 4 5", "9")],
            ("A bar's height limits the width of rectangles spanning it.",
             "Use a stack of increasing heights.",
             "When a lower height arrives, finalize rectangles for taller bars."),
            "O(n) time and O(n) space."),
    _record("hard", "inversion-pair-count", "Count Out-of-Order Pairs", "sorting-and-intervals", "Merge Counting",
            "Count pairs i < j for which values[i] > values[j]. Equal values are not inversions.",
            "6\n5 2 6 1 3 4", "8",
            """
            d=list(map(int,sys.stdin.buffer.read().split())); n=d[0]; a=d[1:1+n]; tmp=[0]*n
            def sort_count(l,r):
                if r-l<=1:return 0
                m=(l+r)//2; ans=sort_count(l,m)+sort_count(m,r); i,j,k=l,m,l
                while i<m and j<r:
                    if a[i]<=a[j]: tmp[k]=a[i]; i+=1
                    else: tmp[k]=a[j]; j+=1; ans+=m-i
                    k+=1
                while i<m: tmp[k]=a[i]; i+=1; k+=1
                while j<r: tmp[k]=a[j]; j+=1; k+=1
                a[l:r]=tmp[l:r]
                return ans
            print(sort_count(0,n))
            """,
            [("4\n1 2 3 4", "0"), ("4\n4 3 2 1", "6")],
            ("Split the list and count inversions within each half recursively.",
             "During merge, a right value smaller than the current left value forms inversions with the remaining left suffix.",
             "Use a merge-sort buffer to combine both sorted halves."),
            "O(n log n) time and O(n) space."),
    _record("hard", "minimum-grid-turns", "Minimum Turns Through a Grid", "graphs", "0-1 BFS",
            "A grid contains open cells (.) and blocked cells (#). From the top-left open cell, reach the bottom-right open cell while minimizing direction changes; print -1 if unreachable.",
            "3 4\n....\n.##.\n....", "1",
            """
            from collections import deque
            rows=sys.stdin.buffer.read().decode().splitlines(); r,c=map(int,rows[0].split()); g=rows[1:1+r]
            inf=10**9; dist=[[[inf]*4 for _ in range(c)] for _ in range(r)]; q=deque()
            for z,(dr,dc) in enumerate(((-1,0),(1,0),(0,-1),(0,1))):
                nr,nc=dr,dc
                if 0<=nr<r and 0<=nc<c and g[nr][nc]=='.': dist[nr][nc][z]=0; q.append((nr,nc,z))
            if g[0][0]=='#' or g[-1][-1]=='#': print(-1)
            elif r==1 and c==1: print(0)
            else:
                while q:
                    x,y,d=q.popleft()
                    for nd,(dr,dc) in enumerate(((-1,0),(1,0),(0,-1),(0,1))):
                        nx,ny=x+dr,y+dc
                        cost=d!=nd
                        if 0<=nx<r and 0<=ny<c and g[nx][ny]=='.' and dist[nx][ny][nd]>dist[x][y][d]+cost:
                            dist[nx][ny][nd]=dist[x][y][d]+cost
                            (q.appendleft if cost==0 else q.append)((nx,ny,nd))
                ans=min(dist[-1][-1]); print(ans if ans<inf else -1)
            """,
            [("2 2\n..\n..", "1"), ("2 3\n.#.\n...", "1")],
            ("Track the direction used to enter each cell.",
             "Continuing in that direction costs zero; turning costs one.",
             "Use a deque to process zero-cost transitions before one-cost transitions."),
            "O(RC) time and O(RC) space.", input_format="The first line contains rows R and columns C, followed by R strings of . and #.", constraints=["1 <= R,C <= 1000", "R*C <= 200000"]),
    _record("hard", "edit-distance-operations", "Minimum Character Edits", "dynamic-programming", "Edit Distance",
            "Find the minimum insertions, deletions, or substitutions needed to transform one lowercase string into another.",
            "kitten\nsitting", "3",
            """
            raw=sys.stdin.buffer.read().decode().split("\\n"); a=raw[0]; b=raw[1].rstrip("\\r")
            prev=list(range(len(b)+1))
            for i,x in enumerate(a,1):
                cur=[i]+[0]*len(b)
                for j,y in enumerate(b,1):
                    cur[j]=min(cur[j-1]+1,prev[j]+1,prev[j-1]+(x!=y))
                prev=cur
            print(prev[-1])
            """,
            [("abc\nabc", "0"), ("a\n", "1")],
            ("Let dp[i][j] describe the first i characters and first j characters.",
             "Insertion and deletion each add one operation; substitution may add zero or one.",
             "Only the previous and current rows are needed."),
            "O(len(a)*len(b)) time and O(len(b)) space.", input_format="Two lines contain the source and destination strings, either of which may be empty.", category="patterns"),
    _record("hard", "longest-common-subsequence-length", "Longest Shared Ordered Subsequence", "dynamic-programming", "LCS",
            "Given two strings, find the length of their longest common subsequence; characters must keep their order but need not be adjacent.",
            "abcde\nace", "3",
            """
            a,b=sys.stdin.buffer.read().decode().splitlines()[:2]; prev=[0]*(len(b)+1)
            for x in a:
                cur=[0]
                for j,y in enumerate(b,1): cur.append(prev[j-1]+1 if x==y else max(prev[j],cur[-1]))
                prev=cur
            print(prev[-1])
            """,
            [("abcd\nwxyz", "0"), ("abc\nabc", "3")],
            ("Compare prefixes of the two strings.",
             "Matching final characters extend a shared subsequence.",
             "Otherwise carry forward the better result from omitting one final character."),
            "O(len(a)*len(b)) time and O(len(b)) space.", input_format="Two lines contain the strings to compare.", category="patterns"),
    _record("hard", "minimum-coin-composition", "Minimum Coins for an Exact Amount", "dynamic-programming", "Unbounded Knapsack",
            "Given positive coin denominations and an amount, find the fewest coins needed to make that amount, or -1 if impossible. Each denomination may be reused.",
            "3 11\n1 5 7", "3",
            """
            d=list(map(int,sys.stdin.buffer.read().split())); n,amount=d[:2]; coins=d[2:2+n]
            inf=amount+1; dp=[0]+[inf]*amount
            for x in range(1,amount+1):
                for coin in coins:
                    if coin<=x: dp[x]=min(dp[x],dp[x-coin]+1)
            print(dp[amount] if dp[amount]<inf else -1)
            """,
            [("2 6\n4 3", "2"), ("2 7\n4 6", "-1")],
            ("Build answers from amount zero upward.",
             "For each amount, try using each denomination as the final coin.",
             "An unreachable state stays above the amount bound."),
            "O(amount * n) time and O(amount) space.", input_format="The first line contains denomination count n and amount; the next line contains n coin values.", constraints=["1 <= n <= 100", "0 <= amount <= 100000", "1 <= coin <= 100000"]),
    _record("hard", "decode-digit-message-count", "Count Digit Message Decodings", "dynamic-programming", "One-Dimensional DP",
            "Map digits 1 through 26 to letters. Count ways to decode a non-empty digit string; a leading zero or an invalid zero pairing has no decoding.",
            "1212", "5",
            """
            s=sys.stdin.buffer.read().decode().strip()
            if not s or s[0]=='0': print(0)
            else:
                two=one=1
                for i in range(1,len(s)):
                    cur=(one if s[i]!='0' else 0)
                    if 10<=int(s[i-1:i+1])<=26: cur+=two
                    two,one=one,cur
                print(one)
            """,
            [("226", "3"), ("100", "0")],
            ("A single digit contributes a way unless it is zero.",
             "A valid two-digit code must be between 10 and 26.",
             "Keep counts for prefixes ending one and two positions earlier."),
            "O(n) time and O(1) space.", input_format="One line contains a non-empty string of decimal digits.", category="patterns", constraints=["1 <= string length <= 100000", "The string contains only decimal digits."]),
    _record("hard", "largest-ones-submatrix", "Largest All-Ones Rectangle", "dynamic-programming", "Histogram per Row",
            "A binary matrix is given row by row. Find the area of its largest rectangle consisting only of ones.",
            "4 5\n10100\n10111\n11111\n10010", "6",
            """
            lines=sys.stdin.buffer.read().decode().splitlines(); r,c=map(int,lines[0].split()); h=[0]*c; ans=0
            for row in lines[1:1+r]:
                for j,ch in enumerate(row): h[j]=h[j]+1 if ch=='1' else 0
                st=[]
                for i in range(c+1):
                    cur=h[i] if i<c else 0
                    while st and h[st[-1]]>cur:
                        z=h[st.pop()]; left=st[-1]+1 if st else 0; ans=max(ans,z*(i-left))
                    st.append(i)
            print(ans)
            """,
            [("2 3\n000\n000", "0"), ("2 2\n11\n11", "4")],
            ("Treat each row as the bottom of a histogram.",
             "Accumulate consecutive one-heights column by column.",
             "Apply a monotonic-stack largest-rectangle scan after each row."),
            "O(RC) time and O(C) space.", input_format="The first line contains R and C; the next R lines contain C binary digits.", constraints=["1 <= R,C <= 1000", "R*C <= 200000"]),
    _record("hard", "bipartite-network-check", "Check Whether a Network Can Be Split in Two", "graphs", "Graph Coloring",
            "An undirected graph is bipartite if its vertices can be split into two groups with every edge crossing groups. Print YES or NO.",
            "5 5\n1 2\n2 3\n3 4\n4 5\n5 1", "NO",
            """
            from collections import deque
            d=list(map(int,sys.stdin.buffer.read().split())); n,m=d[:2]; g=[[] for _ in range(n)]
            for i in range(m):
                u,v=d[2+2*i]-1,d[3+2*i]-1; g[u].append(v); g[v].append(u)
            color=[-1]*n; ok=True
            for s in range(n):
                if color[s]>=0: continue
                color[s]=0; q=deque([s])
                while q:
                    u=q.popleft()
                    for v in g[u]:
                        if color[v]<0: color[v]=color[u]^1; q.append(v)
                        elif color[v]==color[u]: ok=False
            print("YES" if ok else "NO")
            """,
            [("3 2\n1 2\n2 3", "YES"), ("3 3\n1 2\n2 3\n3 1", "NO")],
            ("Color one vertex, then require every neighbor to get the opposite color.",
             "Run a traversal from every uncolored vertex to include disconnected components.",
             "A same-color edge proves the graph is not bipartite."),
            "O(V+E) time and O(V+E) space.", input_format="The first line contains n vertices and m edges; each following line is an undirected 1-based edge."),
    _record("hard", "island-components", "Count Land Islands", "graphs", "Grid Flood Fill",
            "A grid uses 1 for land and 0 for water. Count connected land components using four-directional adjacency.",
            "4 5\n11000\n11010\n00100\n00011", "4",
            """
            lines=sys.stdin.buffer.read().decode().splitlines(); r,c=map(int,lines[0].split()); g=[list(x) for x in lines[1:1+r]]
            ans=0
            for i in range(r):
                for j in range(c):
                    if g[i][j]=='1':
                        ans+=1; g[i][j]='0'; q=[(i,j)]
                        for x,y in q:
                            for nx,ny in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
                                if 0<=nx<r and 0<=ny<c and g[nx][ny]=='1': g[nx][ny]='0'; q.append((nx,ny))
            print(ans)
            """,
            [("2 2\n00\n00", "0"), ("3 3\n100\n010\n001", "3")],
            ("Each unvisited land cell begins one island.",
             "Flood-fill its entire four-directional component.",
             "Mark cells when adding them so they are not queued twice."),
            "O(RC) time and O(RC) space.", input_format="The first line contains R and C; each of the next R lines is a string of 0 and 1.", constraints=["1 <= R,C <= 1000", "R*C <= 200000"]),
    _record("hard", "unweighted-route-length", "Shortest Route in an Unweighted Network", "graphs", "Breadth-First Search",
            "Find the minimum number of edges between source s and target t in an undirected graph; vertices are numbered from 1. Print -1 if disconnected.",
            "6 6 1 6\n1 2\n1 3\n2 4\n3 5\n4 6\n5 6", "3",
            """
            from collections import deque
            d=list(map(int,sys.stdin.buffer.read().split())); n,m,s,t=d[:4]; g=[[] for _ in range(n)]
            for i in range(m):
                u,v=d[4+2*i]-1,d[5+2*i]-1; g[u].append(v); g[v].append(u)
            dist=[-1]*n; dist[s-1]=0; q=deque([s-1])
            while q:
                u=q.popleft()
                for v in g[u]:
                    if dist[v]<0: dist[v]=dist[u]+1; q.append(v)
            print(dist[t-1])
            """,
            [("3 1 1 3\n1 2", "-1"), ("4 4 2 2\n1 2\n2 3\n3 4\n4 1", "0")],
            ("Breadth-first search visits vertices in increasing path length.",
             "Record a vertex's distance when it is first discovered.",
             "An unvisited target remains at distance -1."),
            "O(V+E) time and O(V+E) space.", input_format="The first line contains n, m, source s, target t; each of the next m lines contains an undirected edge."),
    _record("hard", "course-order-feasibility", "Can Every Task Be Scheduled?", "graphs", "Topological Sort",
            "There are n tasks and directed prerequisite edges u to v. Print YES if all tasks can be ordered so every prerequisite comes first, otherwise NO.",
            "4 3\n1 2\n1 3\n3 4", "YES",
            """
            from collections import deque
            d=list(map(int,sys.stdin.buffer.read().split())); n,m=d[:2]; g=[[] for _ in range(n)]; indeg=[0]*n
            for i in range(m):
                u,v=d[2+2*i]-1,d[3+2*i]-1; g[u].append(v); indeg[v]+=1
            q=deque(i for i,x in enumerate(indeg) if x==0); count=0
            while q:
                u=q.popleft(); count+=1
                for v in g[u]:
                    indeg[v]-=1
                    if indeg[v]==0:q.append(v)
            print("YES" if count==n else "NO")
            """,
            [("3 3\n1 2\n2 3\n3 1", "NO"), ("3 0", "YES")],
            ("A directed cycle prevents a valid prerequisite order.",
             "Start with all vertices whose indegree is zero.",
             "If the process removes every vertex, the graph is acyclic."),
            "O(V+E) time and O(V+E) space.", input_format="The first line contains n tasks and m directed edges; each next line is prerequisite u followed by task v."),
    _record("hard", "nonnegative-network-distance", "Shortest Weighted Network Distance", "graphs", "Dijkstra",
            "Given a connected or disconnected undirected graph with nonnegative edge weights, print the shortest distance from vertex 1 to vertex n, or -1.",
            "5 6\n1 2 4\n1 3 2\n3 2 1\n2 4 5\n3 4 8\n4 5 2", "10",
            """
            import heapq
            d=list(map(int,sys.stdin.buffer.read().split())); n,m=d[:2]; g=[[] for _ in range(n)]
            for i in range(m):
                u,v,w=d[2+3*i:5+3*i]; u-=1; v-=1; g[u].append((v,w)); g[v].append((u,w))
            dist=[10**30]*n; dist[0]=0; h=[(0,0)]
            while h:
                du,u=heapq.heappop(h)
                if du!=dist[u]:continue
                for v,w in g[u]:
                    if du+w<dist[v]:dist[v]=du+w; heapq.heappush(h,(dist[v],v))
            print(dist[-1] if dist[-1]<10**30 else -1)
            """,
            [("3 1\n1 2 7", "-1"), ("2 1\n1 2 0", "0")],
            ("Maintain the best known distance for each vertex.",
             "Always expand the smallest tentative distance from a min-heap.",
             "Ignore heap entries that are no longer the best known distance."),
            "O((V+E) log V) time and O(V+E) space.", input_format="The first line contains n vertices and m edges; each following line contains u, v, and nonnegative weight w.", constraints=["1 <= n <= 200000", "0 <= w <= 10^9"]),
    _record("hard", "tree-diameter-edges", "Tree Diameter in Edge Count", "trees", "Two Tree Traversals",
            "A tree is given as n-1 undirected edges. Find the maximum number of edges on a path between any two vertices.",
            "6\n1 2\n2 3\n2 4\n4 5\n5 6", "4",
            """
            from collections import deque
            d=list(map(int,sys.stdin.buffer.read().split())); n=d[0]; g=[[] for _ in range(n)]
            for i in range(n-1):
                u,v=d[1+2*i]-1,d[2+2*i]-1; g[u].append(v); g[v].append(u)
            def far(s):
                dist=[-1]*n; dist[s]=0; q=deque([s])
                while q:
                    u=q.popleft()
                    for v in g[u]:
                        if dist[v]<0:dist[v]=dist[u]+1; q.append(v)
                z=max(range(n),key=dist.__getitem__); return z,dist[z]
            x,_=far(0); print(far(x)[1])
            """,
            [("1", "0"), ("4\n1 2\n1 3\n1 4", "2")],
            ("A farthest node from an endpoint of a tree is one endpoint of a diameter.",
             "Run breadth-first search to find a farthest vertex.",
             "Run a second search from that vertex and return its distance."),
            "O(n) time and O(n) space.", input_format="The first line contains n; the next n-1 lines contain 1-based tree edges."),
    _record("hard", "palindromic-subsequence-length", "Longest Palindromic Subsequence", "dynamic-programming", "Interval DP",
            "Find the length of the longest subsequence of a string that reads the same forward and backward.",
            "character", "5",
            """
            s=sys.stdin.buffer.read().decode().rstrip("\\r\\n"); n=len(s); dp=[1]*n
            for i in range(n-1,-1,-1):
                prev=0
                for j in range(i+1,n):
                    old=dp[j]
                    dp[j]=prev+2 if s[i]==s[j] else max(dp[j],dp[j-1])
                    prev=old
            print(dp[-1] if n else 0)
            """,
            [("abc\n", "1"), ("bbbab", "4")],
            ("Use an interval of the string as the dynamic-programming state.",
             "Matching endpoints can surround a palindromic inner subsequence.",
             "When endpoints differ, discard one endpoint and keep the longer result."),
            "O(n^2) time and O(n) space.", input_format="One line contains a string; it may be empty.", category="patterns", constraints=["0 <= string length <= 5000"]),
    _record("hard", "maximum-sum-rising-subsequence", "Maximum-Sum Rising Subsequence", "dynamic-programming", "Quadratic DP",
            "Find the largest possible sum of a strictly increasing subsequence. A subsequence must contain at least one value.",
            "6\n1 101 2 3 100 4", "106",
            """
            d=list(map(int,sys.stdin.buffer.read().split())); n=d[0]; a=d[1:1+n]; dp=a[:]
            for i in range(n):
                for j in range(i):
                    if a[j]<a[i]:dp[i]=max(dp[i],dp[j]+a[i])
            print(max(dp))
            """,
            [("4\n-5 -2 -8 -1", "-1"), ("5\n1 2 3 4 5", "15")],
            ("Each subsequence ending at i can start with a[i] alone.",
             "Extend only from an earlier strictly smaller value.",
             "Take the largest ending-state sum, including negative values."),
            "O(n^2) time and O(n) space.", constraints=["1 <= n <= 5000", "-10^9 <= each value <= 10^9"]),
    _record("hard", "minimum-grid-path-cost", "Minimum Cost Across a Grid", "dynamic-programming", "Grid DP",
            "Each cell has a nonnegative entry cost. Starting at the upper-left cell, move only right or down to the lower-right cell and minimize the sum of visited costs.",
            "3 3\n1 3 1\n1 5 1\n4 2 1", "7",
            """
            lines=sys.stdin.buffer.read().decode().splitlines(); r,c=map(int,lines[0].split()); dp=[10**30]*c
            for i,line in enumerate(lines[1:1+r]):
                row=list(map(int,line.split()))
                for j,x in enumerate(row):
                    if i==0 and j==0:dp[j]=x
                    else:dp[j]=x+min(dp[j],dp[j-1] if j else 10**30)
            print(dp[-1])
            """,
            [("1 1\n9", "9"), ("2 2\n1 2\n3 4", "7")],
            ("The best cost to a cell comes from above or from the left.",
             "Add the cell's own cost after choosing the cheaper predecessor.",
             "A single row of DP values can be updated in place."),
            "O(RC) time and O(C) space.", input_format="The first line contains R and C; the next R lines contain C nonnegative costs.", constraints=["1 <= R,C <= 1000", "R*C <= 200000"]),
    _record("hard", "subset-exact-total", "Can a Subset Reach the Exact Total?", "dynamic-programming", "Subset Sum",
            "Given nonnegative values and target T, print YES if some subset sums exactly to T, otherwise NO. Each value may be used at most once.",
            "6 11\n2 3 7 8 10 1", "YES",
            """
            d=list(map(int,sys.stdin.buffer.read().split())); n,t=d[:2]; a=d[2:2+n]; possible=1; mask=(1<<(t+1))-1
            for x in a:possible=(possible|(possible<<x))&mask
            print("YES" if (possible>>t)&1 else "NO")
            """,
            [("3 7\n2 4 6", "NO"), ("4 0\n3 5 7 9", "YES")],
            ("Track which totals are achievable after processing each value.",
             "A value extends every previously reachable total by that amount.",
             "A bitset stores all reachable totals compactly."),
            "O(n*T / machine-word-size) time and O(T) bits.", input_format="The first line contains n and target T; the next line contains n nonnegative values.", constraints=["1 <= n <= 200000", "0 <= T <= 200000", "0 <= each value <= 200000"]),
    _record("hard", "word-break-count", "Count Segmentations into Dictionary Words", "dynamic-programming", "Prefix DP",
            "Count ways to split a lowercase string into dictionary words. Words may be reused and every character must be covered.",
            "catsanddog 5\ncat cats and sand dog", "2",
            """
            lines=sys.stdin.buffer.read().decode().splitlines(); head=lines[0].split(); s=head[0]; n=int(head[1]); words=set(lines[1].split())
            dp=[0]*(len(s)+1); dp[0]=1; longest=max(map(len,words),default=0)
            for i in range(len(s)):
                if dp[i]:
                    for j in range(i+1,min(len(s),i+longest)+1):
                        if s[i:j] in words:dp[j]+=dp[i]
            print(dp[-1])
            """,
            [("aaaa 2\na aa", "5"), ("catsandog 5\ncat cats and sand dog", "0")],
            ("Let dp[i] count segmentations of the prefix ending at i.",
             "Extend a reachable prefix by each dictionary word starting there.",
             "Only prefixes with a nonzero count need to be explored."),
            "O(L*W) expected time for bounded word lengths; O(L) space.", input_format="First line has lowercase string s and dictionary size n. Second line lists n lowercase words.", category="patterns", constraints=["1 <= len(s) <= 5000", "1 <= n <= 10000"]),
    _record("hard", "minimum-jumps-to-finish", "Minimum Jumps to the Final Marker", "dynamic-programming", "Greedy Reach Frontier",
            "At index i, a[i] is the maximum forward jump length. Find the minimum jumps needed to reach the last index, or -1 if impossible.",
            "6\n2 3 1 1 4 0", "3",
            """
            d=list(map(int,sys.stdin.buffer.read().split())); n=d[0]; a=d[1:1+n]
            if n<=1:print(0)
            else:
                jumps=end=far=0; answer=-1
                for i in range(n-1):
                    far=max(far,i+a[i])
                    if i==end:
                        if far==end:break
                        jumps+=1; end=far
                        if end>=n-1:answer=jumps; break
                print(answer)
            """,
            [("5\n1 0 1 0 0", "-1"), ("4\n3 0 0 0", "1")],
            ("Track the farthest position reachable with the current number of jumps.",
             "When the current frontier is exhausted, commit one jump.",
             "If the frontier cannot move forward, the destination is unreachable."),
            "O(n) time and O(n) input storage."),
    _record("hard", "count-smaller-to-right", "Count Smaller Values to the Right", "sorting-and-intervals", "Fenwick Tree",
            "For each value, count how many later values are strictly smaller than it.",
            "5\n5 2 6 1 3", "3 1 2 0 0",
            """
            d=list(map(int,sys.stdin.buffer.read().split())); n=d[0]; a=d[1:1+n]; vals=sorted(set(a)); rank={v:i+1 for i,v in enumerate(vals)}; bit=[0]*(len(vals)+1); out=[0]*n
            for i in range(n-1,-1,-1):
                x=rank[a[i]]; j=x-1
                while j:out[i]+=bit[j]; j-=j&-j
                j=x
                while j<len(bit):bit[j]+=1; j+=j&-j
            print(*out)
            """,
            [("4\n1 1 1 1", "0 0 0 0"), ("4\n4 3 2 1", "3 2 1 0")],
            ("Process values from right to left so later positions are already stored.",
             "Coordinate-compress values into ordered ranks.",
             "A Fenwick prefix query below the current rank counts strictly smaller values."),
            "O(n log n) time and O(n) space."),
    _record("hard", "minimum-palindrome-cuts", "Minimum Cuts into Palindromes", "dynamic-programming", "Palindrome DP",
            "Split a string into the fewest palindromic substrings and print the number of cuts required.",
            "aab", "1",
            """
            s=sys.stdin.buffer.read().decode().strip(); n=len(s); pal=[[False]*n for _ in range(n)]
            cuts=list(range(n))
            for r in range(n):
                for l in range(r+1):
                    if s[l]==s[r] and (r-l<2 or pal[l+1][r-1]):
                        pal[l][r]=True; cuts[r]=0 if l==0 else min(cuts[r],cuts[l-1]+1)
            print(cuts[-1] if n else 0)
            """,
            [("racecar", "0"), ("abccbc", "2")],
            ("Precompute whether each substring is a palindrome from its inner substring.",
             "For each ending position, consider every palindromic suffix.",
             "A cut is added only when that suffix starts after index zero."),
            "O(n^2) time and O(n^2) space.", input_format="One line contains a lowercase string, which may be empty.", category="patterns", constraints=["0 <= string length <= 3000"]),
    _record("hard", "count-distinct-subsequences", "Count Distinct Subsequences", "dynamic-programming", "Last Occurrence DP",
            "Count distinct subsequences of a lowercase string, including the empty subsequence. The answer fits in a signed 64-bit integer.",
            "aba", "7",
            """
            s=sys.stdin.buffer.read().decode().strip(); dp=[1]; last={}
            for i,ch in enumerate(s):
                val=2*dp[-1]-(dp[last[ch]] if ch in last else 0)
                dp.append(val); last[ch]=i
            print(dp[-1])
            """,
            [("a", "2"), ("aaa", "4")],
            ("Appending a character initially doubles the distinct subsequences.",
             "Repeated characters recreate subsequences that already appeared.",
             "Subtract the count from just before the character's previous occurrence."),
            "O(n) time and O(n) space.", input_format="One line contains a lowercase string.", category="patterns", constraints=["0 <= string length <= 100000"]),
    _record("advanced", "online-range-sum", "Online Point Updates and Range Sums", "segment-trees", "Segment Tree",
            "Maintain an integer array under point assignments and inclusive range-sum queries. Query endpoints are zero-based.",
            "5 4\n2 1 4 3 5\n2 1 3\n1 2 10\n2 0 2\n2 3 4", "8\n13\n8",
            """
            d=list(map(int,sys.stdin.buffer.read().split())); n,q=d[:2]; a=d[2:2+n]; size=1
            while size<n:size*=2
            t=[0]*(2*size)
            for i,x in enumerate(a):t[size+i]=x
            for i in range(size-1,0,-1):t[i]=t[2*i]+t[2*i+1]
            out=[]; p=2+n
            for _ in range(q):
                typ,x,y=d[p:p+3]; p+=3
                if typ==1:
                    i=x; t[size+i]=y; i=(size+i)//2
                    while i:t[i]=t[2*i]+t[2*i+1]; i//=2
                else:
                    l,r=x+size,y+size; ans=0
                    while l<=r:
                        if l%2:ans+=t[l]; l+=1
                        if r%2==0:ans+=t[r]; r-=1
                        l//=2; r//=2
                    out.append(str(ans))
            print("\\n".join(out))
            """,
            [("3 2\n1 2 3\n2 0 2\n1 1 -2", "6"), ("1 1\n9\n2 0 0", "9")],
            ("Build a complete binary tree whose leaves store the array.",
             "Update one leaf and recompute its ancestors.",
             "Decompose a query interval into disjoint tree nodes."),
            "O((n+q) log n) time and O(n) space.", input_format="The first line has n and q, the second has n values, then q commands: `1 i x` assigns index i; `2 l r` queries inclusive sum.", category="dsa", constraints=["1 <= n,q <= 200000", "0 <= indices < n"]),
    _record("advanced", "dynamic-connectivity-queries", "Connectivity After Each Link", "disjoint-sets", "Disjoint Set Union",
            "Process link and connectivity-query commands on n initially separate vertices. Command `1 u v` links vertices; command `2 u v` prints YES if connected, otherwise NO.",
            "5 5\n2 1 5\n1 1 2\n1 2 5\n2 1 5\n2 3 4", "NO\nYES\nNO",
            """
            d=list(map(int,sys.stdin.buffer.read().split())); n,q=d[:2]; parent=list(range(n)); size=[1]*n
            def find(x):
                while parent[x]!=x:parent[x]=parent[parent[x]]; x=parent[x]
                return x
            out=[]; p=2
            for _ in range(q):
                typ,u,v=d[p:p+3]; p+=3; u-=1; v-=1; a=find(u); b=find(v)
                if typ==1:
                    if a!=b:
                        if size[a]<size[b]:a,b=b,a
                        parent[b]=a; size[a]+=size[b]
                else:out.append("YES" if a==b else "NO")
            print("\\n".join(out))
            """,
            [("3 3\n2 1 2\n1 1 2\n2 1 2", "NO\nYES"), ("2 1\n2 2 2", "YES")],
            ("Represent each component by a root parent.",
             "Compress paths during find and attach the smaller tree under the larger.",
             "A query compares the roots without changing connectivity."),
            "O((n+q) alpha(n)) amortized time and O(n) space.", input_format="The first line has n vertices and q commands; each command is type (1 link or 2 query), u, v.", category="dsa", constraints=["1 <= n,q <= 200000"]),
    _record("advanced", "minimum-network-spanning-cost", "Minimum Cable Cost to Connect All Sites", "graphs", "Kruskal MST",
            "Given undirected weighted links between n sites, find the minimum total cost to connect every site, or print -1 if impossible.",
            "4 5\n1 2 4\n1 3 2\n2 3 1\n2 4 5\n3 4 8", "8",
            """
            d=list(map(int,sys.stdin.buffer.read().split())); n,m=d[:2]
            edges=sorted((d[2+3*i+2],d[2+3*i]-1,d[2+3*i+1]-1) for i in range(m))
            par=list(range(n))
            def find(x):
                while par[x]!=x:par[x]=par[par[x]]; x=par[x]
                return x
            cost=used=0
            for w,u,v in edges:
                a,b=find(u),find(v)
                if a!=b:par[a]=b; cost+=w; used+=1
            print(cost if used==n-1 else -1)
            """,
            [("3 1\n1 2 7", "-1"), ("1 0", "0")],
            ("Sort candidate links by increasing cost.",
             "Add a link only when it joins two different components.",
             "A spanning tree uses exactly n - 1 links."),
            "O(E log E) time and O(V+E) space.", input_format="The first line contains n sites and m undirected links; each following line is u, v, cost.", category="dsa", constraints=["1 <= n <= 200000", "0 <= m <= 300000"]),
    _record("advanced", "all-pairs-small-network", "Distances Between Every Pair", "graphs", "Floyd-Warshall",
            "Given a directed weighted graph with nonnegative weights, print the shortest distance from source s to every vertex; print -1 when unreachable.",
            "4 4 1\n1 2 5\n1 3 2\n3 2 1\n2 4 3", "0 3 2 6",
            """
            d=list(map(int,sys.stdin.buffer.read().split())); n,m,s=d[:3]; inf=10**30; a=[[inf]*n for _ in range(n)]
            for i in range(n):a[i][i]=0
            for i in range(m):
                u,v,w=d[3+3*i:6+3*i]; a[u-1][v-1]=min(a[u-1][v-1],w)
            for k in range(n):
                for i in range(n):
                    if a[i][k]<inf:
                        for j in range(n):
                            if a[k][j]<inf:a[i][j]=min(a[i][j],a[i][k]+a[k][j])
            print(*(x if x<inf else -1 for x in a[s-1]))
            """,
            [("3 1 2\n1 3 4", " -1 0 -1".strip()), ("2 2 1\n1 2 2\n2 1 3", "0 2")],
            ("Initialize direct edge distances and zero self-distances.",
             "Try each vertex as an intermediate point for every ordered pair.",
             "Convert the infinity marker to -1 when printing unreachable nodes."),
            "O(V^3) time and O(V^2) space.", input_format="The first line contains n, m, source s; next m lines contain directed edges u, v, weight.", category="dsa", constraints=["1 <= n <= 400", "0 <= m <= 200000", "0 <= weight <= 10^9"]),
    _record("advanced", "rectangle-sum-queries", "Two-Dimensional Prefix Queries", "prefix-sums", "2D Prefix Sum",
            "Given a matrix, answer q inclusive rectangle-sum queries with zero-based coordinates r1 c1 r2 c2.",
            "3 4 2\n1 2 3 4\n5 6 7 8\n9 1 2 3\n0 1 1 2\n0 0 2 3", "18\n51",
            """
            d=list(map(int,sys.stdin.buffer.read().split())); r,c,q=d[:3]; p=3; a=[[0]*(c+1) for _ in range(r+1)]
            for i in range(1,r+1):
                for j in range(1,c+1):
                    x=d[p]; p+=1; a[i][j]=x+a[i-1][j]+a[i][j-1]-a[i-1][j-1]
            out=[]
            for _ in range(q):
                x1,y1,x2,y2=d[p:p+4]; p+=4; x1+=1; y1+=1; x2+=1; y2+=1
                out.append(str(a[x2][y2]-a[x1-1][y2]-a[x2][y1-1]+a[x1-1][y1-1]))
            print("\\n".join(out))
            """,
            [("2 2 1\n1 2\n3 4\n0 0 1 1", "10"), ("1 3 1\n2 -1 5\n0 1 0 2", "4")],
            ("Build a prefix total for every top-left rectangle.",
             "Use inclusion-exclusion to remove the rows and columns before the query.",
             "Convert zero-based input coordinates to the prefix table's one-based indices."),
            "O(RC+q) time and O(RC) space.", input_format="The first line is R C Q; next R lines contain matrix values; then Q lines give r1 c1 r2 c2.", category="patterns", constraints=["1 <= R,C <= 1000", "R*C+Q <= 300000"]),
    _record("advanced", "overlapping-pattern-count", "Count Overlapping Pattern Matches", "strings", "Knuth-Morris-Pratt",
            "Count all occurrences of pattern p in text t, including overlapping matches.",
            "aaaaa\naaa", "3",
            """
            lines=sys.stdin.buffer.read().decode().splitlines(); t,p=lines[0],lines[1]; pi=[0]*len(p)
            for i in range(1,len(p)):
                j=pi[i-1]
                while j and p[i]!=p[j]:j=pi[j-1]
                if p[i]==p[j]:j+=1
                pi[i]=j
            ans=j=0
            for ch in t:
                while j and ch!=p[j]:j=pi[j-1]
                if ch==p[j]:j+=1
                if j==len(p):ans+=1; j=pi[j-1]
            print(ans)
            """,
            [("abc\nx", "0"), ("abababa\naba", "3")],
            ("Precompute the longest proper prefix that is also a suffix for each pattern prefix.",
             "On a mismatch, fall back using that prefix table instead of restarting.",
             "After a full match, fall back to allow overlapping occurrences."),
            "O(len(text)+len(pattern)) time and O(len(pattern)) space.", input_format="Two lines contain non-empty text and pattern over the same alphabet.", category="patterns", constraints=["1 <= len(text),len(pattern) <= 1000000"]),
    _record("advanced", "maximum-xor-pair", "Maximum XOR of Two Values", "bit-manipulation", "Binary Trie",
            "Find the largest bitwise XOR obtainable from any pair of distinct positions in a list of nonnegative integers.",
            "6\n3 10 5 25 2 8", "28",
            """
            d=list(map(int,sys.stdin.buffer.read().split())); n=d[0]; a=d[1:1+n]; ans=0
            for bit in range(31,-1,-1):
                candidate=ans|(1<<bit); prefixes={x>>(bit) for x in a}
                if any(((candidate>>bit)^p) in prefixes for p in prefixes):ans=candidate
            print(ans)
            """,
            [("2\n0 0", "0"), ("4\n1 2 4 8", "12")],
            ("Build the answer from the most significant bit downward.",
             "At each bit, ask whether two prefixes can differ by the candidate mask.",
             "A set of shifted prefixes makes the feasibility check efficient."),
            "O(32n) time and O(n) space.", input_format="The first line contains n; the next line contains n nonnegative 32-bit integers.", category="patterns", constraints=["2 <= n <= 200000", "0 <= each value < 2^32"]),
    _record("advanced", "fast-fibonacci-index", "Large Fibonacci Index", "number-theory", "Fast Doubling",
            "Print the nth Fibonacci number modulo 1,000,000,007, with F(0)=0 and F(1)=1.",
            "10", "55",
            """
            n=int(sys.stdin.buffer.read())
            def fib(k):
                if k==0:return (0,1)
                a,b=fib(k//2); c=a*((2*b-a)%1000000007)%1000000007; e=(a*a+b*b)%1000000007
                return (e,(c+e)%1000000007) if k%2 else (c,e)
            print(fib(n)[0])
            """,
            [("0", "0"), ("100", "687995182")],
            ("Compute the pair F(k), F(k+1) recursively for half the index.",
             "Use doubling identities to obtain the even-index and odd-index terms.",
             "Reduce intermediate products modulo the required modulus."),
            "O(log n) time and O(log n) recursion space.", input_format="One line contains nonnegative integer n.", category="patterns", constraints=["0 <= n <= 10^18"]),
    _record("advanced", "coin-combination-count", "Count Unordered Coin Combinations", "dynamic-programming", "One-Dimensional Knapsack",
            "Count combinations that make amount T using unlimited copies of each distinct coin. Coin order does not matter. Print the result modulo 1,000,000,007.",
            "3 5\n1 2 5", "4",
            """
            d=list(map(int,sys.stdin.buffer.read().split())); n,t=d[:2]; coins=d[2:2+n]; dp=[0]*(t+1); dp[0]=1; mod=1000000007
            for c in coins:
                for x in range(c,t+1):dp[x]=(dp[x]+dp[x-c])%mod
            print(dp[t])
            """,
            [("2 4\n1 2", "3"), ("2 3\n2 4", "0")],
            ("Initialize one way to make amount zero: choose no coins.",
             "Process denominations in a fixed order so permutations are not counted separately.",
             "Update amounts upward to allow repeated use of the current coin."),
            "O(nT) time and O(T) space.", input_format="The first line contains n denominations and target T; the next line contains n distinct positive coin values.", category="patterns", constraints=["1 <= n <= 100", "0 <= T <= 200000"]),
    _record("advanced", "prefix-stream-median", "Median After Every Arrival", "heaps", "Two Heaps",
            "Read a stream of integers and after each arrival print the lower median of all values seen so far.",
            "6\n5 2 9 1 7 3", "5 2 5 2 5 3",
            """
            import heapq
            d=list(map(int,sys.stdin.buffer.read().split())); n=d[0]; low=[]; high=[]; out=[]
            for x in d[1:1+n]:
                if not low or x<=-low[0]:heapq.heappush(low,-x)
                else:heapq.heappush(high,x)
                if len(low)<len(high):heapq.heappush(low,-heapq.heappop(high))
                if len(low)>len(high)+1:heapq.heappush(high,-heapq.heappop(low))
                out.append(str(-low[0]))
            print(" ".join(out))
            """,
            [("4\n8 4 2 6", "8 4 4 4"), ("1\n-9", "-9")],
            ("Keep the lower half in a max-heap and the upper half in a min-heap.",
             "The lower heap may contain one extra value.",
             "Its root is the lower median under this size invariant."),
            "O(n log n) time and O(n) space.", input_format="The first line contains n; the second line contains n integers.", category="dsa"),
    _record("advanced", "range-increment-point-query", "Range Increments with Point Reports", "binary-indexed-tree", "Fenwick Difference",
            "Start with n zeros. Apply commands `1 l r x` to add x on inclusive indices l through r, or `2 i` to print the value at index i. Indices are zero-based.",
            "5 4\n1 1 3 4\n2 2\n1 0 2 -1\n2 2", "4\n3",
            """
            d=list(map(int,sys.stdin.buffer.read().split())); n,q=d[:2]; bit=[0]*(n+2); out=[]; p=2
            def add(i,x):
                i+=1
                while i<len(bit):bit[i]+=x; i+=i&-i
            def pref(i):
                s=0; i+=1
                while i:s+=bit[i]; i-=i&-i
                return s
            for _ in range(q):
                typ=d[p]; p+=1
                if typ==1:
                    l,r,x=d[p:p+3]; p+=3; add(l,x); add(r+1,-x)
                else:
                    i=d[p]; p+=1; out.append(str(pref(i)))
            print("\\n".join(out))
            """,
            [("3 2\n2 1\n1 0 2 5", "0"), ("1 2\n1 0 0 7\n2 0", "7")],
            ("A range increment becomes two boundary changes in a difference array.",
             "A Fenwick tree stores the prefix sum of those changes.",
             "The point value is the prefix sum through its index."),
            "O((n+q) log n) time and O(n) space.", input_format="The first line contains n and q; then q commands are either `1 l r x` or `2 i`.", category="dsa", constraints=["1 <= n,q <= 200000"]),
    _record("advanced", "offline-range-minimum", "Static Range Minimum Queries", "sparse-table", "Sparse Table",
            "Given an immutable array, answer q inclusive range-minimum queries. Endpoints are zero-based.",
            "6 3\n7 2 9 1 5 4\n0 3\n2 5\n4 4", "1\n1\n5",
            """
            d=list(map(int,sys.stdin.buffer.read().split())); n,q=d[:2]; a=d[2:2+n]; p=2+n
            logs=[0]*(n+1)
            for i in range(2,n+1):logs[i]=logs[i//2]+1
            st=[a]
            for j in range(1,logs[n]+1):
                prev=st[-1]; width=1<<j
                st.append([min(prev[i],prev[i+(width>>1)]) for i in range(n-width+1)])
            out=[]
            for _ in range(q):
                l,r=d[p:p+2]; p+=2; j=logs[r-l+1]; w=1<<j
                out.append(str(min(st[j][l],st[j][r-w+1])))
            print("\\n".join(out))
            """,
            [("4 2\n8 6 4 2\n0 1\n1 3", "6\n2"), ("1 1\n-5\n0 0", "-5")],
            ("Precompute minima for intervals whose lengths are powers of two.",
             "Any query interval is covered by two overlapping blocks of the largest fitting power.",
             "The minimum of those two block minima is the query answer."),
            "O(n log n) preprocessing, O(1) per query, O(n log n) space.", input_format="The first line contains n and q; the second has n values, followed by q pairs l r.", category="dsa", constraints=["1 <= n,q <= 200000"]),
    _record("advanced", "strongly-connected-component-count", "Count Strongly Connected Groups", "graphs", "Kosaraju SCC",
            "For a directed graph, count strongly connected components: groups where every vertex can reach every other vertex.",
            "5 5\n1 2\n2 1\n2 3\n3 4\n4 3", "3",
            """
            sys.setrecursionlimit(1000000)
            d=list(map(int,sys.stdin.buffer.read().split())); n,m=d[:2]; g=[[] for _ in range(n)]; rev=[[] for _ in range(n)]
            for i in range(m):
                u,v=d[2+2*i]-1,d[3+2*i]-1; g[u].append(v); rev[v].append(u)
            seen=[False]*n; order=[]
            def dfs(u):
                seen[u]=True
                for v in g[u]:
                    if not seen[v]:dfs(v)
                order.append(u)
            for u in range(n):
                if not seen[u]:dfs(u)
            seen=[False]*n; count=0
            def visit(u):
                seen[u]=True
                for v in rev[u]:
                    if not seen[v]:visit(v)
            for u in reversed(order):
                if not seen[u]:count+=1; visit(u)
            print(count)
            """,
            [("3 3\n1 2\n2 3\n3 1", "1"), ("3 0", "3")],
            ("Run a finishing-time DFS on the original graph.",
             "Reverse all edges and process vertices in decreasing finish time.",
             "Each traversal in the reversed graph discovers one component."),
            "O(V+E) time and O(V+E) space.", input_format="The first line contains n vertices and m directed edges; each following line is u v.", category="dsa", constraints=["1 <= n <= 200000", "0 <= m <= 300000"]),
    _record("advanced", "critical-link-count", "Count Critical Links", "graphs", "Tarjan Bridges",
            "An undirected connected graph is given. A critical link is an edge whose removal increases the number of connected components. Count critical links.",
            "5 5\n1 2\n2 3\n3 1\n3 4\n4 5", "2",
            """
            sys.setrecursionlimit(1000000)
            d=list(map(int,sys.stdin.buffer.read().split())); n,m=d[:2]; g=[[] for _ in range(n)]
            for eid in range(m):
                u,v=d[2+2*eid]-1,d[3+2*eid]-1; g[u].append((v,eid)); g[v].append((u,eid))
            tin=[-1]*n; low=[0]*n; timer=ans=0
            def dfs(u,parent_edge=-1):
                global timer,ans
                tin[u]=low[u]=timer; timer+=1
                for v,eid in g[u]:
                    if eid==parent_edge:continue
                    if tin[v]>=0:low[u]=min(low[u],tin[v])
                    else:
                        dfs(v,eid); low[u]=min(low[u],low[v])
                        if low[v]>tin[u]:ans+=1
            for u in range(n):
                if tin[u]<0:dfs(u)
            print(ans)
            """,
            [("4 3\n1 2\n2 3\n3 4", "3"), ("3 3\n1 2\n2 3\n3 1", "0")],
            ("Assign each vertex a DFS discovery time.",
             "Track the earliest discovery time reachable from a subtree using a back edge.",
             "A tree edge is critical when its child subtree cannot reach the parent or an ancestor."),
            "O(V+E) time and O(V+E) space.", input_format="The first line contains n vertices and m undirected edges; each next line is an edge.", category="dsa", constraints=["1 <= n <= 200000", "0 <= m <= 300000"]),
    _record("advanced", "minimum-hamiltonian-tour", "Minimum Cost Hamiltonian Tour", "dynamic-programming", "Bitmask DP",
            "Given a complete directed cost matrix, find the minimum-cost tour that starts at vertex 0, visits each vertex once, and returns to 0.",
            "4\n0 10 15 20\n5 0 9 10\n6 13 0 12\n8 8 9 0", "35",
            """
            d=list(map(int,sys.stdin.buffer.read().split())); n=d[0]; a=[d[1+i*n:1+(i+1)*n] for i in range(n)]
            size=1<<n; inf=10**30; dp=[[inf]*n for _ in range(size)]; dp[1][0]=0
            for mask in range(size):
                if not mask&1:continue
                for u in range(n):
                    if dp[mask][u]>=inf:continue
                    for v in range(n):
                        if not mask>>v&1:
                            nm=mask|1<<v; dp[nm][v]=min(dp[nm][v],dp[mask][u]+a[u][v])
            full=size-1; print(min(dp[full][u]+a[u][0] for u in range(1,n)))
            """,
            [("2\n0 4\n3 0", "7"), ("3\n0 1 9\n9 0 2\n3 9 0", "6")],
            ("Use a bitmask to represent which vertices have been visited.",
             "Store the cheapest path for each visited set and ending vertex.",
             "After visiting all vertices, add the cost of returning to the start."),
            "O(n^2 * 2^n) time and O(n * 2^n) space.", input_format="The first line contains n; the next n lines contain an n by n cost matrix.", category="dsa", constraints=["2 <= n <= 18", "0 <= each travel cost <= 10^9"]),
    _record("advanced", "matrix-chain-minimum-products", "Optimal Matrix Multiplication Order", "dynamic-programming", "Interval DP",
            "Given matrix dimensions d0..dn, matrix i has size d[i] by d[i+1]. Find the fewest scalar multiplications needed to multiply the full chain.",
            "5\n10 30 5 60 2", "1500",
            """
            d=list(map(int,sys.stdin.buffer.read().split())); n=d[0]-1; a=d[1:]; dp=[[0]*n for _ in range(n)]
            for length in range(2,n+1):
                for i in range(n-length+1):
                    j=i+length-1; dp[i][j]=10**100
                    for k in range(i,j):dp[i][j]=min(dp[i][j],dp[i][k]+dp[k+1][j]+a[i]*a[k+1]*a[j+1])
            print(dp[0][n-1])
            """,
            [("3\n5 10 3", "150"), ("4\n2 3 4 5", "64")],
            ("The final multiplication splits the chain at some intermediate matrix.",
             "Compute optimal costs for shorter intervals first.",
             "Add the left cost, right cost, and scalar cost of combining the two results."),
            "O(n^3) time and O(n^2) space.", input_format="The first line contains dimension count m; the second contains m positive dimensions.", category="patterns", constraints=["2 <= m <= 301", "1 <= each dimension <= 10000"]),
    _record("advanced", "count-n-queens-arrangements", "Count Safe Queen Arrangements", "backtracking", "Bitmask Search",
            "Count arrangements of n queens on an n by n chessboard so no two queens share a row, column, or diagonal.",
            "4", "2",
            """
            n=int(sys.stdin.buffer.read()); full=(1<<n)-1
            def place(cols,left,right):
                if cols==full:return 1
                free=full&~(cols|left|right); ans=0
                while free:
                    bit=free&-free; free-=bit
                    ans+=place(cols|bit,((left|bit)<<1)&full,(right|bit)>>1)
                return ans
            print(place(0,0,0))
            """,
            [("1", "1"), ("2", "0")],
            ("Place one queen per row, so row conflicts are impossible by construction.",
             "Represent occupied columns and diagonals as bit masks.",
             "Try only currently free column bits and recurse to the next row."),
            "O(n!) worst-case time and O(n) recursion space.", input_format="One line contains n.", category="dsa", constraints=["1 <= n <= 14"]),
    _record("advanced", "maximum-schedule-overlap", "Peak Simultaneous Reservations", "sorting-and-intervals", "Sweep Line",
            "Each reservation is a half-open interval [start, end). Find the maximum number of reservations active at once.",
            "5\n1 5\n2 6\n4 7\n6 8\n7 9", "3",
            """
            lines=sys.stdin.buffer.read().splitlines(); n=int(lines[0]); events=[]
            for line in lines[1:n+1]:
                s,e=map(int,line.split()); events.append((s,1)); events.append((e,-1))
            active=best=0
            for _,delta in sorted(events):active+=delta; best=max(best,active)
            print(best)
            """,
            [("3\n0 1\n1 2\n2 3", "1"), ("4\n1 4\n2 3\n3 5\n4 6", "2")],
            ("Convert each interval to a start and end event.",
             "At equal times, process end events before starts for half-open intervals.",
             "Track the largest active count during the sweep."),
            "O(n log n) time and O(n) space.", input_format="The first line contains n; each following line contains start and end of a non-empty half-open interval.", category="patterns", constraints=["1 <= n <= 200000", "0 <= start < end <= 10^9"]),
    _record("advanced", "maximum-bipartite-pairings", "Maximum Compatible Pairings", "graphs", "Augmenting Paths",
            "A bipartite graph has left vertices 1..L and right vertices 1..R. Find the largest set of edges with no shared endpoints.",
            "4 4 5\n1 1\n1 2\n2 2\n3 3\n4 3", "3",
            """
            from collections import deque
            d=list(map(int,sys.stdin.buffer.read().split())); L,R,m=d[:3]; g=[[] for _ in range(L)]
            for i in range(m):g[d[3+2*i]-1].append(d[4+2*i]-1)
            left=[-1]*L; right=[-1]*R; ans=0
            def dfs(u,seen):
                for v in g[u]:
                    if v in seen:continue
                    seen.add(v)
                    if right[v]<0 or dfs(right[v],seen):
                        left[u]=v; right[v]=u; return True
                return False
            for u in range(L):ans+=dfs(u,set())
            print(ans)
            """,
            [("3 2 3\n1 1\n2 1\n3 2", "2"), ("2 2 0", "0")],
            ("Maintain a matching from each side to its current partner.",
             "For a new left vertex, search for a free right vertex.",
             "If a right vertex is occupied, recursively try to reassign its current partner."),
            "O(VE) time for this augmenting-path implementation and O(V+E) space.", input_format="The first line has L, R, and m; each next line is a 1-based compatible left/right pair.", category="dsa", constraints=["1 <= L,R <= 2000", "0 <= m <= 100000"]),
    _record("advanced", "sum-of-subarray-minima", "Sum of Every Segment Minimum", "stacks", "Monotonic Stack Contributions",
            "For every non-empty contiguous subarray, take its minimum; print the sum of those minima modulo 1,000,000,007.",
            "4\n3 1 2 4", "17",
            """
            d=list(map(int,sys.stdin.buffer.read().split())); n=d[0]; a=d[1:1+n]; st=[]; ans=0; mod=1000000007
            for i in range(n+1):
                while st and (i==n or a[st[-1]]>a[i]):
                    j=st.pop(); left=j-(st[-1] if st else -1); right=i-j
                    ans=(ans+a[j]*left*right)%mod
                if i<n:st.append(i)
            print(ans)
            """,
            [("3\n1 1 1", "6"), ("1\n9", "9")],
            ("Assign each subarray minimum to one chosen occurrence, using a consistent tie rule.",
             "For each value, count how many valid starts and ends make it that chosen minimum.",
             "Multiply those counts by the value and sum modulo the modulus."),
            "O(n) time and O(n) space."),
    _record("advanced", "maximum-flow-network", "Maximum Units Through a Network", "graphs", "Edmonds-Karp",
            "A directed capacity network has source 1 and sink n. Find the maximum flow value.",
            "4 5\n1 2 3\n1 3 2\n2 3 1\n2 4 2\n3 4 4", "5",
            """
            from collections import deque
            d=list(map(int,sys.stdin.buffer.read().split())); n,m=d[:2]; cap=[[0]*n for _ in range(n)]; g=[[] for _ in range(n)]
            for i in range(m):
                u,v,c=d[2+3*i:5+3*i]; u-=1; v-=1; cap[u][v]+=c; g[u].append(v); g[v].append(u)
            flow=0
            while True:
                par=[-1]*n; par[0]=0; q=deque([0])
                while q and par[-1]<0:
                    u=q.popleft()
                    for v in g[u]:
                        if par[v]<0 and cap[u][v]>0:par[v]=u; q.append(v)
                if par[-1]<0:break
                add=10**30; v=n-1
                while v: add=min(add,cap[par[v]][v]); v=par[v]
                v=n-1
                while v: u=par[v]; cap[u][v]-=add; cap[v][u]+=add; v=u
                flow+=add
            print(flow)
            """,
            [("2 1\n1 2 7", "7"), ("3 1\n1 2 4", "0")],
            ("Find a source-to-sink path in the residual-capacity graph.",
             "Augment by the smallest residual capacity on that path.",
             "Add reverse residual capacity so later paths can reroute earlier flow."),
            "O(VE^2) time and O(V^2+E) space.", input_format="The first line contains n vertices and m directed edges; each next line is u, v, capacity.", category="dsa", constraints=["2 <= n <= 500", "0 <= m <= 10000"]),
    _record("advanced", "distinct-substring-total", "Count Distinct Substrings", "strings", "Suffix Automaton",
            "Count the number of distinct non-empty substrings of a lowercase string.",
            "ababa", "9",
            """
            s=sys.stdin.buffer.read().decode().strip(); nxt=[{}]; link=[-1]; length=[0]; last=0
            for ch in s:
                cur=len(nxt); nxt.append({}); length.append(length[last]+1); link.append(0); p=last
                while p>=0 and ch not in nxt[p]:nxt[p][ch]=cur; p=link[p]
                if p>=0:
                    q=nxt[p][ch]
                    if length[p]+1==length[q]:link[cur]=q
                    else:
                        clone=len(nxt); nxt.append(nxt[q].copy()); length.append(length[p]+1); link.append(link[q])
                        while p>=0 and nxt[p].get(ch)==q:nxt[p][ch]=clone; p=link[p]
                        link[q]=link[cur]=clone
                last=cur
            print(sum(length[i]-length[link[i]] for i in range(1,len(nxt))))
            """,
            [("a", "1"), ("aaaa", "4")],
            ("A suffix automaton merges end-position-equivalent substrings.",
             "Each newly created state contributes lengths above its suffix-link length.",
             "Clone a state when extending an existing transition would violate the length invariant."),
            "O(n) expected time and O(n) space.", input_format="One line contains a lowercase string.", category="patterns", constraints=["1 <= string length <= 200000"]),
    _record("advanced", "lazy-range-add-range-sum", "Range Adds with Range Sum Queries", "segment-trees", "Lazy Propagation",
            "Maintain an initially zero array. Command `1 l r x` adds x to every inclusive index l..r; command `2 l r` reports the inclusive range sum.",
            "5 4\n1 1 3 4\n2 0 4\n1 2 4 -1\n2 1 3", "12\n10",
            """
            d=list(map(int,sys.stdin.buffer.read().split())); n,q=d[:2]; total=[0]*(4*n); lazy=[0]*(4*n)
            def add(node,l,r,ql,qr,x):
                if ql<=l and r<=qr:total[node]+=(r-l+1)*x; lazy[node]+=x; return
                m=(l+r)//2
                if lazy[node]:
                    x0=lazy[node]; total[node*2]+=(m-l+1)*x0; total[node*2+1]+=(r-m)*x0
                    lazy[node*2]+=x0; lazy[node*2+1]+=x0; lazy[node]=0
                if ql<=m:add(node*2,l,m,ql,qr,x)
                if qr>m:add(node*2+1,m+1,r,ql,qr,x)
                total[node]=total[node*2]+total[node*2+1]
            def query(node,l,r,ql,qr):
                if ql<=l and r<=qr:return total[node]
                m=(l+r)//2
                if lazy[node]:
                    x=lazy[node]; total[node*2]+=(m-l+1)*x; total[node*2+1]+=(r-m)*x
                    lazy[node*2]+=x; lazy[node*2+1]+=x; lazy[node]=0
                ans=0
                if ql<=m:ans+=query(node*2,l,m,ql,qr)
                if qr>m:ans+=query(node*2+1,m+1,r,ql,qr)
                return ans
            out=[]; p=2
            for _ in range(q):
                typ,l,r=d[p:p+3]; p+=3
                if typ==1:x=d[p]; p+=1; add(1,0,n-1,l,r,x)
                else:out.append(str(query(1,0,n-1,l,r)))
            print("\\n".join(out))
            """,
            [("3 2\n1 0 2 5\n2 0 1", "10"), ("1 2\n1 0 0 -3\n2 0 0", "-3")],
            ("Store a segment's sum and a deferred increment for its descendants.",
             "Apply a full-cover update directly and postpone propagation.",
             "Push a pending increment before descending into partial overlaps."),
            "O((n+q) log n) time and O(n) space.", input_format="First line has n and q. Each command is `1 l r x` for inclusive range add or `2 l r` for inclusive sum.", category="dsa", constraints=["1 <= n,q <= 200000"]),
    _record("advanced", "minimum-bottleneck-route", "Route with the Smallest Worst Link", "graphs", "Minimax Dijkstra",
            "Given an undirected weighted graph, find a route from vertex 1 to n that minimizes its largest edge weight. Print -1 if disconnected.",
            "5 6\n1 2 8\n1 3 4\n3 2 5\n2 5 3\n3 4 6\n4 5 2", "5",
            """
            import heapq
            d=list(map(int,sys.stdin.buffer.read().split())); n,m=d[:2]; g=[[] for _ in range(n)]
            for i in range(m):
                u,v,w=d[2+3*i:5+3*i]; u-=1; v-=1; g[u].append((v,w)); g[v].append((u,w))
            inf=10**30; dist=[inf]*n; dist[0]=0; h=[(0,0)]
            while h:
                x,u=heapq.heappop(h)
                if x!=dist[u]:continue
                for v,w in g[u]:
                    cand=max(x,w)
                    if cand<dist[v]:dist[v]=cand; heapq.heappush(h,(cand,v))
            print(dist[-1] if dist[-1]<inf else -1)
            """,
            [("3 1\n1 2 7", "-1"), ("3 2\n1 2 9\n2 3 4", "9")],
            ("For a partial route, its cost is its largest edge so far.",
             "Extending a route takes the maximum of its current cost and the new edge.",
             "Use a min-heap to expand the route with the smallest current bottleneck."),
            "O((V+E) log V) time and O(V+E) space.", input_format="The first line contains n vertices and m undirected edges; each following line gives u, v, and weight.", category="dsa", constraints=["1 <= n <= 200000", "0 <= weight <= 10^9"]),
    _record("advanced", "lowest-common-ancestor-queries", "Lowest Shared Ancestor Queries", "trees", "Binary Lifting",
            "A rooted tree has root 1. For each query u v, report the lowest common ancestor of the two vertices.",
            "7 3\n1 2\n1 3\n2 4\n2 5\n3 6\n6 7\n4 5\n4 7\n2 7", "2\n1\n1",
            """
            from collections import deque
            d=list(map(int,sys.stdin.buffer.read().split())); n,q=d[:2]; g=[[] for _ in range(n)]
            p=2
            for _ in range(n-1):
                u,v=d[p]-1,d[p+1]-1; p+=2; g[u].append(v); g[v].append(u)
            levels=n.bit_length(); up=[[0]*n for _ in range(levels)]; depth=[0]*n; seen=[False]*n; seen[0]=True; que=deque([0])
            while que:
                u=que.popleft()
                for v in g[u]:
                    if not seen[v]:seen[v]=True; up[0][v]=u; depth[v]=depth[u]+1; que.append(v)
            for k in range(1,levels):
                for v in range(n):up[k][v]=up[k-1][up[k-1][v]]
            out=[]
            for _ in range(q):
                a,b=d[p]-1,d[p+1]-1; p+=2
                if depth[a]<depth[b]:a,b=b,a
                delta=depth[a]-depth[b]
                for k in range(levels):
                    if delta>>k&1:a=up[k][a]
                if a!=b:
                    for k in range(levels-1,-1,-1):
                        if up[k][a]!=up[k][b]:a,b=up[k][a],up[k][b]
                    a=up[0][a]
                out.append(str(a+1))
            print("\\n".join(out))
            """,
            [("3 1\n1 2\n1 3\n2 3", "1"), ("1 1\n1 1", "1")],
            ("Store each vertex's ancestors at distances that are powers of two.",
             "Raise the deeper vertex until both vertices have equal depth.",
             "Lift both vertices from large powers downward until their parents match."),
            "O((n+q) log n) time and O(n log n) space.", input_format="The first line has n and q; next n-1 lines are tree edges; final q lines are vertex pairs.", category="dsa", constraints=["1 <= n,q <= 200000"]),
]
