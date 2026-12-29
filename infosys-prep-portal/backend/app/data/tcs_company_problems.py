"""Original TCS-style practice tasks; these are not actual exam questions."""
from __future__ import annotations

import re
from typing import Any


_SOLVERS = {
    "sum": """result = sum(data)""",
    "rotate": """values, k = data["values"], data["k"]
k %= len(values) if values else 1
result = values[-k:] + values[:-k] if k else values[:]""",
    "mode": """from collections import Counter
counts = Counter(data)
value = min(counts, key=lambda x: (-counts[x], x)) if counts else None
result = [value, counts[value]] if value is not None else []""",
    "peaks": """result = sum(data[i] > data[i - 1] and data[i] > data[i + 1]
              for i in range(1, len(data) - 1))""",
    "compact": """values = [x for x in data if x != 0]
result = values + [0] * (len(data) - len(values))""",
    "max_subarray": """best = current = data[0]
for value in data[1:]:
    current = max(value, current + value)
    best = max(best, current)
result = best""",
    "two_sum": """values, target = data["values"], data["target"]
seen, result = {}, [-1, -1]
for i, value in enumerate(values):
    if target - value in seen:
        result = [seen[target - value], i]
        break
    seen.setdefault(value, i)""",
    "window_max": """from collections import deque
values, k = data["values"], data["k"]
q, result = deque(), []
for i, value in enumerate(values):
    while q and q[0] <= i - k:
        q.popleft()
    while q and values[q[-1]] <= value:
        q.pop()
    q.append(i)
    if i >= k - 1:
        result.append(values[q[0]])""",
    "merge_intervals": """intervals = sorted(data)
result = []
for left, right in intervals:
    if result and left <= result[-1][1]:
        result[-1][1] = max(result[-1][1], right)
    else:
        result.append([left, right])""",
    "unique_span": """last, start, best = {}, 0, 0
for i, char in enumerate(data):
    start = max(start, last.get(char, -1) + 1)
    best = max(best, i - start + 1)
    last[char] = i
result = best""",
    "lis": """from bisect import bisect_left
tails = []
for value in data:
    i = bisect_left(tails, value)
    if i == len(tails):
        tails.append(value)
    else:
        tails[i] = value
result = len(tails)""",
    "knapsack": """weights, values, capacity = data["weights"], data["values"], data["capacity"]
dp = [0] * (capacity + 1)
for weight, value in zip(weights, values):
    for c in range(capacity, weight - 1, -1):
        dp[c] = max(dp[c], dp[c - weight] + value)
result = dp[capacity]""",
    "islands": """grid = data
rows, cols = len(grid), len(grid[0]) if data else 0
seen, result = set(), 0
for r in range(rows):
    for c in range(cols):
        if grid[r][c] and (r, c) not in seen:
            result += 1
            stack = [(r, c)]
            seen.add((r, c))
            while stack:
                x, y = stack.pop()
                for nx, ny in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
                    if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] and (nx,ny) not in seen:
                        seen.add((nx,ny))
                        stack.append((nx,ny))""",
    "dijkstra": """import heapq
n, edges, source = data["n"], data["edges"], data["source"]
graph = [[] for _ in range(n)]
for u, v, w in edges:
    graph[u].append((v, w))
    graph[v].append((u, w))
dist = [float("inf")] * n
dist[source] = 0
heap = [(0, source)]
while heap:
    cost, u = heapq.heappop(heap)
    if cost != dist[u]:
        continue
    for v, weight in graph[u]:
        candidate = cost + weight
        if candidate < dist[v]:
            dist[v] = candidate
            heapq.heappush(heap, (candidate, v))
result = [-1 if x == float("inf") else x for x in dist]""",
    "lcs": """a, b = data["a"], data["b"]
dp = [0] * (len(b) + 1)
for x in a:
    previous = 0
    for j, y in enumerate(b, 1):
        old = dp[j]
        dp[j] = previous + 1 if x == y else max(dp[j], dp[j - 1])
        previous = old
result = dp[-1]""",
    "inversions": """def sort_count(values):
    if len(values) < 2:
        return values, 0
    middle = len(values) // 2
    left, a = sort_count(values[:middle])
    right, b = sort_count(values[middle:])
    merged, i, j, count = [], 0, 0, a + b
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i]); i += 1
        else:
            merged.append(right[j]); j += 1
            count += len(left) - i
    return merged + left[i:] + right[j:], count
result = sort_count(data)[1]""",
    "range_sum": """values, queries = data["values"], data["queries"]
prefix = [0]
for value in values:
    prefix.append(prefix[-1] + value)
result = [prefix[right + 1] - prefix[left] for left, right in queries]""",
    "tsp": """cost = data
n = len(cost)
if n == 1:
    result = 0
else:
    inf = float("inf")
    dp = {(1, 0): 0}
    for mask in range(1 << n):
        if not mask & 1:
            continue
        for u in range(n):
            current = dp.get((mask, u), inf)
            if current == inf:
                continue
            for v in range(1, n):
                if not mask >> v & 1:
                    key = (mask | (1 << v), v)
                    dp[key] = min(dp.get(key, inf), current + cost[u][v])
    full = (1 << n) - 1
    result = min((dp.get((full, u), inf) + cost[u][0] for u in range(n)), default=inf)
    if result == inf:
        result = -1""",
    "max_flow": """from collections import deque
n, edges, source, sink = data["n"], data["edges"], data["source"], data["sink"]
capacity = [[0] * n for _ in range(n)]
for u, v, amount in edges:
    capacity[u][v] += amount
flow = 0
while True:
    parent = [-1] * n
    parent[source] = source
    q = deque([source])
    while q and parent[sink] == -1:
        u = q.popleft()
        for v in range(n):
            if parent[v] == -1 and capacity[u][v] > 0:
                parent[v] = u
                q.append(v)
    if parent[sink] == -1:
        break
    amount, v = float("inf"), sink
    while v != source:
        u = parent[v]
        amount = min(amount, capacity[u][v])
        v = u
    v = sink
    while v != source:
        u = parent[v]
        capacity[u][v] -= amount
        capacity[v][u] += amount
        v = u
    flow += amount
result = flow""",
    "substring_count": """text, pattern = data["text"], data["pattern"]
if not pattern:
    result = len(text) + 1
else:
    result, start = 0, 0
    while True:
        start = text.find(pattern, start)
        if start < 0:
            break
        result += 1
        start += 1""",
}

_PROMPTS = {
    "sum": ("Add every integer in the supplied readings and return the total.", "arrays", "Array Aggregation", "arrays-strings"),
    "rotate": ("Rotate the supplied list right by k positions; return the resulting list.", "arrays", "Modular Rotation", "arrays-strings"),
    "mode": ("Return [value, frequency] for the most frequent code; break ties by choosing the smallest value.", "arrays", "Frequency Counting", "programming-logic"),
    "peaks": ("Count interior readings strictly greater than both immediate neighbors.", "arrays", "Neighbor Comparison", "arrays-strings"),
    "compact": ("Move all zero readings to the end while preserving the order of nonzero readings.", "arrays", "Stable Compaction", "arrays-strings"),
    "max_subarray": ("Find the greatest sum among all non-empty contiguous segments.", "arrays", "Kadane's Algorithm", "dsa"),
    "two_sum": ("Return the earliest pair of indices whose values sum to target, or [-1,-1] if none exists.", "arrays", "Hash Map Search", "searching-sorting"),
    "window_max": ("Return the maximum value in each contiguous window of width k.", "arrays", "Monotonic Deque", "dsa"),
    "merge_intervals": ("Merge overlapping or touching intervals and return them sorted by start.", "intervals", "Interval Merging", "searching-sorting"),
    "unique_span": ("Return the length of the longest substring containing no repeated character.", "strings", "Sliding Window", "arrays-strings"),
    "lis": ("Return the length of the longest strictly increasing subsequence.", "dynamic-programming", "Patience Sorting", "dsa"),
    "knapsack": ("Choose each item at most once to maximize value without exceeding capacity; return the maximum value.", "dynamic-programming", "0/1 Knapsack", "dsa"),
    "islands": ("Count groups of 1-cells connected vertically or horizontally in the grid.", "graphs", "Grid Flood Fill", "dsa"),
    "dijkstra": ("Return shortest distances from source in an undirected nonnegative weighted graph; use -1 when unreachable.", "graphs", "Dijkstra's Algorithm", "dsa"),
    "lcs": ("Return the length of a longest common subsequence of strings a and b.", "dynamic-programming", "Sequence DP", "dsa"),
    "inversions": ("Count index pairs i < j for which the value at i is greater than the value at j.", "arrays", "Merge-Count", "dsa"),
    "range_sum": ("For each inclusive [left,right] query, return the sum of that range.", "arrays", "Prefix Sums", "dsa"),
    "tsp": ("Find the least cost Hamiltonian cycle that starts and ends at city 0; return -1 if no tour exists.", "graphs", "Bitmask Dynamic Programming", "dsa"),
    "max_flow": ("Return the maximum possible flow from source to sink in the directed capacity network.", "graphs", "Edmonds-Karp", "dsa"),
    "substring_count": ("Count occurrences of pattern in text, including overlapping matches.", "strings", "Overlapping String Search", "arrays-strings"),
}

_COMPLEXITY = {
    "sum": "O(n) time and O(1) extra space.",
    "rotate": "O(n) time and O(n) output space.",
    "mode": "O(n) expected time and O(u) space, where u is the number of distinct values.",
    "peaks": "O(n) time and O(1) extra space.",
    "compact": "O(n) time and O(n) output space.",
    "max_subarray": "O(n) time and O(1) extra space.",
    "two_sum": "O(n) expected time and O(n) space.",
    "window_max": "O(n) time and O(k) deque space.",
    "merge_intervals": "O(n log n) time and O(n) output space.",
    "unique_span": "O(n) expected time and O(u) space, where u is the alphabet size.",
    "lis": "O(n log n) time and O(n) space.",
    "knapsack": "O(nC) time and O(C) space, where C is the capacity.",
    "islands": "O(RC) time and O(RC) visited/stack space.",
    "dijkstra": "O((V + E) log V) time and O(V + E) space.",
    "lcs": "O(mn) time and O(n) space for string lengths m and n.",
    "inversions": "O(n log n) time and O(n) space.",
    "range_sum": "O(n + q) time and O(n) space for n values and q queries.",
    "tsp": "O(n^2 * 2^n) time and O(n * 2^n) space.",
    "max_flow": "O(VE^2) time and O(V^2 + E) space.",
    "substring_count": "O(nm) worst-case time and O(1) extra space for text length n and pattern length m.",
}

_CASEBOOK = {
    "sum": [("[2,4,6]", "12"), ("[-3,8,1]", "6"), ("[0,0,9]", "9")],
    "rotate": [('{"values":[1,2,3,4,5],"k":2}', "[4,5,1,2,3]"), ('{"values":[7,8],"k":0}', "[7,8]"), ('{"values":[1,2,3],"k":4}', "[3,1,2]")],
    "mode": [("[4,1,4,2,2,4]", "[4,3]"), ("[8,8,3,3]", "[3,2]"), ("[-2]", "[-2,1]")],
    "peaks": [("[1,4,2,5,1]", "2"), ("[9,8,7]", "0"), ("[1,3,1,3,1]", "2")],
    "compact": [("[0,3,0,2,5]", "[3,2,5,0,0]"), ("[0,0]", "[0,0]"), ("[-1,4,0,6]", "[-1,4,6,0]")],
    "max_subarray": [("[-2,1,-3,4,-1,2,1,-5,4]", "6"), ("[-8,-2,-5]", "-2"), ("[3,2,-1,4]", "8")],
    "two_sum": [('{"values":[2,7,11,15],"target":9}', "[0,1]"), ('{"values":[3,2,4],"target":6}', "[1,2]"), ('{"values":[1,2],"target":8}', "[-1,-1]")],
    "window_max": [('{"values":[1,3,-1,-3,5,3,6,7],"k":3}', "[3,3,5,5,6,7]"), ('{"values":[4,2,12],"k":1}', "[4,2,12]"), ('{"values":[2,1,5,3],"k":4}', "[5]")],
    "merge_intervals": [("[[1,3],[2,5],[8,9]]", "[[1,5],[8,9]]"), ("[[1,2],[2,4]]", "[[1,4]]"), ("[[5,7]]", "[[5,7]]")],
    "unique_span": [('"abcabcbb"', "3"), ('"bbbbb"', "1"), ('"pwwkew"', "3")],
    "lis": [("[10,9,2,5,3,7,101,18]", "4"), ("[4,4,4]", "1"), ("[-1,0,2,3]", "4")],
    "knapsack": [('{"weights":[2,3,4],"values":[4,5,7],"capacity":5}', "9"), ('{"weights":[3,4],"values":[5,6],"capacity":2}', "0"), ('{"weights":[1,2,3],"values":[2,4,4],"capacity":3}', "6")],
    "islands": [("[[1,1,0],[0,1,0],[1,0,1]]", "3"), ("[[0,0],[0,0]]", "0"), ("[[1,1],[1,1]]", "1")],
    "dijkstra": [('{"n":4,"edges":[[0,1,2],[1,2,3],[0,2,9]],"source":0}', "[0,2,5,-1]"), ('{"n":3,"edges":[[0,1,7]],"source":2}', "[-1,-1,0]"), ('{"n":3,"edges":[[0,1,1],[1,2,1],[0,2,5]],"source":2}', "[2,1,0]")],
    "lcs": [('{"a":"abcde","b":"ace"}', "3"), ('{"a":"abc","b":"XYZ"}', "0"), ('{"a":"banana","b":"ananas"}', "5")],
    "inversions": [("[2,4,1,3,5]", "3"), ("[1,2,3]", "0"), ("[5,4,3,2,1]", "10")],
    "range_sum": [('{"values":[2,-1,4,3],"queries":[[0,2],[1,3]]}', "[5,6]"), ('{"values":[7],"queries":[[0,0]]}', "[7]"), ('{"values":[1,2,3,4],"queries":[[0,3],[2,2]]}', "[10,3]")],
    "tsp": [("[[0,10,15],[10,0,20],[15,20,0]]", "45"), ("[[0,7],[7,0]]", "14"), ("[[0]]", "0")],
    "max_flow": [('{"n":4,"edges":[[0,1,3],[0,2,2],[1,2,1],[1,3,2],[2,3,3]],"source":0,"sink":3}', "5"), ('{"n":3,"edges":[[0,1,4]],"source":0,"sink":2}', "0"), ('{"n":2,"edges":[[0,1,8]],"source":0,"sink":1}', "8")],
    "substring_count": [('{"text":"ababa","pattern":"aba"}', "2"), ('{"text":"aaaa","pattern":"aa"}', "3"), ('{"text":"abc","pattern":"z"}', "0")],
}

_LEVELS = (
    ("easy", "se", ("sum", "rotate", "mode", "peaks", "compact")),
    ("medium", "dse", ("max_subarray", "two_sum", "window_max", "merge_intervals", "unique_span")),
    ("hard", "dse", ("lis", "knapsack", "islands", "dijkstra", "lcs")),
    ("advanced", "sp", ("inversions", "range_sum", "tsp", "max_flow", "substring_count")),
)
_SCENARIOS = (
    ("Campus", "student service readings"),
    ("Fleet", "vehicle telemetry"),
    ("Grid", "utility monitoring"),
    ("Dispatch", "parcel routing records"),
    ("Support", "service desk events"),
)


def _record(kind: str, difficulty: str, track: str, scenario: tuple[str, str], variant: int) -> dict[str, Any]:
    theme, context = scenario
    prompt, topic, pattern, category = _PROMPTS[kind]
    title = f"{theme} {pattern} Practice {variant + 1}"
    slug = "company-tcs-" + re.sub(r"[^a-z0-9]+", "-", f"{theme}-{pattern}-{variant + 1}".lower()).strip("-")
    cases = _CASEBOOK[kind]
    sample_input, sample_output = cases[0]
    source = (
        "import json, sys\n"
        "data = json.load(sys.stdin)\n"
        + _SOLVERS[kind]
        + "\nprint(json.dumps(result, separators=(',', ':')))\n"
    )
    statement = f"In the {context} scenario, {prompt}"
    return {
        "company": "tcs",
        "category": category,
        "track": track,
        "slug": slug,
        "title": title,
        "topic": topic,
        "difficulty": difficulty,
        "pattern": pattern,
        "statement": statement,
        "input_format": "The input is one JSON value on standard input, using the fields and value types shown in the sample.",
        "output_format": "Print the answer as compact JSON on one line.",
        "constraints": ["Input follows the stated JSON shape.", "Indices in query ranges are zero-based and inclusive.", "All numeric values fit in signed 64-bit integers."],
        "sample_input": sample_input,
        "sample_output": sample_output,
        "solution": source,
        "tests": [(inp, out, hidden) for (inp, out), hidden in zip(cases, (False, True, True))],
        "hints": [
            f"Identify the invariant needed for {pattern.lower()}.",
            "Consider how the stated tie-breaking or boundary rule changes edge cases.",
            "Use the supplied example to trace one complete pass of the algorithm.",
        ],
        "complexity": _COMPLEXITY[kind],
    }


COMPANY_PROBLEMS: list[dict[str, Any]] = [
    _record(kind, difficulty, track, scenario, variant)
    for difficulty, track, kinds in _LEVELS
    for kind in kinds
    for variant, scenario in enumerate(_SCENARIOS)
]
