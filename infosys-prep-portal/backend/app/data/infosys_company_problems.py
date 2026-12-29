"""Original Infosys-style coding practice problems; not actual exam questions."""
from __future__ import annotations

from textwrap import dedent
from typing import Any


_TRACKS = {"easy": "se", "medium": "dse", "hard": "dse", "advanced": "sp"}
_CONSTRAINTS = {
    "easy": ["1 <= n <= 200000 unless the statement gives matrix dimensions.", "Input integers fit in signed 64-bit range."],
    "medium": ["Input sizes follow the stated algorithm; quadratic dynamic programs use lengths at most 2000.", "Input integers fit in signed 64-bit range."],
    "hard": ["Input sizes follow the stated algorithm; quadratic and cubic methods use sizes at most 2000 and 500 respectively.", "Input integers fit in signed 64-bit range."],
    "advanced": ["Input sizes follow the stated algorithm; bitmask dynamic programs use n <= 20.", "Input integers fit in signed 64-bit range."],
}


def _record(
    difficulty: str,
    title: str,
    topic: str,
    category: str,
    pattern: str,
    statement: str,
    code: str,
    examples: tuple[tuple[str, str], ...],
    hint: str,
    complexity: str,
) -> dict[str, Any]:
    examples = tuple(
        (source.replace("\\n", "\n"), expected.replace("\\n", "\n"))
        for source, expected in examples
    )
    tests = [(source, expected, index > 0) for index, (source, expected) in enumerate(examples)]
    solution = (
        "import sys\n\n"
        + dedent(code).strip()
        + "\n\nif __name__ == '__main__':\n    solve()\n"
    )
    return {
        "company": "infosys",
        "category": category,
        "track": _TRACKS[difficulty],
        "slug": "company-infosys-" + title.lower().replace(" ", "-"),
        "title": title,
        "topic": topic,
        "difficulty": difficulty,
        "pattern": pattern,
        "statement": statement,
        "input_format": "Input is whitespace-separated and follows the field order described in the statement and sample.",
        "output_format": "Print the requested result; separate sequence values with spaces and separate rows or query answers with newlines.",
        "constraints": list(_CONSTRAINTS[difficulty]),
        "sample_input": examples[0][0],
        "sample_output": examples[0][1],
        "solution": solution,
        "tests": tests,
        "hints": [
            hint,
            "Choose a compact invariant or data structure that captures exactly the information needed for the next step.",
            "Process the input in the chosen order, and check the smallest and largest valid cases.",
        ],
        "complexity": complexity,
    }


COMPANY_PROBLEMS: list[dict[str, Any]] = [
    _record("easy", "Telemetry Best Streak", "arrays", "problem-solving", "Kadane's Algorithm",
        "Given n signed daily deltas, print the greatest sum of any non-empty contiguous streak.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    best = cur = d[1]
    for x in d[2:d[0] + 1]:
        cur = max(x, cur + x)
        best = max(best, cur)
    print(best)""",
        (("5\\n-2 3 -1 4 -5", "6"), ("1\\n-8", "-8"), ("4\\n-4 -2 -7 -1", "-1")),
        "At each position, either extend the current streak or start a new one there.",
        "O(n) time and O(1) extra space."),
    _record("easy", "Circular Shift Log", "arrays", "programming-fundamentals", "Array Rotation",
        "Rotate n integers right by k places and print the resulting sequence. An empty shift leaves the sequence unchanged.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n, k = d[0], d[1]
    a = d[2:2 + n]
    k %= n
    print(*(a[-k:] + a[:-k] if k else a))""",
        (("5 2\\n1 2 3 4 5", "4 5 1 2 3"), ("1 9\\n7", "7"), ("4 0\\n8 3 6 1", "8 3 6 1")),
        "A right rotation only depends on the shift modulo the sequence length.",
        "O(n) time and O(n) output space."),
    _record("easy", "Second Distinct Peak", "arrays", "programming-fundamentals", "Set and Selection",
        "Print the second-largest distinct value among n integers, or NONE if fewer than two distinct values exist.",
        """def solve():
    a = list(map(int, sys.stdin.buffer.read().split()))[1:]
    values = sorted(set(a), reverse=True)
    print(values[1] if len(values) > 1 else "NONE")""",
        (("5\\n4 9 9 2 7", "7"), ("3\\n5 5 5", "NONE"), ("4\\n-1 -8 -3 -2", "-2")),
        "Duplicates must be removed before selecting the value in second place.",
        "O(n log n) time and O(n) space."),
    _record("easy", "Merge Ordered Feeds", "arrays", "dsa", "Two Pointers",
        "Two non-decreasing integer feeds contain n and m values. Merge them into one non-decreasing sequence.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n, m = d[0], d[1]
    a, b = d[2:2+n], d[2+n:2+n+m]
    i = j = 0
    out = []
    while i < n and j < m:
        if a[i] <= b[j]:
            out.append(a[i]); i += 1
        else:
            out.append(b[j]); j += 1
    out.extend(a[i:]); out.extend(b[j:])
    print(*out)""",
        (("3 3\\n1 4 8\\n2 4 9", "1 2 4 4 8 9"), ("0 2\\n\\n-3 5", "-3 5"), ("2 0\\n0 7\\n", "0 7")),
        "Keep one pointer at the first unread item in each feed.",
        "O(n + m) time and O(n + m) output space."),
    _record("easy", "Strict Valley Count", "arrays", "problem-solving", "Array Traversal",
        "Count interior measurements strictly smaller than both immediate neighbors.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    a = d[1:1+d[0]]
    print(sum(a[i] < a[i-1] and a[i] < a[i+1] for i in range(1, len(a)-1)))""",
        (("7\\n5 2 4 1 3 3 6", "2"), ("2\\n1 0", "0"), ("5\\n4 3 2 3 4", "1")),
        "Only positions with two neighbors can qualify, and equality is not enough.",
        "O(n) time and O(n) input storage."),
    _record("easy", "First Unrepeated Tag", "strings", "programming-fundamentals", "Frequency Counting",
        "Given a lowercase tag, print its first character whose total frequency is one, or NONE.",
        """def solve():
    s = sys.stdin.buffer.read().decode().split()[0]
    from collections import Counter
    counts = Counter(s)
    print(next((ch for ch in s if counts[ch] == 1), "NONE"))""",
        (("swiss", "w"), ("aabb", "NONE"), ("zxyx", "z")),
        "Count the whole string first; then scan it in its original order.",
        "O(n) time and O(1) alphabet space."),
    _record("easy", "Alphabetical Frequency Card", "strings", "problem-solving", "Hash Map",
        "For a lowercase word, print each distinct letter in alphabetical order followed by its count, with no separators.",
        """def solve():
    s = sys.stdin.buffer.read().decode().split()[0]
    from collections import Counter
    c = Counter(s)
    print("".join(ch + str(c[ch]) for ch in sorted(c)))""",
        (("banana", "a3b1n2"), ("zz", "z2"), ("cabca", "a2b1c2")),
        "The output order is alphabetical, not the order of first appearance.",
        "O(n + sigma log sigma) time, where sigma is the alphabet size."),
    _record("easy", "Single-Digit Checksum", "math", "programming-fundamentals", "Digit Processing",
        "Repeatedly sum the decimal digits of a non-negative integer until one digit remains; print that digit.",
        """def solve():
    n = int(sys.stdin.buffer.read())
    print(0 if n == 0 else 1 + (n - 1) % 9)""",
        (("9875", "2"), ("0", "0"), ("1000000000000000000", "1")),
        "Each complete group of nine contributes zero modulo nine.",
        "O(1) arithmetic operations and O(1) space."),
    _record("easy", "Paired Gear Sizes", "number-theory", "problem-solving", "GCD and LCM",
        "For two positive gear sizes a and b, print their greatest common divisor and least common multiple.",
        """def solve():
    import math
    a, b = map(int, sys.stdin.buffer.read().split())
    print(math.gcd(a, b), a // math.gcd(a, b) * b)""",
        (("12 18", "6 36"), ("7 13", "1 91"), ("25 5", "5 25")),
        "The product of the two values equals gcd times lcm.",
        "O(log min(a, b)) time and O(1) space."),
    _record("easy", "Exact Square Sensor", "number-theory", "programming-fundamentals", "Integer Arithmetic",
        "Given a non-negative integer x, print YES if it is a perfect square and NO otherwise.",
        """def solve():
    import math
    x = int(sys.stdin.buffer.read())
    r = math.isqrt(x)
    print("YES" if r * r == x else "NO")""",
        (("144", "YES"), ("145", "NO"), ("0", "YES")),
        "Use an integer square root so the decision is exact even for large inputs.",
        "O(log x) time and O(1) space."),
    _record("easy", "Target Pair Audit", "arrays", "dsa", "Complement Counting",
        "Count index pairs i < j whose values sum to target t. Equal values at different indices form a valid pair.",
        """def solve():
    from collections import Counter
    d = list(map(int, sys.stdin.buffer.read().split()))
    n, t = d[0], d[1]
    a = d[2:2+n]
    seen = Counter()
    answer = 0
    for x in a:
        answer += seen[t-x]
        seen[x] += 1
    print(answer)""",
        (("5 6\\n1 5 3 3 2", "2"), ("4 0\\n0 0 0 0", "6"), ("3 20\\n1 2 3", "0")),
        "When processing a value, only earlier complementary values can make a new pair.",
        "O(n) expected time and O(n) space."),
    _record("easy", "Unique Sorted Inventory", "arrays", "programming-fundamentals", "In-Place Deduplication",
        "Given a non-decreasing sequence, remove duplicate values and print the remaining values once each.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    a = d[1:1+d[0]]
    out = []
    for x in a:
        if not out or out[-1] != x:
            out.append(x)
    print(*out)""",
        (("7\\n1 1 2 2 2 5 8", "1 2 5 8"), ("4\\n-2 -2 -2 -2", "-2"), ("3\\n0 1 2", "0 1 2")),
        "Because the input is sorted, duplicates occur next to one another.",
        "O(n) time and O(n) output space."),
    _record("easy", "Bracketed Request Check", "strings", "dsa", "Stack",
        "A request contains only (), [] and {}. Print YES if its brackets are properly nested and matched, otherwise NO.",
        """def solve():
    s = sys.stdin.buffer.read().decode().strip()
    pairs = {')': '(', ']': '[', '}': '{'}
    stack = []
    ok = True
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif not stack or stack.pop() != pairs[ch]:
            ok = False
            break
    print("YES" if ok and not stack else "NO")""",
        (("([]{})", "YES"), (("([)]"), "NO"), ("((())", "NO")),
        "The most recently opened bracket must be the first one closed.",
        "O(n) time and O(n) stack space."),
    _record("easy", "Grid Transpose Print", "matrices", "dsa", "Matrix Traversal",
        "Read an r by c integer grid and print its transpose as c rows, preserving the original values.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    r, c = d[0], d[1]
    a = [d[2+i*c:2+(i+1)*c] for i in range(r)]
    for j in range(c):
        print(*(a[i][j] for i in range(r)))""",
        (("2 3\\n1 2 3\\n4 5 6", "1 4\\n2 5\\n3 6"), ("1 1\\n-7", "-7"), ("3 1\\n2\\n0\\n9", "2 0 9")),
        "A transposed cell at row j, column i was at row i, column j.",
        "O(r*c) time and O(r*c) input storage."),
    _record("easy", "Diagonal Balance", "matrices", "problem-solving", "Matrix Traversal",
        "For an n by n grid, print the absolute difference between its main-diagonal and anti-diagonal sums.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n = d[0]
    a = [d[1+i*n:1+(i+1)*n] for i in range(n)]
    x = sum(a[i][i] for i in range(n))
    y = sum(a[i][n-1-i] for i in range(n))
    print(abs(x-y))""",
        (("3\\n1 2 3\\n4 5 6\\n9 8 7", "4"), ("1\\n-6", "0"), ("2\\n1 2\\n3 4", "0")),
        "For each row, the two diagonal columns are i and n-1-i.",
        "O(n^2) time to read the grid and O(1) extra sum space."),
    _record("easy", "Window Energy Maximum", "arrays", "problem-solving", "Sliding Window",
        "Given n integers and a width k, print the largest sum among all contiguous windows of exactly k elements.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n, k = d[0], d[1]
    a = d[2:2+n]
    total = sum(a[:k])
    best = total
    for i in range(k, n):
        total += a[i] - a[i-k]
        best = max(best, total)
    print(best)""",
        (("6 3\\n2 -1 4 3 -2 5", "6"), ("3 1\\n-4 -2 -7", "-2"), ("4 4\\n1 2 3 4", "10")),
        "Compute the first window once; each next window drops one value and adds one.",
        "O(n) time and O(1) extra space."),
    _record("easy", "Case-Insensitive Vowel Meter", "strings", "programming-fundamentals", "String Scan",
        "Count the English vowels a, e, i, o and u in a token, ignoring letter case.",
        """def solve():
    s = sys.stdin.buffer.read().decode().strip().lower()
    print(sum(ch in "aeiou" for ch in s))""",
        (("Infosys", "2"), ("rhythm", "0"), ("QUEUE", "4")),
        "Normalize the case once and test each character against the five vowels.",
        "O(n) time and O(n) space for the normalized input."),
    _record("easy", "Reverse Word Dispatch", "strings", "programming-fundamentals", "String Processing",
        "Read a line of words separated by spaces and print the words in reverse order, separated by one space.",
        """def solve():
    words = sys.stdin.buffer.read().decode().split()
    print(*reversed(words))""",
        (("deliver every report", "report every deliver"), ("one", "one"), ("red blue green", "green blue red")),
        "Split into words first; reverse the word list rather than reversing characters.",
        "O(n) time and O(n) space."),
    _record("easy", "Digit-Power Badge", "number-theory", "programming-fundamentals", "Digit Processing",
        "Print YES when a non-negative integer equals the sum of each decimal digit raised to the number of digits; otherwise print NO.",
        """def solve():
    s = sys.stdin.buffer.read().decode().strip()
    n = int(s)
    print("YES" if sum(int(ch) ** len(s) for ch in s) == n else "NO")""",
        (("153", "YES"), ("10", "NO"), ("0", "YES")),
        "The exponent is the number of decimal digits, including for a one-digit input.",
        "O(d^2) elementary digit work for d digits."),
    _record("easy", "Leap-Day Span", "math", "programming-fundamentals", "Calendar Arithmetic",
        "Given inclusive years a and b, count leap years using the Gregorian divisibility rule.",
        """def solve():
    a, b = map(int, sys.stdin.buffer.read().split())
    def count(n):
        return n//4 - n//100 + n//400
    print(count(b) - count(a-1))""",
        (("2000 2024", "7"), ("1900 1900", "0"), ("1996 2004", "3")),
        "A year divisible by 100 is excluded unless it is also divisible by 400.",
        "O(1) time and O(1) space."),
    _record("easy", "Best Later Gain", "arrays", "problem-solving", "Running Minimum",
        "Given chronological prices, print the largest later price minus an earlier price; print 0 if no positive gain is possible.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    a = d[1:1+d[0]]
    low, best = a[0], 0
    for x in a[1:]:
        best = max(best, x-low)
        low = min(low, x)
    print(best)""",
        (("6\\n8 2 5 1 9 3", "8"), ("4\\n9 7 4 2", "0"), ("2\\n1 5", "4")),
        "Before evaluating today's sale, retain the smallest price seen earlier.",
        "O(n) time and O(1) extra space."),
    _record("easy", "Longest Gentle Rise", "arrays", "programming-fundamentals", "Run Length",
        "Print the length of the longest contiguous segment that is non-decreasing.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    a = d[1:1+d[0]]
    best = cur = 1
    for i in range(1, len(a)):
        cur = cur + 1 if a[i] >= a[i-1] else 1
        best = max(best, cur)
    print(best)""",
        (("7\\n1 2 2 1 3 4 0", "3"), ("1\\n9", "1"), ("5\\n5 4 3 2 1", "1")),
        "A non-decreasing run continues when the next value is equal or larger.",
        "O(n) time and O(1) extra space."),
    _record("easy", "Missing Zero-Based Ticket", "arrays", "problem-solving", "Arithmetic Invariant",
        "The input has n distinct values selected from 0 through n, with exactly one missing. Print the missing value.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n = d[0]
    print(n*(n+1)//2 - sum(d[1:]))""",
        (("4\\n0 1 3 4", "2"), ("1\\n0", "1"), ("3\\n3 1 0", "2")),
        "Compare the expected sum from zero through n with the observed sum.",
        "O(n) time and O(n) input storage."),
    _record("easy", "First Matching Position", "searching", "dsa", "Binary Search",
        "Given a non-decreasing array and target x, print the zero-based index of its first occurrence, or -1.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n, x = d[0], d[1]
    a = d[2:2+n]
    lo, hi = 0, n
    while lo < hi:
        mid = (lo+hi)//2
        if a[mid] < x:
            lo = mid+1
        else:
            hi = mid
    print(lo if lo < n and a[lo] == x else -1)""",
        (("6 4\\n1 2 4 4 8 9", "2"), ("3 7\\n1 2 3", "-1"), ("1 -5\\n-5", "0")),
        "Search for the first position whose value is at least the target.",
        "O(log n) time and O(1) extra space."),
    _record("easy", "Odd Parcel Total", "arrays", "programming-fundamentals", "Parity",
        "Given n parcel weights, print the sum of weights at odd-numbered positions (positions are 1-based).",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    print(sum(d[1:1+d[0]:2]))""",
        (("5\\n4 7 2 9 3", "9"), ("1\\n-8", "-8"), ("4\\n1 2 3 4", "4")),
        "Odd 1-based positions have even zero-based indices in the parsed list.",
        "O(n) time and O(n) input storage."),

    _record("medium", "Minimum Service Bays", "sorting-and-intervals", "dsa", "Sweep Line",
        "Given n arrival times followed by n departure times for trains, find the minimum number of bays needed so no train waits. An arriving train still needs a bay when its arrival equals another train's departure.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n = d[0]
    arrivals = sorted(d[1:1+n])
    departures = sorted(d[1+n:1+2*n])
    i = j = current = best = 0
    while i < n:
        if arrivals[i] <= departures[j]:
            current += 1
            best = max(best, current)
            i += 1
        else:
            current -= 1
            j += 1
    print(best)""",
        (("3\\n900 940 950\\n910 1200 1120", "2"), ("1\\n5\\n5", "1"), ("3\\n1 2 3\\n4 5 6", "3")),
        "Sort arrivals and departures separately; at equal times, process the departure first.",
        "O(n log n) time and O(n) space."),
    _record("medium", "Longest Distinct Signal", "strings", "dsa", "Sliding Window",
        "For a token string, print the length of its longest substring containing no repeated characters.",
        """def solve():
    s = sys.stdin.buffer.read().decode().split()[0]
    last = {}
    left = best = 0
    for right, ch in enumerate(s):
        if ch in last and last[ch] >= left:
            left = last[ch] + 1
        last[ch] = right
        best = max(best, right-left+1)
    print(best)""",
        (("abcaabcd", "4"), ("aaaa", "1"), ("pwwkew", "3")),
        "When a repeated character appears inside the current window, move its left edge past the prior copy.",
        "O(n) time and O(sigma) space."),
    _record("medium", "Maximum Container Capacity", "arrays", "dsa", "Two Pointers",
        "Given n non-negative vertical heights, choose two positions; their container holds the smaller height times their distance. Print the maximum capacity.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    a = d[1:1+d[0]]
    left, right, best = 0, len(a)-1, 0
    while left < right:
        best = max(best, min(a[left], a[right]) * (right-left))
        if a[left] < a[right]:
            left += 1
        else:
            right -= 1
    print(best)""",
        (("9\\n1 8 6 2 5 4 8 3 7", "49"), ("2\\n3 5", "3"), ("4\\n0 4 4 0", "4")),
        "After evaluating a pair, move the endpoint with the shorter height inward.",
        "O(n) time and O(1) extra space."),
    _record("medium", "Consolidate Maintenance Slots", "sorting-and-intervals", "dsa", "Interval Merge",
        "Given n closed integer intervals, merge every overlapping or touching interval and print the merged intervals in order.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n = d[0]
    intervals = sorted((d[i], d[i+1]) for i in range(1, 2*n+1, 2))
    out = []
    for start, end in intervals:
        if out and start <= out[-1][1] + 1:
            out[-1][1] = max(out[-1][1], end)
        else:
            out.append([start, end])
    for pair in out:
        print(*pair)""",
        (("4\\n1 3\\n2 5\\n8 9\\n10 12", "1 5\\n8 12"), ("1\\n4 4", "4 4"), ("3\\n7 8\\n1 2\\n4 5", "1 2\\n4 5\\n7 8")),
        "Sort by start point, then compare each interval with the last merged interval.",
        "O(n log n) time and O(n) space."),
    _record("medium", "Kth Combined Reading", "searching", "dsa", "Heap Merge",
        "Two sorted integer lists have lengths n and m. For a 1-based rank k, print the kth smallest value in their combined multiset.",
        """def solve():
    import heapq
    d = list(map(int, sys.stdin.buffer.read().split()))
    n, m, k = d[:3]
    a, b = d[3:3+n], d[3+n:3+n+m]
    h = []
    if n: heapq.heappush(h, (a[0], 0, 0))
    if m: heapq.heappush(h, (b[0], 1, 0))
    for _ in range(k):
        value, which, i = heapq.heappop(h)
        if which == 0 and i+1 < n: heapq.heappush(h, (a[i+1], 0, i+1))
        if which == 1 and i+1 < m: heapq.heappush(h, (b[i+1], 1, i+1))
    print(value)""",
        (("3 3 4\\n1 4 8\\n2 5 9", "5"), ("1 2 1\\n-3\\n0 4", "-3"), ("2 2 4\\n1 7\\n2 9", "9")),
        "A min-heap can expose the next unread value from either sorted list.",
        "O(k log 2) time and O(1) heap space."),
    _record("medium", "Fewest Coin Tokens", "dynamic-programming", "dsa", "Unbounded Dynamic Programming",
        "Given coin denominations and a non-negative amount, print the fewest coins needed to form it, or -1 if impossible. Coins may be reused.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n, amount = d[0], d[1]
    coins = d[2:2+n]
    dp = [0] + [amount+1] * amount
    for value in range(1, amount+1):
        for coin in coins:
            if coin <= value:
                dp[value] = min(dp[value], dp[value-coin]+1)
    print(dp[amount] if dp[amount] <= amount else -1)""",
        (("3 11\\n1 5 7", "3"), ("2 3\\n2 4", "-1"), ("1 0\\n9", "0")),
        "Let dp[x] be the minimum number of coins required to make amount x.",
        "O(amount * n) time and O(amount) space."),
    _record("medium", "Blocked Grid Route Count", "dynamic-programming", "dsa", "Grid Dynamic Programming",
        "An r by c grid uses 0 for open and 1 for blocked cells. Count paths from the top-left to bottom-right using only right and down moves; print the count.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    r, c = d[:2]
    grid = [d[2+i*c:2+(i+1)*c] for i in range(r)]
    dp = [0]*c
    dp[0] = int(grid[0][0] == 0)
    for row in grid:
        for j, cell in enumerate(row):
            if cell:
                dp[j] = 0
            elif j:
                dp[j] += dp[j-1]
    print(dp[-1])""",
        (("3 3\\n0 0 0\\n0 1 0\\n0 0 0", "2"), ("1 1\\n0", "1"), ("2 2\\n1 0\\n0 0", "0")),
        "For each open cell, paths arrive from above and from the left.",
        "O(r*c) time and O(c) extra space."),
    _record("medium", "Multiplication Exclusion", "arrays", "dsa", "Prefix and Suffix Products",
        "For each value in an integer array, print the product of every other value without using division.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    a = d[1:1+d[0]]
    out = [1]*len(a)
    prefix = 1
    for i, x in enumerate(a):
        out[i] = prefix
        prefix *= x
    suffix = 1
    for i in range(len(a)-1, -1, -1):
        out[i] *= suffix
        suffix *= a[i]
    print(*out)""",
        (("4\\n1 2 3 4", "24 12 8 6"), ("3\\n0 2 3", "6 0 0"), ("1\\n-5", "1")),
        "Store the product strictly to each position's left, then multiply by the product on its right.",
        "O(n) time and O(n) output space."),
    _record("medium", "Clockwise Grid Turn", "matrices", "dsa", "Matrix Transformation",
        "Rotate an n by n matrix 90 degrees clockwise and print the rotated rows.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n = d[0]
    a = [d[1+i*n:1+(i+1)*n] for i in range(n)]
    for j in range(n):
        print(*(a[n-1-i][j] for i in range(n)))""",
        (("2\\n1 2\\n3 4", "3 1\\n4 2"), ("1\\n9", "9"), ("3\\n1 2 3\\n4 5 6\\n7 8 9", "7 4 1\\n8 5 2\\n9 6 3")),
        "In the rotated grid, output row j is column j of the original read bottom-to-top.",
        "O(n^2) time and O(n^2) input storage."),
    _record("medium", "Negative-Safe Sum Counter", "arrays", "dsa", "Prefix Sum and Hashing",
        "Count non-empty contiguous subarrays whose sum equals target t. Values may be negative.",
        """def solve():
    from collections import Counter
    d = list(map(int, sys.stdin.buffer.read().split()))
    n, target = d[:2]
    counts = Counter({0: 1})
    prefix = answer = 0
    for x in d[2:2+n]:
        prefix += x
        answer += counts[prefix-target]
        counts[prefix] += 1
    print(answer)""",
        (("5 3\\n1 2 1 -1 3", "5"), ("3 0\\n0 0 0", "6"), ("4 8\\n-2 1 3 2", "0")),
        "A subarray ending here has target sum when an earlier prefix equals current_prefix minus target.",
        "O(n) expected time and O(n) space."),
    _record("medium", "Shortest Undirected Route", "graphs", "dsa", "Breadth-First Search",
        "An undirected unweighted graph has vertices 1 through n and m edges. Print the fewest edges from vertex 1 to n, or -1 if unreachable.",
        """def solve():
    from collections import deque
    d = list(map(int, sys.stdin.buffer.read().split()))
    n, m = d[:2]
    graph = [[] for _ in range(n)]
    for i in range(m):
        u, v = d[2+2*i]-1, d[3+2*i]-1
        graph[u].append(v); graph[v].append(u)
    dist = [-1]*n
    dist[0] = 0
    q = deque([0])
    while q:
        u = q.popleft()
        for v in graph[u]:
            if dist[v] < 0:
                dist[v] = dist[u]+1
                q.append(v)
    print(dist[-1])""",
        (("5 5\\n1 2\\n2 3\\n1 4\\n4 5\\n3 5", "2"), ("1 0", "0"), ("3 1\\n1 2", "-1")),
        "Breadth-first search visits every vertex in increasing distance from the source.",
        "O(n + m) time and O(n + m) space."),
    _record("medium", "Smallest Covering Fragment", "strings", "dsa", "Sliding Window",
        "Given source string s and target string t, print the shortest substring of s containing every target character with multiplicity. Print NONE if impossible; ties use the earliest substring.",
        """def solve():
    from collections import Counter
    s, t = sys.stdin.buffer.read().decode().split()
    need = Counter(t)
    have = Counter()
    formed = left = 0
    best = (len(s)+1, 0, 0)
    for right, ch in enumerate(s):
        have[ch] += 1
        if have[ch] == need[ch]:
            formed += 1
        while formed == len(need):
            if right-left+1 < best[0]:
                best = (right-left+1, left, right+1)
            old = s[left]
            have[old] -= 1
            if have[old] < need[old]:
                formed -= 1
            left += 1
    print(s[best[1]:best[2]] if best[0] <= len(s) else "NONE")""",
        (("ADOBECODEBANC ABC", "BANC"), ("a a", "a"), ("ab z", "NONE")),
        "Grow the right edge until all required counts are met, then shrink the left edge while valid.",
        "O(|s| + |t|) time and O(sigma) space."),
    _record("medium", "Most Frequent Event Codes", "strings", "problem-solving", "Frequency Map and Sorting",
        "Given n lowercase event codes and integer k, print the k most frequent codes ordered by descending frequency, then alphabetically.",
        """def solve():
    from collections import Counter
    d = sys.stdin.buffer.read().decode().split()
    n, k = int(d[0]), int(d[1])
    counts = Counter(d[2:2+n])
    print(*sorted(counts, key=lambda x: (-counts[x], x))[:k])""",
        (("6 2\\napi db api cache db api", "api db"), ("3 1\\nz a z", "z"), ("4 3\\nb a c d", "a b c")),
        "Count each code once, then use frequency descending and code ascending as a combined sort key.",
        "O(n + u log u) time and O(u) space for u distinct codes."),
    _record("medium", "Address Format Verifier", "strings", "programming-fundamentals", "Parsing and Validation",
        "Print YES if a token is a valid dotted-decimal IPv4 address: four decimal parts, each 0..255, with no leading zero unless the part is 0.",
        """def solve():
    s = sys.stdin.buffer.read().decode().strip()
    parts = s.split(".")
    ok = len(parts) == 4
    for p in parts:
        ok = ok and p.isdigit() and (p == "0" or not p.startswith("0")) and int(p) <= 255
    print("YES" if ok else "NO")""",
        (("192.168.1.10", "YES"), ("256.1.1.1", "NO"), ("01.2.3.4", "NO")),
        "Split into exactly four parts and validate each part's characters, canonical spelling, and range.",
        "O(L) time and O(L) space for address length L."),
    _record("medium", "Shared Prefix Directory", "strings", "dsa", "Prefix Comparison",
        "Given n lowercase identifiers, print their longest common prefix, or NONE if they share no first character.",
        """def solve():
    d = sys.stdin.buffer.read().decode().split()
    n = int(d[0])
    words = d[1:1+n]
    prefix = words[0]
    for word in words[1:]:
        i = 0
        while i < min(len(prefix), len(word)) and prefix[i] == word[i]:
            i += 1
        prefix = prefix[:i]
    print(prefix if prefix else "NONE")""",
        (("3\\ninfosys info inside", "in"), ("2\\nalpha beta", "NONE"), ("1\\nportal", "portal")),
        "The common prefix can only shrink as each new identifier is compared.",
        "O(total characters) time and O(L) extra space."),
    _record("medium", "Two-Trade Portfolio", "arrays", "dsa", "Dynamic Programming",
        "Given daily prices, print the maximum profit from at most two non-overlapping buy-then-sell transactions.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    a = d[1:1+d[0]]
    buy1 = buy2 = -10**30
    sell1 = sell2 = 0
    for price in a:
        buy1 = max(buy1, -price)
        sell1 = max(sell1, buy1+price)
        buy2 = max(buy2, sell1-price)
        sell2 = max(sell2, buy2+price)
    print(sell2)""",
        (("6\\n3 3 5 0 0 3", "5"), ("4\\n9 7 4 2", "0"), ("5\\n1 2 3 4 5", "4")),
        "Maintain the best state after buying or selling the first and second time.",
        "O(n) time and O(1) extra space."),
    _record("medium", "Common Subsequence Length", "dynamic-programming", "dsa", "Two-Row Dynamic Programming",
        "Given two tokens, print the length of their longest common subsequence; characters need not be adjacent.",
        """def solve():
    a, b = sys.stdin.buffer.read().decode().split()
    dp = [0]*(len(b)+1)
    for x in a:
        prev = 0
        for j, y in enumerate(b, 1):
            old = dp[j]
            dp[j] = prev+1 if x == y else max(dp[j], dp[j-1])
            prev = old
    print(dp[-1])""",
        (("abcde ace", "3"), ("abc def", "0"), ("aaaa aa", "2")),
        "When characters match, extend the best subsequence from the preceding prefixes; otherwise drop one side.",
        "O(|a|*|b|) time and O(|b|) space."),
    _record("medium", "Minimum Edit Repairs", "dynamic-programming", "dsa", "Edit Distance",
        "Find the minimum insertions, deletions, and substitutions needed to transform one token into another.",
        """def solve():
    a, b = sys.stdin.buffer.read().decode().split()
    dp = list(range(len(b)+1))
    for i, x in enumerate(a, 1):
        row = [i] + [0]*len(b)
        for j, y in enumerate(b, 1):
            row[j] = dp[j-1] if x == y else 1+min(dp[j], row[j-1], dp[j-1])
        dp = row
    print(dp[-1])""",
        (("kitten sitting", "3"), ("same same", "0"), ("a abc", "2")),
        "For each pair of prefixes, consider matching, deleting, inserting, or replacing the final character.",
        "O(|a|*|b|) time and O(|b|) space."),
    _record("medium", "Island District Count", "graphs", "dsa", "Flood Fill",
        "An r by c grid contains 1 for land and 0 for water. Count four-directionally connected land components.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    r, c = d[:2]
    a = [d[2+i*c:2+(i+1)*c] for i in range(r)]
    seen = [[False]*c for _ in range(r)]
    count = 0
    for i in range(r):
        for j in range(c):
            if a[i][j] and not seen[i][j]:
                count += 1
                stack = [(i, j)]; seen[i][j] = True
                while stack:
                    x, y = stack.pop()
                    for nx, ny in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                        if 0 <= nx < r and 0 <= ny < c and a[nx][ny] and not seen[nx][ny]:
                            seen[nx][ny] = True; stack.append((nx, ny))
    print(count)""",
        (("4 5\\n1 1 0 0 0\\n1 0 0 1 1\\n0 0 0 0 1\\n1 0 1 0 0", "4"), ("1 3\\n0 0 0", "0"), ("2 2\\n1 1\\n1 1", "1")),
        "Start a flood fill at each land cell that has not already been visited.",
        "O(r*c) time and O(r*c) space."),
    _record("medium", "Profit-Weighted Sessions", "dynamic-programming", "dsa", "Weighted Interval Scheduling",
        "Each of n sessions has start, finish, and profit. Select non-overlapping sessions to maximize total profit; touching endpoints are allowed.",
        """def solve():
    from bisect import bisect_right
    d = list(map(int, sys.stdin.buffer.read().split()))
    n = d[0]
    jobs = sorted((d[i], d[i+1], d[i+2]) for i in range(1, 3*n+1, 3))
    ends = [job[1] for job in jobs]
    dp = [0]
    for i, (start, end, profit) in enumerate(jobs):
        prior = bisect_right(ends, start, 0, i)
        dp.append(max(dp[-1], profit + dp[prior]))
    print(dp[-1])""",
        (("4\\n1 3 5\\n2 5 6\\n4 6 5\\n6 7 4", "14"), ("1\\n0 2 7", "7"), ("3\\n1 2 -1\\n2 3 4\\n3 4 5", "9")),
        "Sort by finish time and use binary search to find the last compatible session.",
        "O(n log n) time and O(n) space."),
    _record("medium", "Digit Message Decodings", "dynamic-programming", "dsa", "One-Dimensional Dynamic Programming",
        "Digits 1..26 encode A..Z. Count ways to decode a non-empty digit string; a leading zero or an invalid zero placement contributes zero.",
        """def solve():
    s = sys.stdin.buffer.read().decode().strip()
    if not s or s[0] == "0":
        print(0); return
    prev2, prev1 = 1, 1
    for i in range(1, len(s)):
        cur = (prev1 if s[i] != "0" else 0)
        pair = int(s[i-1:i+1])
        if 10 <= pair <= 26:
            cur += prev2
        prev2, prev1 = prev1, cur
    print(prev1)""",
        (("226", "3"), ("06", "0"), ("10", "1")),
        "At each digit, count a one-digit decode and, when valid, a two-digit decode.",
        "O(n) time and O(1) extra space."),
    _record("medium", "Weighted Network Delay", "graphs", "dsa", "Dijkstra's Algorithm",
        "A directed graph has positive edge weights and vertices 1..n. Print the shortest distance from 1 to n, or -1 if unreachable.",
        """def solve():
    import heapq
    d = list(map(int, sys.stdin.buffer.read().split()))
    n, m = d[:2]
    g = [[] for _ in range(n)]
    for i in range(m):
        u, v, w = d[2+3*i:5+3*i]
        g[u-1].append((v-1, w))
    dist = [10**30]*n; dist[0] = 0
    heap = [(0, 0)]
    while heap:
        cost, u = heapq.heappop(heap)
        if cost != dist[u]: continue
        for v, w in g[u]:
            if cost+w < dist[v]:
                dist[v] = cost+w
                heapq.heappush(heap, (dist[v], v))
    print(dist[-1] if dist[-1] < 10**30 else -1)""",
        (("4 5\\n1 2 4\\n1 3 1\\n3 2 1\\n2 4 1\\n3 4 8", "3"), ("1 0", "0"), ("3 1\\n1 2 5", "-1")),
        "Use a min-priority queue and discard entries that are no longer the best known distance.",
        "O((n + m) log n) time and O(n + m) space."),
    _record("medium", "Circular Peak Energy", "arrays", "dsa", "Maximum Subarray",
        "For a circular integer array, print the largest sum of a non-empty contiguous segment, which may wrap around the end.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    a = d[1:1+d[0]]
    total = sum(a)
    def kadane(values):
        cur = best = values[0]
        for x in values[1:]:
            cur = max(x, cur+x); best = max(best, cur)
        return best
    normal = kadane(a)
    if normal < 0:
        print(normal)
    else:
        print(max(normal, total+kadane([-x for x in a])))""",
        (("3\\n5 -3 5", "10"), ("3\\n-4 -2 -7", "-2"), ("4\\n1 2 3 4", "10")),
        "A wrapping optimum is the total sum minus the minimum-sum non-empty segment.",
        "O(n) time and O(1) extra space."),
    _record("medium", "Divisible Segment Counter", "arrays", "dsa", "Prefix Remainders",
        "Count non-empty contiguous subarrays whose sum is divisible by positive integer k.",
        """def solve():
    from collections import Counter
    d = list(map(int, sys.stdin.buffer.read().split()))
    n, k = d[:2]
    counts = Counter({0: 1})
    rem = answer = 0
    for x in d[2:2+n]:
        rem = (rem+x) % k
        answer += counts[rem]
        counts[rem] += 1
    print(answer)""",
        (("6 5\\n4 5 0 -2 -3 1", "7"), ("3 3\\n1 2 3", "3"), ("2 7\\n1 1", "0")),
        "Two prefix sums with the same remainder differ by a multiple of k.",
        "O(n) expected time and O(k) worst-case remainder storage."),
    _record("medium", "Spiral Audit Trail", "matrices", "dsa", "Boundary Traversal",
        "Print all entries of an r by c matrix in clockwise spiral order, starting at the top-left.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    r, c = d[:2]
    a = [d[2+i*c:2+(i+1)*c] for i in range(r)]
    top, bottom, left, right = 0, r-1, 0, c-1
    out = []
    while top <= bottom and left <= right:
        out.extend(a[top][left:right+1]); top += 1
        for i in range(top, bottom+1): out.append(a[i][right])
        right -= 1
        if top <= bottom:
            out.extend(reversed(a[bottom][left:right+1])); bottom -= 1
        if left <= right:
            for i in range(bottom, top-1, -1): out.append(a[i][left])
            left += 1
    print(*out)""",
        (("3 3\\n1 2 3\\n4 5 6\\n7 8 9", "1 2 3 6 9 8 7 4 5"), ("1 4\\n2 3 4 5", "2 3 4 5"), ("2 1\\n8\\n9", "8 9")),
        "After each edge, move that boundary inward and avoid revisiting a collapsed row or column.",
        "O(r*c) time and O(r*c) output space."),

    _record("hard", "Route with One Free Link", "graphs", "dsa", "Dijkstra on Expanded States",
        "An undirected graph has positive weighted edges. Find the cheapest route from 1 to n if at most one edge may be traversed for free; print -1 if unreachable.",
        """def solve():
    import heapq
    d = list(map(int, sys.stdin.buffer.read().split()))
    n, m = d[:2]
    g = [[] for _ in range(n)]
    for i in range(m):
        u, v, w = d[2+3*i:5+3*i]
        g[u-1].append((v-1, w)); g[v-1].append((u-1, w))
    dist = [[10**30]*2 for _ in range(n)]
    dist[0][0] = 0; heap = [(0, 0, 0)]
    while heap:
        cost, u, used = heapq.heappop(heap)
        if cost != dist[u][used]: continue
        for v, w in g[u]:
            for state, extra in ((used, w), (1, 0) if not used else (used, w)):
                new = cost+extra
                if new < dist[v][state]:
                    dist[v][state] = new
                    heapq.heappush(heap, (new, v, state))
    answer = min(dist[-1])
    print(answer if answer < 10**30 else -1)""",
        (("4 4\\n1 2 8\\n2 4 8\\n1 3 2\\n3 4 20", "2"), ("1 0", "0"), ("3 1\\n1 2 4", "-1")),
        "Treat whether the free edge has been used as part of the search state.",
        "O((n + m) log n) time and O(n + m) space."),
    _record("hard", "Count Longest Rising Subsequences", "dynamic-programming", "dsa", "Sequence Dynamic Programming",
        "Count index-distinct longest strictly increasing subsequences in an integer sequence. Print the count modulo 1000000007.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    a = d[1:1+d[0]]
    n = len(a); length = [1]*n; ways = [1]*n
    for i in range(n):
        for j in range(i):
            if a[j] < a[i]:
                if length[j]+1 > length[i]:
                    length[i], ways[i] = length[j]+1, ways[j]
                elif length[j]+1 == length[i]:
                    ways[i] = (ways[i]+ways[j]) % 1000000007
    longest = max(length)
    print(sum(ways[i] for i in range(n) if length[i] == longest) % 1000000007)""",
        (("5\\n1 3 2 4 5", "2"), ("4\\n4 3 2 1", "4"), ("3\\n2 2 2", "3")),
        "For each ending index, keep both the best subsequence length and the number of ways to reach it.",
        "O(n^2) time and O(n) space."),
    _record("hard", "Minimum Palindrome Cuts", "dynamic-programming", "dsa", "Palindrome Dynamic Programming",
        "Find the minimum number of cuts needed to split a non-empty lowercase string into palindromic pieces.",
        """def solve():
    s = sys.stdin.buffer.read().decode().strip()
    n = len(s)
    pal = [[False]*n for _ in range(n)]
    cuts = [0]*n
    for end in range(n):
        cuts[end] = end
        for start in range(end+1):
            if s[start] == s[end] and (end-start < 2 or pal[start+1][end-1]):
                pal[start][end] = True
                cuts[end] = 0 if start == 0 else min(cuts[end], cuts[start-1]+1)
    print(cuts[-1])""",
        (("aab", "1"), ("racecar", "0"), ("abacdc", "1")),
        "Precompute whether each substring is a palindrome, then extend the best partition ending earlier.",
        "O(n^2) time and O(n^2) space."),
    _record("hard", "Strongly Connected Service Groups", "graphs", "dsa", "Kosaraju's Algorithm",
        "Given a directed graph on vertices 1..n, print the number of strongly connected components.",
        """def solve():
    import sys
    sys.setrecursionlimit(1000000)
    d = list(map(int, sys.stdin.buffer.read().split()))
    n, m = d[:2]; g = [[] for _ in range(n)]; rev = [[] for _ in range(n)]
    for i in range(m):
        u, v = d[2+2*i]-1, d[3+2*i]-1
        g[u].append(v); rev[v].append(u)
    seen = [False]*n; order = []
    def first(u):
        seen[u] = True
        for v in g[u]:
            if not seen[v]: first(v)
        order.append(u)
    for u in range(n):
        if not seen[u]: first(u)
    seen = [False]*n; count = 0
    def second(u):
        seen[u] = True
        for v in rev[u]:
            if not seen[v]: second(v)
    for u in reversed(order):
        if not seen[u]:
            count += 1; second(u)
    print(count)""",
        (("5 6\\n1 2\\n2 1\\n2 3\\n3 4\\n4 3\\n4 5", "3"), ("1 0", "1"), ("3 3\\n1 2\\n2 3\\n3 1", "1")),
        "Run a finishing-order DFS, then traverse the reversed graph in decreasing finish order.",
        "O(n + m) time and O(n + m) space."),
    _record("hard", "Maximum Pipeline Throughput", "graphs", "dsa", "Dinic Maximum Flow",
        "A directed capacity network has n >= 2, source 1, and sink n. Print the maximum amount that can be sent from source to sink.",
        """def solve():
    import sys
    sys.setrecursionlimit(1000000)
    from collections import deque
    d = list(map(int, sys.stdin.buffer.read().split()))
    n, m = d[:2]; g = [[] for _ in range(n)]
    def add(u, v, cap):
        g[u].append([v, cap, len(g[v])])
        g[v].append([u, 0, len(g[u])-1])
    for i in range(m):
        u, v, cap = d[2+3*i:5+3*i]; add(u-1, v-1, cap)
    flow = 0
    while True:
        level = [-1]*n; level[0] = 0; q = deque([0])
        while q:
            u = q.popleft()
            for v, cap, _ in g[u]:
                if cap and level[v] < 0: level[v] = level[u]+1; q.append(v)
        if level[-1] < 0: break
        it = [0]*n
        def send(u, amount):
            if u == n-1: return amount
            while it[u] < len(g[u]):
                e = g[u][it[u]]; v, cap, rev = e
                if cap and level[v] == level[u]+1:
                    pushed = send(v, min(amount, cap))
                    if pushed:
                        e[1] -= pushed; g[v][rev][1] += pushed; return pushed
                it[u] += 1
            return 0
        while True:
            pushed = send(0, 10**30)
            if not pushed: break
            flow += pushed
    print(flow)""",
        (("4 5\\n1 2 3\\n1 3 2\\n2 3 1\\n2 4 2\\n3 4 3", "5"), ("2 1\\n1 2 7", "7"), ("3 1\\n1 2 9", "0")),
        "Build residual reverse edges, then repeatedly find blocking flows in the level graph.",
        "Dinic runs in O(V^2 E) in general and uses O(V + E) space."),
    _record("hard", "Minimum Refuel Stops", "greedy", "problem-solving", "Greedy Max-Heap",
        "A vehicle starts with fuel F and must travel distance D. Stations are given as position and fuel amount. Print the fewest stops needed, or -1.",
        """def solve():
    import heapq
    d = list(map(int, sys.stdin.buffer.read().split()))
    n, distance, fuel = d[:3]
    stations = sorted((d[3+2*i], d[4+2*i]) for i in range(n))
    stations.append((distance, 0)); heap = []; stops = 0
    for position, amount in stations:
        while fuel < position:
            if not heap: print(-1); return
            fuel += -heapq.heappop(heap); stops += 1
        heapq.heappush(heap, -amount)
    print(stops)""",
        (("4 100 10\\n10 60\\n20 30\\n30 30\\n60 40", "2"), ("1 50 10\\n20 5", "-1"), ("0 30 40", "0")),
        "Whenever the next station is unreachable, use the largest fuel amount among stations already passed.",
        "O(n log n) time and O(n) space."),
    _record("hard", "Largest Solid Sensor Panel", "matrices", "dsa", "Histogram Stack",
        "Given an r by c binary matrix, find the area of its largest all-1 rectangle.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    r, c = d[:2]; grid = [d[2+i*c:2+(i+1)*c] for i in range(r)]
    heights = [0]*c; best = 0
    for row in grid:
        for j in range(c): heights[j] = heights[j]+1 if row[j] else 0
        stack = []
        for i in range(c+1):
            h = heights[i] if i < c else 0
            while stack and heights[stack[-1]] > h:
                height = heights[stack.pop()]
                left = stack[-1]+1 if stack else 0
                best = max(best, height*(i-left))
            stack.append(i)
    print(best)""",
        (("4 5\\n1 0 1 0 0\\n1 0 1 1 1\\n1 1 1 1 1\\n1 0 0 1 0", "6"), ("1 3\\n1 1 1", "3"), ("2 2\\n0 0\\n0 0", "0")),
        "Treat each row as the base of a histogram whose heights count consecutive ones above.",
        "O(r*c) time and O(c) extra space."),
    _record("hard", "Longest Palindrome Length", "strings", "dsa", "Manacher's Algorithm",
        "Given a string, print the length of its longest palindromic substring.",
        """def solve():
    s = sys.stdin.buffer.read().decode().strip()
    t = "^#" + "#".join(s) + "#$"
    p = [0]*len(t); center = right = best = 0
    for i in range(1, len(t)-1):
        mirror = 2*center-i
        if i < right: p[i] = min(right-i, p[mirror])
        while t[i+1+p[i]] == t[i-1-p[i]]: p[i] += 1
        if i+p[i] > right: center, right = i, i+p[i]
        best = max(best, p[i])
    print(best)""",
        (("abacdfgdcaba", "3"), ("aaaa", "4"), ("abc", "1")),
        "Insert separators so odd- and even-length palindromes share one center-expansion procedure.",
        "O(n) time and O(n) space."),
    _record("hard", "Distinct Subsequence Ledger", "strings", "dsa", "Last Occurrence Dynamic Programming",
        "Count distinct subsequences of a lowercase string, including the empty subsequence, modulo 1000000007.",
        """def solve():
    s = sys.stdin.buffer.read().decode().strip()
    dp = [1]
    last = {}
    for i, ch in enumerate(s):
        value = (2*dp[-1] - (dp[last[ch]] if ch in last else 0)) % 1000000007
        dp.append(value); last[ch] = i
    print(dp[-1])""",
        (("aba", "7"), ("aaa", "4"), ("abc", "8")),
        "Appending a character doubles the count, except subsequences duplicated at its previous occurrence.",
        "O(n) time and O(n + sigma) space."),
    _record("hard", "Critical Connection Count", "graphs", "dsa", "Tarjan Bridges",
        "An undirected connected graph has n vertices and m edges. Count edges whose removal disconnects the graph.",
        """def solve():
    import sys
    sys.setrecursionlimit(1000000)
    d = list(map(int, sys.stdin.buffer.read().split()))
    n, m = d[:2]; g = [[] for _ in range(n)]
    for eid in range(m):
        u, v = d[2+2*eid]-1, d[3+2*eid]-1
        g[u].append((v, eid)); g[v].append((u, eid))
    tin = [-1]*n; low = [0]*n; timer = bridges = 0
    def dfs(u, parent_edge):
        nonlocal timer, bridges
        tin[u] = low[u] = timer; timer += 1
        for v, eid in g[u]:
            if eid == parent_edge: continue
            if tin[v] >= 0: low[u] = min(low[u], tin[v])
            else:
                dfs(v, eid); low[u] = min(low[u], low[v])
                if low[v] > tin[u]: bridges += 1
    dfs(0, -1)
    print(bridges)""",
        (("5 5\\n1 2\\n2 3\\n3 1\\n3 4\\n4 5", "2"), ("2 1\\n1 2", "1"), ("3 3\\n1 2\\n2 3\\n3 1", "0")),
        "A DFS tree edge is a bridge when its child subtree cannot reach the parent or an ancestor.",
        "O(n + m) time and O(n + m) space."),
    _record("hard", "Articulation Station Count", "graphs", "dsa", "Tarjan Articulation Points",
        "An undirected connected graph has n vertices and m edges. Count vertices whose removal increases the number of connected components.",
        """def solve():
    import sys
    sys.setrecursionlimit(1000000)
    d = list(map(int, sys.stdin.buffer.read().split()))
    n, m = d[:2]; g = [[] for _ in range(n)]
    for i in range(m):
        u, v = d[2+2*i]-1, d[3+2*i]-1
        g[u].append(v); g[v].append(u)
    tin = [-1]*n; low = [0]*n; timer = 0; points = set()
    def dfs(u, parent):
        nonlocal timer
        tin[u] = low[u] = timer; timer += 1; children = 0
        for v in g[u]:
            if v == parent: continue
            if tin[v] >= 0: low[u] = min(low[u], tin[v])
            else:
                dfs(v, u); low[u] = min(low[u], low[v]); children += 1
                if parent != -1 and low[v] >= tin[u]: points.add(u)
        if parent == -1 and children > 1: points.add(u)
    dfs(0, -1)
    print(len(points))""",
        (("5 5\\n1 2\\n2 3\\n3 1\\n3 4\\n4 5", "2"), ("2 1\\n1 2", "0"), ("4 4\\n1 2\\n2 3\\n3 4\\n4 1", "0")),
        "A non-root vertex is critical if a child subtree has no back edge above it; the root needs multiple DFS children.",
        "O(n + m) time and O(n + m) space."),
    _record("hard", "Maximum XOR Segment", "bit-manipulation", "dsa", "Binary Trie",
        "Print the maximum XOR of any non-empty contiguous subarray of non-negative integers.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    a = d[1:1+d[0]]; root = {}
    def insert(x):
        node = root
        for bit in range(63, -1, -1):
            node = node.setdefault((x >> bit) & 1, {})
    def query(x):
        node = root; value = 0
        for bit in range(63, -1, -1):
            b = (x >> bit) & 1; want = 1-b
            if want in node: value |= 1 << bit; node = node[want]
            else: node = node[b]
        return value
    insert(0); prefix = answer = 0
    for x in a:
        prefix ^= x; answer = max(answer, query(prefix)); insert(prefix)
    print(answer)""",
        (("5\\n8 1 2 12 7", "15"), ("1\\n9", "9"), ("3\\n0 0 0", "0")),
        "A subarray XOR is the XOR of two prefix XORs; store prior prefixes in a bitwise trie.",
        "O(64n) time and O(64n) space."),
    _record("hard", "Mutable Range Ledger", "range-queries", "dsa", "Fenwick Tree",
        "Maintain an integer array under commands: `1 i x` sets position i to x (1-based), and `2 l r` prints the inclusive range sum.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n, q = d[:2]; a = d[2:2+n]; bit = [0]*(n+1)
    def add(i, delta):
        while i <= n: bit[i] += delta; i += i & -i
    def pref(i):
        total = 0
        while i: total += bit[i]; i -= i & -i
        return total
    for i, x in enumerate(a, 1): add(i, x)
    at = 2+n
    for _ in range(q):
        typ, x, y = d[at:at+3]; at += 3
        if typ == 1: add(x, y-a[x-1]); a[x-1] = y
        else: print(pref(y)-pref(x-1))""",
        (("4 4\\n2 1 3 4\\n2 1 4\\n1 2 5\\n2 2 3\\n2 1 2", "10\\n8\\n7"), ("1 1\\n-3\\n2 1 1", "-3"), ("2 2\\n1 2\\n1 1 7\\n2 1 2", "9")),
        "A Fenwick tree answers prefix sums and applies point changes in logarithmic time.",
        "O((n + q) log n) time and O(n) space."),
    _record("hard", "Inversion Pair Audit", "sorting", "dsa", "Merge Sort Counting",
        "Count pairs i < j where a[i] > a[j] in the given sequence.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    a = d[1:1+d[0]]
    def sort_count(x):
        if len(x) < 2: return x, 0
        mid = len(x)//2; left, count1 = sort_count(x[:mid]); right, count2 = sort_count(x[mid:])
        i = j = 0; merged = []; cross = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]: merged.append(left[i]); i += 1
            else: merged.append(right[j]); j += 1; cross += len(left)-i
        return merged+left[i:]+right[j:], count1+count2+cross
    print(sort_count(a)[1])""",
        (("5\\n2 4 1 3 5", "3"), ("4\\n4 3 2 1", "6"), ("3\\n1 1 1", "0")),
        "During merge, a right-side value smaller than the current left value forms inversions with all remaining left values.",
        "O(n log n) time and O(n) space."),
    _record("hard", "Negative-Edge Delivery", "graphs", "dsa", "Bellman-Ford",
        "A directed weighted graph has no negative cycle reachable from vertex 1. Print shortest distances from 1 to vertices 1..n, using INF when unreachable.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n, m = d[:2]; edges = [tuple(d[2+3*i:5+3*i]) for i in range(m)]
    inf = 10**30; dist = [inf]*n; dist[0] = 0
    for _ in range(n-1):
        changed = False
        for u, v, w in edges:
            if dist[u-1] < inf and dist[u-1]+w < dist[v-1]:
                dist[v-1] = dist[u-1]+w; changed = True
        if not changed: break
    print(*(x if x < inf else "INF" for x in dist))""",
        (("4 4\\n1 2 4\\n1 3 5\\n2 3 -2\\n3 4 3", "0 4 2 5"), ("1 0", "0"), ("3 1\\n2 3 -1", "0 INF INF")),
        "Relax every edge up to n-1 times, stopping early if a pass makes no change.",
        "O(VE) time and O(V + E) space."),
    _record("hard", "All-Pairs Route Table", "graphs", "dsa", "Floyd-Warshall",
        "Given a directed weighted graph, print an n by n shortest-distance matrix; use 0 on the diagonal and INF for unreachable pairs.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n, m = d[:2]; inf = 10**30
    dist = [[inf]*n for _ in range(n)]
    for i in range(n): dist[i][i] = 0
    for i in range(m):
        u, v, w = d[2+3*i:5+3*i]; dist[u-1][v-1] = min(dist[u-1][v-1], w)
    for k in range(n):
        for i in range(n):
            if dist[i][k] == inf: continue
            for j in range(n):
                if dist[k][j] == inf: continue
                dist[i][j] = min(dist[i][j], dist[i][k]+dist[k][j])
    for row in dist: print(*(x if x < inf else "INF" for x in row))""",
        (("3 3\\n1 2 4\\n2 3 -1\\n1 3 8", "0 4 3\\nINF 0 -1\\nINF INF 0"), ("1 0", "0"), ("2 1\\n1 2 7", "0 7\\nINF 0")),
        "Try every vertex as an intermediate point between each pair.",
        "O(n^3) time and O(n^2) space."),
    _record("hard", "Fewest Words in a Message", "dynamic-programming", "dsa", "Word Break Dynamic Programming",
        "Given a lowercase string and a dictionary of words, print the minimum number of dictionary words whose concatenation forms the string, or -1.",
        """def solve():
    d = sys.stdin.buffer.read().decode().split()
    s = d[0]; n = int(d[1]); words = set(d[2:2+n])
    dp = [len(s)+1]*(len(s)+1); dp[0] = 0
    for i in range(len(s)):
        if dp[i] <= len(s):
            for word in words:
                if s.startswith(word, i):
                    dp[i+len(word)] = min(dp[i+len(word)], dp[i]+1)
    print(dp[-1] if dp[-1] <= len(s) else -1)""",
        (("applepie 3\\napple pie app", "2"), ("aaaa 2\\na aa", "2"), ("cats 2\\ncat dog", "-1")),
        "Let dp[i] be the fewest words needed to form the prefix ending just before index i.",
        "O(n*L*|D|) worst-case time and O(n + |D|) space."),
    _record("hard", "Maximum Rod Revenue", "dynamic-programming", "dsa", "Unbounded Knapsack",
        "A rod has length n. Price p[i] is given for a piece of length i, for all i=1..n. Print the maximum revenue after cutting the rod.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n = d[0]; prices = d[1:1+n]; dp = [0]*(n+1)
    for length in range(1, n+1):
        dp[length] = max(prices[piece-1]+dp[length-piece] for piece in range(1, length+1))
    print(dp[n])""",
        (("4\\n2 5 7 8", "10"), ("1\\n-3", "-3"), ("5\\n2 5 7 8 10", "12")),
        "For each total length, try every possible first piece and combine it with the best remainder.",
        "O(n^2) time and O(n) space."),
    _record("hard", "Maximum Product Segment", "arrays", "dsa", "Dynamic Programming",
        "Print the largest product of any non-empty contiguous subarray; inputs may be negative or zero.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    a = d[1:1+d[0]]; high = low = best = a[0]
    for x in a[1:]:
        if x < 0: high, low = low, high
        high, low = max(x, high*x), min(x, low*x)
        best = max(best, high)
    print(best)""",
        (("5\\n2 3 -2 4 -1", "48"), ("3\\n-2 0 -1", "0"), ("3\\n-2 -3 -4", "12")),
        "Track both the maximum and minimum product ending here because a negative flips their roles.",
        "O(n) time and O(1) extra space."),
    _record("hard", "Deadline Reward Planner", "greedy", "dsa", "Heap Scheduling",
        "Each job has a positive deadline and reward; each takes one day. Select a feasible subset with maximum total reward.",
        """def solve():
    import heapq
    d = list(map(int, sys.stdin.buffer.read().split()))
    n = d[0]; jobs = sorted((d[1+2*i], d[2+2*i]) for i in range(n))
    chosen = []
    for deadline, reward in jobs:
        if reward > 0: heapq.heappush(chosen, reward)
        if len(chosen) > deadline: heapq.heappop(chosen)
    print(sum(chosen))""",
        (("4\\n2 100\\n1 19\\n2 27\\n1 25", "127"), ("2\\n1 -5\\n2 -2", "0"), ("3\\n3 4\\n3 5\\n3 6", "15")),
        "After sorting by deadline, keep the most rewarding jobs that fit in the available slots.",
        "O(n log n) time and O(n) space."),
    _record("hard", "Balanced Load Partition", "binary-search", "dsa", "Binary Search on Answer",
        "Split a sequence of positive workloads into at most k non-empty contiguous groups. Minimize the largest group sum.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n, k = d[:2]; a = d[2:2+n]
    lo, hi = max(a), sum(a)
    while lo < hi:
        mid = (lo+hi)//2; groups = 1; current = 0
        for x in a:
            if current+x > mid: groups += 1; current = x
            else: current += x
        if groups <= k: hi = mid
        else: lo = mid+1
    print(lo)""",
        (("5 2\\n7 2 5 10 8", "18"), ("3 3\\n1 2 3", "3"), ("4 1\\n2 2 2 2", "8")),
        "Feasibility is monotone: if a maximum load works, every larger limit works too.",
        "O(n log(sum(a))) time and O(1) extra space."),
    _record("hard", "Largest Histogram Panel", "arrays", "dsa", "Monotonic Stack",
        "Given n non-negative histogram heights of unit width, print the area of the largest rectangle.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    h = d[1:1+d[0]] + [0]; stack = []; best = 0
    for i, value in enumerate(h):
        while stack and h[stack[-1]] > value:
            height = h[stack.pop()]
            left = stack[-1]+1 if stack else 0
            best = max(best, height*(i-left))
        stack.append(i)
    print(best)""",
        (("7\\n2 1 5 6 2 3 1", "10"), ("4\\n4 4 4 4", "16"), ("3\\n0 0 0", "0")),
        "When a shorter bar arrives, it fixes the right boundary of taller bars on the stack.",
        "O(n) time and O(n) space."),
    _record("hard", "Shortest Common Supersequence Length", "dynamic-programming", "dsa", "LCS Relationship",
        "Print the length of the shortest string that contains two given tokens as subsequences.",
        """def solve():
    a, b = sys.stdin.buffer.read().decode().split()
    dp = [0]*(len(b)+1)
    for x in a:
        prev = 0
        for j, y in enumerate(b, 1):
            old = dp[j]
            dp[j] = prev+1 if x == y else max(dp[j], dp[j-1])
            prev = old
    print(len(a)+len(b)-dp[-1])""",
        (("abac cab", "5"), ("abc abc", "3"), ("abc def", "6")),
        "A shortest common supersequence contains every character once except those shared in a common subsequence.",
        "O(|a|*|b|) time and O(|b|) space."),
    _record("hard", "Palindrome Insertion Budget", "dynamic-programming", "dsa", "Interval Dynamic Programming",
        "Find the minimum number of character insertions needed to make a given string a palindrome.",
        """def solve():
    s = sys.stdin.buffer.read().decode().strip()
    n = len(s); dp = [0]*n
    for i in range(n-2, -1, -1):
        diagonal = 0
        for j in range(i+1, n):
            old = dp[j]
            dp[j] = diagonal if s[i] == s[j] else 1+min(dp[j], dp[j-1])
            diagonal = old
    print(dp[-1] if n else 0)""",
        (("mbadm", "2"), ("racecar", "0"), ("abc", "2")),
        "For each interval, matching ends need no new character; otherwise insert a copy of one end.",
        "O(n^2) time and O(n) space."),
    _record("hard", "Exact Capacity Selection", "dynamic-programming", "dsa", "Subset Sum",
        "Given non-negative item sizes and target capacity t, print YES if some subset sums exactly to t, otherwise NO.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n, target = d[:2]; possible = 1
    mask = (1 << (target+1))-1
    for x in d[2:2+n]:
        possible |= possible << x
        possible &= mask
    print("YES" if (possible >> target) & 1 else "NO")""",
        (("5 11\\n2 3 7 8 10", "YES"), ("3 7\\n1 3 5", "NO"), ("2 0\\n9 4", "YES")),
        "A bit at position s records whether a subset totaling s is reachable.",
        "O(n*t/word_size) time and O(t/word_size) space."),

    _record("advanced", "Minimum Cable Network", "graphs", "dsa", "Kruskal's Algorithm",
        "Given a connected undirected weighted graph, print the total weight of a minimum spanning tree.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n, m = d[:2]; edges = sorted((tuple(d[2+3*i:5+3*i]) for i in range(m)), key=lambda edge: edge[2])
    parent = list(range(n)); size = [1]*n
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    total = used = 0
    for u, v, w in edges:
        u, v = find(u-1), find(v-1)
        if u != v:
            if size[u] < size[v]: u, v = v, u
            parent[v] = u; size[u] += size[v]
            total += w; used += 1
            if used == n-1: break
    print(total)""",
        (("4 5\\n1 2 1\\n2 3 2\\n3 4 3\\n1 4 9\\n1 3 5", "6"), ("2 1\\n1 2 7", "7"), ("3 3\\n1 2 -2\\n2 3 4\\n1 3 5", "2")),
        "Process edges from smallest weight to largest and add one only when it joins two components.",
        "O(m log m) time and O(n + m) space."),
    _record("advanced", "Range Addition Ledger", "range-queries", "dsa", "Lazy Segment Tree",
        "An array supports commands `1 l r x` to add x to every value in inclusive range [l,r], and `2 l r` to print that range sum.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n, q = d[:2]; a = d[2:2+n]; size = 4*n
    tree = [0]*size; lazy = [0]*size
    def build(node, left, right):
        if left == right: tree[node] = a[left]
        else:
            mid = (left+right)//2; build(node*2,left,mid); build(node*2+1,mid+1,right)
            tree[node] = tree[node*2]+tree[node*2+1]
    def push(node, left, right):
        if lazy[node]:
            tree[node] += lazy[node]*(right-left+1)
            if left != right:
                lazy[node*2] += lazy[node]; lazy[node*2+1] += lazy[node]
            lazy[node] = 0
    def update(node, left, right, ql, qr, value):
        push(node,left,right)
        if qr < left or right < ql: return
        if ql <= left and right <= qr:
            lazy[node] += value; push(node,left,right); return
        mid = (left+right)//2
        update(node*2,left,mid,ql,qr,value); update(node*2+1,mid+1,right,ql,qr,value)
        tree[node] = tree[node*2]+tree[node*2+1]
    def query(node,left,right,ql,qr):
        push(node,left,right)
        if qr < left or right < ql: return 0
        if ql <= left and right <= qr: return tree[node]
        mid=(left+right)//2
        return query(node*2,left,mid,ql,qr)+query(node*2+1,mid+1,right,ql,qr)
    build(1,0,n-1); at=2+n
    for _ in range(q):
        typ,l,r=d[at:at+3]; at+=3
        if typ == 1:
            x=d[at]; at+=1; update(1,0,n-1,l-1,r-1,x)
        else: print(query(1,0,n-1,l-1,r-1))""",
        (("4 4\\n1 2 3 4\\n2 1 4\\n1 2 3 5\\n2 2 3\\n2 1 2", "10\\n15\\n8"), ("1 2\\n-3\\n1 1 1 7\\n2 1 1", "4"), ("3 1\\n0 0 0\\n2 1 3", "0")),
        "Store pending additions on covered tree nodes and apply them before descending or reading sums.",
        "O((n + q) log n) time and O(n) space."),
    _record("advanced", "Minimum-Cost Task Assignment", "dynamic-programming", "dsa", "Bitmask Dynamic Programming",
        "An n by n matrix gives the cost of assigning worker i to task j. Find the minimum total cost for a one-to-one assignment.",
        """def solve():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n=d[0]; cost=[d[1+i*n:1+(i+1)*n] for i in range(n)]
    dp={0:0}
    for mask in range(1<<n):
        if mask not in dp: continue
        worker=mask.bit_count()
        if worker == n: continue
        for task in range(n):
            if not (mask>>task)&1:
                nxt=mask|1<<task
                dp[nxt]=min(dp.get(nxt,10**30),dp[mask]+cost[worker][task])
    print(dp[(1<<n)-1])""",
        (("3\\n9 2 7\\n6 4 3\\n5 8 1", "9"), ("1\\n-4", "-4"), ("2\\n1 100\\n100 1", "2")),
        "Represent the set of occupied tasks as a bitmask; its population gives the next worker.",
        "O(n*2^n) time and O(2^n) space."),
    _record("advanced", "Round-Trip Inspection Tour", "dynamic-programming", "dsa", "Held-Karp Bitmask DP",
        "Given a complete directed cost matrix, find the minimum cost tour that starts at vertex 1, visits every vertex once, and returns to 1.",
        """def solve():
    d=list(map(int,sys.stdin.buffer.read().split()))
    n=d[0]; a=[d[1+i*n:1+(i+1)*n] for i in range(n)]
    dp={(1,0):0}
    for mask in range(1<<n):
        if not mask&1: continue
        for u in range(n):
            if (mask,u) not in dp: continue
            for v in range(1,n):
                if not mask>>v&1:
                    key=(mask|1<<v,v)
                    dp[key]=min(dp.get(key,10**30),dp[(mask,u)]+a[u][v])
    full=(1<<n)-1
    print(min(dp[(full,u)]+a[u][0] for u in range(n) if (full,u) in dp))""",
        (("4\\n0 10 15 20\\n10 0 35 25\\n15 35 0 30\\n20 25 30 0", "80"), ("1\\n0", "0"), ("3\\n0 1 9\\n2 0 3\\n4 5 0", "8")),
        "Track the visited-vertex mask and the last vertex; append one unvisited vertex at a time.",
        "O(n^2*2^n) time and O(n*2^n) space."),
    _record("advanced", "Fast Fibonacci Beacon", "number-theory", "dsa", "Matrix Exponentiation",
        "Print the nth Fibonacci number modulo positive integer m, where F0=0 and F1=1.",
        """def solve():
    n,m=map(int,sys.stdin.buffer.read().split())
    def mul(a,b):
        return [[(a[i][0]*b[0][j]+a[i][1]*b[1][j])%m for j in range(2)] for i in range(2)]
    result=[[1,0],[0,1]]; base=[[1,1],[1,0]]
    while n:
        if n&1: result=mul(result,base)
        base=mul(base,base); n//=2
    print(result[0][1]%m)""",
        (("10 1000", "55"), ("0 7", "0"), ("100 1000000007", "687995182")),
        "Fibonacci values are entries of powers of the 2-by-2 transition matrix.",
        "O(log n) matrix multiplications and O(1) space."),
    _record("advanced", "Large Grid Path Count", "combinatorics", "dsa", "Modular Combinations",
        "An obstacle-free grid has r rows and c columns. Count right/down paths from one corner to the opposite modulo prime p; r+c-2 must be less than p.",
        """def solve():
    r,c,p=map(int,sys.stdin.buffer.read().split())
    n=r+c-2; k=min(r-1,c-1)
    fact=[1]*(n+1)
    for i in range(1,n+1): fact[i]=fact[i-1]*i%p
    print(fact[n]*pow(fact[k],p-2,p)%p*pow(fact[n-k],p-2,p)%p)""",
        (("3 4 1000000007", "10"), ("1 8 101", "1"), ("5 5 101", "70")),
        "A path is determined by choosing which positions contain the downward moves.",
        "O(r+c) time and O(r+c) space."),
    _record("advanced", "Ancestor Route Queries", "trees", "dsa", "Binary Lifting LCA",
        "A tree has vertices 1..n and n-1 edges, rooted at 1. For each query u,v, print their lowest common ancestor.",
        """def solve():
    import sys
    sys.setrecursionlimit(1000000)
    d=list(map(int,sys.stdin.buffer.read().split()))
    n,q=d[:2]; g=[[] for _ in range(n)]
    for i in range(n-1):
        u,v=d[2+2*i]-1,d[3+2*i]-1; g[u].append(v); g[v].append(u)
    log=n.bit_length(); up=[[0]*n for _ in range(log)]; depth=[0]*n
    stack=[(0,-1)]
    while stack:
        u,p=stack.pop()
        up[0][u]=u if p<0 else p
        for v in g[u]:
            if v!=p: depth[v]=depth[u]+1; stack.append((v,u))
    for k in range(1,log):
        for v in range(n): up[k][v]=up[k-1][up[k-1][v]]
    def lca(a,b):
        if depth[a]<depth[b]: a,b=b,a
        diff=depth[a]-depth[b]
        for k in range(log):
            if diff>>k&1: a=up[k][a]
        if a==b: return a
        for k in range(log-1,-1,-1):
            if up[k][a]!=up[k][b]: a,b=up[k][a],up[k][b]
        return up[0][a]
    at=2+2*(n-1)
    for _ in range(q):
        u,v=d[at]-1,d[at+1]-1; at+=2
        print(lca(u,v)+1)""",
        (("5 3\\n1 2\\n1 3\\n2 4\\n2 5\\n4 5\\n3 4\\n1 1", "2\\n1\\n1"), ("1 1\\n1 1", "1"), ("3 1\\n1 2\\n2 3\\n1 3", "1")),
        "Lift the deeper vertex to equal depth, then lift both from the highest power where ancestors differ.",
        "O((n + q) log n) time and O(n log n) space."),
    _record("advanced", "Maximum XOR Pair", "bit-manipulation", "dsa", "Binary Trie",
        "Given n non-negative integers, print the maximum XOR value of any pair of distinct indices; n is at least two.",
        """def solve():
    d=list(map(int,sys.stdin.buffer.read().split()))
    a=d[1:1+d[0]]; root={}
    def add(x):
        node=root
        for b in range(63,-1,-1): node=node.setdefault((x>>b)&1,{})
    def best(x):
        node=root; value=0
        for b in range(63,-1,-1):
            bit=(x>>b)&1; want=1-bit
            if want in node: value|=1<<b; node=node[want]
            else: node=node[bit]
        return value
    add(a[0]); ans=0
    for x in a[1:]: ans=max(ans,best(x)); add(x)
    print(ans)""",
        (("5\\n3 10 5 25 2", "28"), ("2\\n0 7", "7"), ("3\\n8 8 8", "0")),
        "For each value, greedily prefer the opposite bit at the highest differing position.",
        "O(64n) time and O(64n) space."),
    _record("advanced", "Consistent Boolean Rules", "graphs", "dsa", "2-SAT and SCC",
        "Each clause contains two signed literals, such as `1 -2`. Determine whether all clauses can be satisfied by boolean variables 1..n.",
        """def solve():
    import sys
    sys.setrecursionlimit(1000000)
    d=list(map(int,sys.stdin.buffer.read().split()))
    n,m=d[:2]; size=2*n; g=[[] for _ in range(size)]; rev=[[] for _ in range(size)]
    def lit(x): return 2*(abs(x)-1)+(x<0)
    def edge(a,b): g[a].append(b); rev[b].append(a)
    for i in range(m):
        a,b=lit(d[2+2*i]),lit(d[3+2*i]); edge(a^1,b); edge(b^1,a)
    seen=[False]*size; order=[]
    def visit(u):
        seen[u]=True
        for v in g[u]:
            if not seen[v]: visit(v)
        order.append(u)
    for u in range(size):
        if not seen[u]: visit(u)
    comp=[-1]*size
    def mark(u,c):
        comp[u]=c
        for v in rev[u]:
            if comp[v]<0: mark(v,c)
    cid=0
    for u in reversed(order):
        if comp[u]<0: mark(u,cid); cid+=1
    print("NO" if any(comp[2*i]==comp[2*i+1] for i in range(n)) else "YES")""",
        (("2 2\\n1 2\\n-1 2", "YES"), ("1 2\\n1 1\\n-1 -1", "NO"), ("2 0", "YES")),
        "Convert each clause into two implications and compare each variable with its negation's SCC.",
        "O(n + m) time and O(n + m) space."),
    _record("advanced", "Multi-Pattern Signal Scanner", "strings", "dsa", "Aho-Corasick Automaton",
        "Given a text and n lowercase patterns, print the number of overlapping occurrences of each pattern in input order.",
        """def solve():
    from collections import deque
    d=sys.stdin.buffer.read().decode().split()
    text=d[0]; n=int(d[1]); patterns=d[2:2+n]
    nxt=[{}]; fail=[0]; terminal=[[]]
    for idx,word in enumerate(patterns):
        state=0
        for ch in word:
            if ch not in nxt[state]:
                nxt[state][ch]=len(nxt); nxt.append({}); fail.append(0); terminal.append([])
            state=nxt[state][ch]
        terminal[state].append(idx)
    q=deque()
    for state in nxt[0].values(): q.append(state)
    order=[0]
    while q:
        u=q.popleft(); order.append(u)
        for ch,v in nxt[u].items():
            f=fail[u]
            while f and ch not in nxt[f]: f=fail[f]
            fail[v]=nxt[f].get(ch,0); q.append(v)
    counts=[0]*len(nxt); state=0
    for ch in text:
        while state and ch not in nxt[state]: state=fail[state]
        state=nxt[state].get(ch,0); counts[state]+=1
    for u in reversed(order[1:]): counts[fail[u]]+=counts[u]
    answer=[0]*n
    for state,ids in enumerate(terminal):
        for idx in ids: answer[idx]=counts[state]
    print(*answer)""",
        (("ababa 3\\naba ba x", "2 2 0"), ("aaaa 2\\na aa", "4 3"), ("abc 1\\nc", "1")),
        "Build failure links breadth-first, count visits while scanning, then propagate counts to failure states.",
        "O(text length + total pattern length + alphabet transitions) time and O(total pattern length) space."),
    _record("advanced", "Suffix Order Index", "strings", "dsa", "Suffix Array Doubling",
        "Given a token string, print the starting indices (0-based) of all suffixes in lexicographic order.",
        """def solve():
    s=sys.stdin.buffer.read().decode().strip(); n=len(s)
    order=list(range(n)); rank=[ord(ch) for ch in s]; step=1
    while step<n:
        order.sort(key=lambda i:(rank[i],rank[i+step] if i+step<n else -1))
        new=[0]*n
        for j in range(1,n):
            a,b=order[j-1],order[j]
            new[b]=new[a]+((rank[a],rank[a+step] if a+step<n else -1)!=(rank[b],rank[b+step] if b+step<n else -1))
        rank=new; step*=2
    print(*order)""",
        (("banana", "5 3 1 0 4 2"), ("a", "0"), ("abab", "2 0 3 1")),
        "Repeatedly sort suffixes by the rank of their first 2^k characters.",
        "O(n log^2 n) time and O(n) space."),
    _record("advanced", "Offline Distinct Range Queries", "range-queries", "dsa", "Mo's Algorithm",
        "For each 1-based inclusive range [l,r] in an integer array, print the number of distinct values in that range.",
        """def solve():
    import math
    d=list(map(int,sys.stdin.buffer.read().split()))
    n,q=d[:2]; a=d[2:2+n]; queries=[]
    for i in range(q):
        l,r=d[2+n+2*i]-1,d[3+n+2*i]-1
        queries.append((l,r,i))
    block=max(1,int(math.sqrt(n)))
    queries.sort(key=lambda x:(x[0]//block,x[1] if (x[0]//block)%2==0 else -x[1]))
    from collections import Counter
    freq=Counter(); current=0; left=0; right=-1; ans=[0]*q
    for l,r,idx in queries:
        while left>l:
            left-=1; freq[a[left]]+=1; current+=freq[a[left]]==1
        while right<r:
            right+=1; freq[a[right]]+=1; current+=freq[a[right]]==1
        while left<l:
            freq[a[left]]-=1; current-=freq[a[left]]==0; left+=1
        while right>r:
            freq[a[right]]-=1; current-=freq[a[right]]==0; right-=1
        ans[idx]=current
    print(*ans,sep="\\n")""",
        (("5 3\\n1 1 2 3 2\\n1 3\\n2 5\\n3 3", "2\\n3\\n1"), ("1 1\\n9\\n1 1", "1"), ("4 2\\n1 2 1 2\\n1 4\\n2 3", "2\\n2")),
        "Sort queries so their range endpoints move only a limited distance between consecutive requests.",
        "O((n + q) sqrt(n)) expected pointer movement and O(n + q) space."),
    _record("advanced", "Minimum-Cost Flow Dispatch", "graphs", "dsa", "Successive Shortest Augmenting Paths",
        "A directed network has source s, sink t, and edges (u,v,capacity,cost) with non-negative costs. Print maximum flow and its minimum total cost.",
        """def solve():
    from collections import deque
    d=list(map(int,sys.stdin.buffer.read().split()))
    n,m,s,t=d[:4]; g=[[] for _ in range(n)]
    def add(u,v,cap,cost):
        g[u].append([v,cap,cost,len(g[v])]); g[v].append([u,0,-cost,len(g[u])-1])
    for i in range(m):
        u,v,cap,cost=d[4+4*i:8+4*i]; add(u-1,v-1,cap,cost)
    flow=cost_total=0; inf=10**30
    while True:
        dist=[inf]*n; parent=[None]*n; inq=[False]*n
        dist[s-1]=0; q=deque([s-1]); inq[s-1]=True
        while q:
            u=q.popleft(); inq[u]=False
            for i,e in enumerate(g[u]):
                v,cap,cost,_=e
                if cap and dist[u]+cost<dist[v]:
                    dist[v]=dist[u]+cost; parent[v]=(u,i)
                    if not inq[v]: q.append(v); inq[v]=True
        if parent[t-1] is None: break
        amount=inf; v=t-1
        while v!=s-1:
            u,i=parent[v]; amount=min(amount,g[u][i][1]); v=u
        v=t-1
        while v!=s-1:
            u,i=parent[v]; e=g[u][i]; e[1]-=amount; g[v][e[3]][1]+=amount; v=u
        flow+=amount; cost_total+=amount*dist[t-1]
    print(flow,cost_total)""",
        (("4 5 1 4\\n1 2 2 1\\n1 3 1 0\\n2 3 1 0\\n2 4 1 2\\n3 4 2 3", "3 10"), ("2 1 1 2\\n1 2 4 5", "4 20"), ("3 1 1 3\\n1 2 5 1", "0 0")),
        "Repeatedly find the cheapest residual source-to-sink path, augment by its bottleneck, and update reverse edges.",
        "O(F*V*E) with queue-based Bellman-Ford for total flow F; O(V + E) space."),
    _record("advanced", "Maximum Pairing Count", "graphs", "dsa", "Hopcroft-Karp Matching",
        "A bipartite graph has left vertices 1..L, right vertices 1..R, and m compatibility edges (L,R,m followed by m pairs). Print the maximum matching size.",
        """def solve():
    import sys
    sys.setrecursionlimit(1000000)
    from collections import deque
    d=list(map(int,sys.stdin.buffer.read().split()))
    L,R,m=d[:3]; g=[[] for _ in range(L)]
    for i in range(m): g[d[3+2*i]-1].append(d[4+2*i]-1)
    left=[-1]*L; right=[-1]*R; dist=[0]*L
    def bfs():
        q=deque()
        for u in range(L):
            if left[u]<0: dist[u]=0; q.append(u)
            else: dist[u]=-1
        found=False
        while q:
            u=q.popleft()
            for v in g[u]:
                w=right[v]
                if w<0: found=True
                elif dist[w]<0: dist[w]=dist[u]+1; q.append(w)
        return found
    def dfs(u):
        for v in g[u]:
            w=right[v]
            if w<0 or (dist[w]==dist[u]+1 and dfs(w)):
                left[u]=v; right[v]=u; return True
        dist[u]=-1; return False
    matching=0
    while bfs():
        for u in range(L):
            if left[u]<0 and dfs(u): matching+=1
    print(matching)""",
        (("3 3 4\\n1 1\\n1 2\\n2 2\\n3 3", "3"), ("2 1 2\\n1 1\\n2 1", "1"), ("2 2 0", "0")),
        "Find augmenting paths in layers so each phase can repair many assignments efficiently.",
        "O(E*sqrt(V)) time and O(V + E) space."),
    _record("advanced", "Tree Diameter Span", "trees", "dsa", "Two Tree Traversals",
        "Given a tree, print the number of edges on its longest simple path.",
        """def solve():
    from collections import deque
    d=list(map(int,sys.stdin.buffer.read().split()))
    n=d[0]; g=[[] for _ in range(n)]
    for i in range(n-1):
        u,v=d[1+2*i]-1,d[2+2*i]-1; g[u].append(v); g[v].append(u)
    def farthest(start):
        dist=[-1]*n; dist[start]=0; q=deque([start])
        while q:
            u=q.popleft()
            for v in g[u]:
                if dist[v]<0: dist[v]=dist[u]+1; q.append(v)
        end=max(range(n),key=lambda x:dist[x])
        return end,dist[end]
    node,_=farthest(0)
    print(farthest(node)[1])""",
        (("5\\n1 2\\n2 3\\n3 4\\n3 5", "3"), ("1", "0"), ("4\\n1 2\\n1 3\\n1 4", "2")),
        "In a tree, a farthest vertex from any start is an endpoint of a diameter.",
        "O(n) time and O(n) space."),
    _record("advanced", "Tree Network Independent Set", "trees", "dsa", "Tree Dynamic Programming",
        "Each tree vertex has a signed weight. Choose vertices with no adjacent pair to maximize the total weight; choosing none is allowed.",
        """def solve():
    d=list(map(int,sys.stdin.buffer.read().split()))
    n=d[0]; weight=d[1:1+n]; g=[[] for _ in range(n)]
    at=1+n
    for _ in range(n-1):
        u,v=d[at]-1,d[at+1]-1; at+=2; g[u].append(v); g[v].append(u)
    parent=[-1]*n; order=[0]
    for u in order:
        for v in g[u]:
            if v!=parent[u]: parent[v]=u; order.append(v)
    take=[0]*n; skip=[0]*n
    for u in reversed(order):
        take[u]=weight[u]+sum(skip[v] for v in g[u] if parent[v]==u)
        skip[u]=sum(max(take[v],skip[v]) for v in g[u] if parent[v]==u)
    print(max(take[0],skip[0]))""",
        (("5\\n4 5 4 1 1\\n1 2\\n1 3\\n2 4\\n2 5", "9"), ("1\\n-8", "0"), ("3\\n2 3 4\\n1 2\\n2 3", "6")),
        "For each node, compare taking it (so children are skipped) with skipping it (so children choose their best state).",
        "O(n) time and O(n) space."),
    _record("advanced", "Count Spanning Blueprints", "graphs", "dsa", "Matrix-Tree Theorem",
        "Count spanning trees of an undirected multigraph modulo prime p. Input gives n, m, p followed by m endpoint pairs.",
        """def solve():
    d=list(map(int,sys.stdin.buffer.read().split()))
    n,m,p=d[:3]; lap=[[0]*n for _ in range(n)]
    for i in range(m):
        u,v=d[3+2*i]-1,d[4+2*i]-1
        if u!=v:
            lap[u][u]+=1; lap[v][v]+=1; lap[u][v]-=1; lap[v][u]-=1
    a=[[x%p for x in row[:n-1]] for row in lap[:n-1]]
    det=1
    for col in range(n-1):
        pivot=next((r for r in range(col,n-1) if a[r][col]),None)
        if pivot is None: det=0; break
        if pivot!=col: a[pivot],a[col]=a[col],a[pivot]; det=-det
        value=a[col][col]; det=det*value%p; inv=pow(value,p-2,p)
        for r in range(col+1,n-1):
            factor=a[r][col]*inv%p
            for c in range(col,n-1): a[r][c]=(a[r][c]-factor*a[col][c])%p
    print(det%p)""",
        (("3 3 101\\n1 2\\n2 3\\n1 3", "3"), ("2 1 101\\n1 2", "1"), ("1 0 101", "1")),
        "The Matrix-Tree theorem says any cofactor of the graph Laplacian counts spanning trees.",
        "O(n^3 + m) time and O(n^2) space."),
    _record("advanced", "Lexicographically First Rotation", "strings", "dsa", "Booth's Algorithm",
        "Given a token string, print its lexicographically smallest cyclic rotation.",
        """def solve():
    s=sys.stdin.buffer.read().decode().strip(); doubled=s+s; n=len(s)
    i,j,k=0,1,0
    while i<n and j<n and k<n:
        a,b=doubled[i+k],doubled[j+k]
        if a==b: k+=1
        elif a>b:
            i=i+k+1
            if i<=j: i=j+1
            k=0
        else:
            j=j+k+1
            if j<=i: j=i+1
            k=0
    start=min(i,j)
    print(doubled[start:start+n])""",
        (("baca", "abac"), ("aaaa", "aaaa"), ("cba", "acb")),
        "Compare candidate rotations in the doubled string and skip all starts disproved by a mismatch.",
        "O(n) time and O(n) space."),
    _record("advanced", "Hamiltonian Dispatch Count", "graphs", "dsa", "Subset Dynamic Programming",
        "A directed graph has n vertices, with n<=20. Count paths from vertex 1 to vertex n that visit every vertex exactly once, modulo 1000000007.",
        """def solve():
    d=list(map(int,sys.stdin.buffer.read().split()))
    n,m=d[:2]; adj=[0]*n
    for i in range(m):
        u,v=d[2+2*i]-1,d[3+2*i]-1; adj[u]|=1<<v
    dp=[[0]*n for _ in range(1<<n)]; dp[1][0]=1
    for mask in range(1<<n):
        if not mask&1: continue
        for u in range(n):
            if dp[mask][u]:
                choices=adj[u]&~mask
                while choices:
                    bit=choices&-choices; choices-=bit; v=bit.bit_length()-1
                    dp[mask|bit][v]=(dp[mask|bit][v]+dp[mask][u])%1000000007
    print(dp[-1][n-1])""",
        (("4 6\\n1 2\\n1 3\\n2 3\\n2 4\\n3 2\\n3 4", "2"), ("1 0", "1"), ("3 2\\n1 2\\n2 3", "1")),
        "For each visited-set mask and endpoint, extend paths along outgoing edges to an unvisited vertex.",
        "O((n + m)2^n) time and O(n*2^n) space."),
    _record("advanced", "Two-Dimensional Prefix Queries", "range-queries", "dsa", "2D Prefix Sums",
        "Given an r by c matrix and q queries (r1,c1,r2,c2), print the sum inside each inclusive rectangle; coordinates are 1-based.",
        """def solve():
    d=list(map(int,sys.stdin.buffer.read().split()))
    r,c,q=d[:3]; prefix=[[0]*(c+1) for _ in range(r+1)]; at=3
    for i in range(1,r+1):
        row=d[at:at+c]; at+=c
        for j,x in enumerate(row,1):
            prefix[i][j]=x+prefix[i-1][j]+prefix[i][j-1]-prefix[i-1][j-1]
    for _ in range(q):
        a,b,x,y=d[at:at+4]; at+=4
        print(prefix[x][y]-prefix[a-1][y]-prefix[x][b-1]+prefix[a-1][b-1])""",
        (("2 3 2\\n1 2 3\\n4 5 6\\n1 2 2 3\\n2 1 2 2", "16\\n9"), ("1 1 1\\n-5\\n1 1 1 1", "-5"), ("2 2 1\\n1 2\\n3 4\\n1 1 2 2", "10")),
        "Build a padded prefix-sum table; inclusion-exclusion extracts each rectangle in constant time.",
        "O(r*c + q) time and O(r*c) space."),
    _record("advanced", "Distinct Substring Total", "strings", "dsa", "Suffix Automaton",
        "Print the number of distinct non-empty substrings of a lowercase string.",
        """def solve():
    s=sys.stdin.buffer.read().decode().strip()
    nxt=[{}]; link=[-1]; length=[0]; last=0
    for ch in s:
        cur=len(nxt); nxt.append({}); length.append(length[last]+1); link.append(0)
        p=last
        while p>=0 and ch not in nxt[p]: nxt[p][ch]=cur; p=link[p]
        if p<0: link[cur]=0
        else:
            q=nxt[p][ch]
            if length[p]+1==length[q]: link[cur]=q
            else:
                clone=len(nxt); nxt.append(nxt[q].copy()); length.append(length[p]+1); link.append(link[q])
                while p>=0 and nxt[p].get(ch)==q: nxt[p][ch]=clone; p=link[p]
                link[q]=link[cur]=clone
        last=cur
    print(sum(length[i]-length[link[i]] for i in range(1,len(nxt))))""",
        (("ababa", "9"), ("aaaa", "4"), ("abc", "6")),
        "A suffix automaton state contributes the range of substring lengths between its suffix link and its own maximum length.",
        "O(n) expected time and O(n) space."),
    _record("advanced", "Optimal Square Assignment", "arrays", "dsa", "Hungarian Algorithm",
        "Given a square cost matrix, find the minimum cost one-to-one assignment of rows to columns.",
        """def solve():
    d=list(map(int,sys.stdin.buffer.read().split()))
    n=d[0]; a=[[0]+d[1+i*n:1+(i+1)*n] for i in range(n)]
    u=[0]*(n+1); v=[0]*(n+1); match=[0]*(n+1); way=[0]*(n+1); inf=10**30
    for i in range(1,n+1):
        match[0]=i; j0=0; minv=[inf]*(n+1); used=[False]*(n+1)
        while True:
            used[j0]=True; i0=match[j0]; delta=inf; j1=0
            for j in range(1,n+1):
                if not used[j]:
                    cur=a[i0-1][j]-u[i0]-v[j]
                    if cur<minv[j]: minv[j]=cur; way[j]=j0
                    if minv[j]<delta: delta=minv[j]; j1=j
            for j in range(n+1):
                if used[j]: u[match[j]]+=delta; v[j]-=delta
                else: minv[j]-=delta
            j0=j1
            if match[j0]==0: break
        while True:
            j1=way[j0]; match[j0]=match[j1]; j0=j1
            if j0==0: break
    print(-v[0])""",
        (("3\\n9 2 7\\n6 4 3\\n5 8 1", "9"), ("1\\n-4", "-4"), ("2\\n1 100\\n100 1", "2")),
        "Maintain feasible row and column potentials while augmenting the partial matching one row at a time.",
        "O(n^3) time and O(n^2) input storage."),
    _record("advanced", "Capacity-Limited Vertex Flow", "graphs", "dsa", "Vertex Splitting and Max Flow",
        "A directed network has a capacity for every vertex and a capacity for every directed edge. Find the maximum flow from vertex 1 to vertex n; source and sink capacities are unlimited.",
        """def solve():
    from collections import deque
    d=list(map(int,sys.stdin.buffer.read().split()))
    n,m=d[:2]; cap=d[2:2+n]; edges=d[2+n:2+n+3*m]; size=2*n; g=[[] for _ in range(size)]
    def add(u,v,c):
        g[u].append([v,c,len(g[v])]); g[v].append([u,0,len(g[u])-1])
    inf=10**30
    for i in range(n): add(2*i,2*i+1,inf if i in (0,n-1) else cap[i])
    for i in range(m):
        u,v,c=edges[3*i:3*i+3]; add(2*(u-1)+1,2*(v-1),c)
    flow=0
    while True:
        parent=[None]*size; parent[1]=(1,-1); q=deque([1])
        while q and parent[2*n-2] is None:
            u=q.popleft()
            for i,e in enumerate(g[u]):
                if e[1] and parent[e[0]] is None: parent[e[0]]=(u,i); q.append(e[0])
        if parent[2*n-2] is None: break
        amount=inf; v=2*n-2
        while v!=1:
            u,i=parent[v]; amount=min(amount,g[u][i][1]); v=u
        v=2*n-2
        while v!=1:
            u,i=parent[v]; e=g[u][i]; e[1]-=amount; g[v][e[2]][1]+=amount; v=u
        flow+=amount
    print(flow)""",
        (("4 4\\n99 3 4 99\\n1 2 5\\n1 3 4\\n2 4 5\\n3 4 4", "7"), ("2 1\\n10 10\\n1 2 6", "6"), ("3 1\\n10 2 10\\n1 2 4", "0")),
        "Split each vertex into an input and output node joined by its vertex capacity, then run max flow.",
        "O(V^2 E) time with augmenting paths and O(V + E) space."),
    _record("advanced", "Even-Hop Cheapest Route", "graphs", "dsa", "Parity-State Dijkstra",
        "A directed graph has positive edge weights. Find the minimum cost route from 1 to n that uses an even number of edges, or print -1.",
        """def solve():
    import heapq
    d=list(map(int,sys.stdin.buffer.read().split()))
    n,m=d[:2]; g=[[] for _ in range(n)]
    for i in range(m):
        u,v,w=d[2+3*i:5+3*i]; g[u-1].append((v-1,w))
    dist=[[10**30]*2 for _ in range(n)]; dist[0][0]=0; heap=[(0,0,0)]
    while heap:
        cost,u,parity=heapq.heappop(heap)
        if cost!=dist[u][parity]: continue
        for v,w in g[u]:
            state=1-parity; new=cost+w
            if new<dist[v][state]: dist[v][state]=new; heapq.heappush(heap,(new,v,state))
    print(dist[-1][0] if dist[-1][0]<10**30 else -1)""",
        (("4 5\\n1 2 2\\n2 4 2\\n1 3 1\\n3 2 1\\n3 4 9", "4"), ("1 0", "0"), ("2 1\\n1 2 3", "-1")),
        "Track path-length parity in addition to the current vertex during Dijkstra's search.",
        "O((n + m) log n) time and O(n + m) space."),
    _record("advanced", "Weighted Tree Path Queries", "trees", "dsa", "LCA and Root Prefix Sums",
        "A tree has a signed weight on each vertex, rooted at 1. For each query u,v, print the sum of vertex weights on their unique path.",
        """def solve():
    import sys
    sys.setrecursionlimit(1000000)
    d=list(map(int,sys.stdin.buffer.read().split()))
    n,q=d[:2]; w=d[2:2+n]; g=[[] for _ in range(n)]; at=2+n
    for _ in range(n-1):
        u,v=d[at]-1,d[at+1]-1; at+=2; g[u].append(v); g[v].append(u)
    log=n.bit_length(); up=[[0]*n for _ in range(log)]; depth=[0]*n; total=[0]*n; stack=[(0,-1)]
    while stack:
        u,p=stack.pop(); up[0][u]=u if p<0 else p; total[u]=w[u]+(total[p] if p>=0 else 0)
        for v in g[u]:
            if v!=p: depth[v]=depth[u]+1; stack.append((v,u))
    for k in range(1,log):
        for v in range(n): up[k][v]=up[k-1][up[k-1][v]]
    def lca(a,b):
        if depth[a]<depth[b]: a,b=b,a
        diff=depth[a]-depth[b]
        for k in range(log):
            if diff>>k&1: a=up[k][a]
        if a==b: return a
        for k in range(log-1,-1,-1):
            if up[k][a]!=up[k][b]: a,b=up[k][a],up[k][b]
        return up[0][a]
    for _ in range(q):
        u,v=d[at]-1,d[at+1]-1; at+=2; z=lca(u,v)
        print(total[u]+total[v]-2*total[z]+w[z])""",
        (("5 3\\n1 2 3 4 5\\n1 2\\n1 3\\n2 4\\n2 5\\n4 5\\n3 4\\n1 1", "11\\n10\\n1"), ("1 1\\n-7\\n1 1", "-7"), ("3 1\\n2 -1 4\\n1 2\\n2 3\\n1 3", "5")),
        "Use root-prefix sums and the lowest common ancestor to subtract the duplicated prefix above the path.",
        "O((n + q) log n) time and O(n log n) space."),
]
