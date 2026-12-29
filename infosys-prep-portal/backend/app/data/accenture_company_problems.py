"""Original Accenture-style coding practice; not actual assessment content."""
from __future__ import annotations

import re
from typing import Any


_CLI = r'''
import sys

def solve():
    data = sys.stdin.buffer.read().decode().split()
    mode = __MODE__
    if mode in {"even_sum", "adjacent_changes", "increasing_run"}:
        n = int(data[0])
        a = list(map(int, data[1:1 + n]))
        if mode == "even_sum":
            answer = sum(x for x in a if x % 2 == 0)
        elif mode == "adjacent_changes":
            answer = sum(a[i] != a[i - 1] for i in range(1, n))
        else:
            answer = best = 1
            for i in range(1, n):
                best = best + 1 if a[i] > a[i - 1] else 1
                answer = max(answer, best)
        print(answer)
    elif mode == "digit_balance":
        digits = list(map(int, data[0]))
        product = 1
        for digit in digits:
            product *= digit
        print(product - sum(digits))
    elif mode == "rotate":
        n, k = map(int, data[:2])
        a = data[2:2 + n]
        k %= n
        print(" ".join(a[-k:] + a[:-k] if k else a))
    elif mode == "max_subarray":
        n = int(data[0])
        a = list(map(int, data[1:1 + n]))
        best = current = a[0]
        for x in a[1:]:
            current = max(x, current + x)
            best = max(best, current)
        print(best)
    elif mode == "window_min":
        from collections import deque
        n, k = map(int, data[:2])
        a = list(map(int, data[2:2 + n]))
        candidates = deque()
        answer = []
        for i, value in enumerate(a):
            while candidates and candidates[0] <= i - k:
                candidates.popleft()
            while candidates and a[candidates[-1]] >= value:
                candidates.pop()
            candidates.append(i)
            if i >= k - 1:
                answer.append(str(a[candidates[0]]))
        print(" ".join(answer))
    elif mode == "pair_count":
        n, target = map(int, data[:2])
        a = list(map(int, data[2:2 + n]))
        seen = {}
        answer = 0
        for x in a:
            answer += seen.get(target - x, 0)
            seen[x] = seen.get(x, 0) + 1
        print(answer)
    elif mode == "range_sum":
        n, q = map(int, data[:2])
        a = list(map(int, data[2:2 + n]))
        prefix = [0]
        for x in a:
            prefix.append(prefix[-1] + x)
        out = []
        at = 2 + n
        for i in range(q):
            left, right = map(int, data[at + 2 * i:at + 2 * i + 2])
            out.append(str(prefix[right] - prefix[left - 1]))
        print("\n".join(out))
    elif mode == "brackets":
        text = data[0]
        pairs = {")": "(", "]": "[", "}": "{"}
        stack = []
        valid = True
        for ch in text:
            if ch in "([{":
                stack.append(ch)
            elif not stack or stack.pop() != pairs[ch]:
                valid = False
                break
        print("YES" if valid and not stack else "NO")
    elif mode == "coin_change":
        m, target = map(int, data[:2])
        coins = list(map(int, data[2:2 + m]))
        dp = [0] + [target + 1] * target
        for value in range(1, target + 1):
            for coin in coins:
                if coin <= value:
                    dp[value] = min(dp[value], dp[value - coin] + 1)
        print(dp[target] if dp[target] <= target else -1)
    elif mode == "lis":
        import bisect
        n = int(data[0])
        tails = []
        for x in map(int, data[1:1 + n]):
            i = bisect.bisect_left(tails, x)
            if i == len(tails):
                tails.append(x)
            else:
                tails[i] = x
        print(len(tails))
    elif mode == "grid_paths":
        rows, cols = map(int, data[:2])
        grid = data[2:2 + rows]
        dp = [0] * cols
        dp[0] = 1 if grid[0][0] == "0" else 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    dp[c] = 0
                elif c:
                    dp[c] += dp[c - 1]
        print(dp[-1])
    elif mode == "subset_sum":
        n, target = map(int, data[:2])
        values = list(map(int, data[2:2 + n]))
        reachable = {0}
        for value in values:
            reachable |= {total + value for total in reachable if total + value <= target}
        print("YES" if target in reachable else "NO")
    elif mode == "dijkstra":
        import heapq
        n, m, source = map(int, data[:3])
        graph = [[] for _ in range(n)]
        for i in range(m):
            u, v, weight = map(int, data[3 + 3 * i:6 + 3 * i])
            graph[u].append((v, weight))
        distance = [float("inf")] * n
        distance[source] = 0
        queue = [(0, source)]
        while queue:
            cost, node = heapq.heappop(queue)
            if cost != distance[node]:
                continue
            for neighbor, weight in graph[node]:
                candidate = cost + weight
                if candidate < distance[neighbor]:
                    distance[neighbor] = candidate
                    heapq.heappush(queue, (candidate, neighbor))
        print(" ".join(str(-1 if value == float("inf") else value) for value in distance))
    elif mode == "weighted_jobs":
        n = int(data[0])
        jobs = [tuple(map(int, data[1 + 3 * i:4 + 3 * i])) for i in range(n)]
        jobs.sort(key=lambda job: job[1])
        ends = [job[1] for job in jobs]
        import bisect
        dp = [0]
        for i, (start, end, reward) in enumerate(jobs):
            previous = bisect.bisect_right(ends, start, 0, i)
            dp.append(max(dp[-1], dp[previous] + reward))
        print(dp[-1])
    elif mode == "edit_distance":
        first, second = data[0], data[1]
        previous = list(range(len(second) + 1))
        for i, left in enumerate(first, 1):
            current = [i]
            for j, right in enumerate(second, 1):
                current.append(previous[j - 1] if left == right else
                               1 + min(previous[j], current[j - 1], previous[j - 1]))
            previous = current
        print(previous[-1])
    elif mode == "stock_k":
        n, k = map(int, data[:2])
        prices = list(map(int, data[2:2 + n]))
        if not prices or k == 0:
            print(0)
            return
        if k >= n // 2:
            print(sum(max(0, prices[i] - prices[i - 1]) for i in range(1, n)))
            return
        hold = [float("-inf")] * (k + 1)
        cash = [0] * (k + 1)
        for price in prices:
            for t in range(1, k + 1):
                hold[t] = max(hold[t], cash[t - 1] - price)
                cash[t] = max(cash[t], hold[t] + price)
        print(max(cash))
    elif mode == "matching":
        n, m = map(int, data[:2])
        edges = [tuple(map(int, data[2 + 2 * i:4 + 2 * i])) for i in range(m)]
        adjacency = [[] for _ in range(n)]
        for left, right in edges:
            adjacency[left].append(right)
        from functools import lru_cache
        @lru_cache(None)
        def best(left, mask):
            if left == n:
                return 0
            answer = best(left + 1, mask)
            for right in adjacency[left]:
                bit = 1 << right
                if not mask & bit:
                    answer = max(answer, 1 + best(left + 1, mask | bit))
            return answer
        print(best(0, 0))
    elif mode == "matrix_chain":
        n = int(data[0])
        dims = list(map(int, data[1:n + 2]))
        dp = [[0] * n for _ in range(n)]
        for length in range(2, n + 1):
            for left in range(n - length + 1):
                right = left + length - 1
                dp[left][right] = min(
                    dp[left][split] + dp[split + 1][right] +
                    dims[left] * dims[split + 1] * dims[right + 1]
                    for split in range(left, right)
                )
        print(dp[0][n - 1])

if __name__ == "__main__":
    solve()
'''


_CASES: dict[str, list[tuple[str, str, bool]]] = {
    "even_sum": [("5\n3 8 -2 7 0", "6", False), ("1\n-4", "-4", False), ("4\n1 3 5 7", "0", True)],
    "adjacent_changes": [("6\n2 2 5 5 5 1", "2", False), ("1\n9", "0", False), ("5\n1 2 3 4 5", "4", True)],
    "increasing_run": [("7\n1 3 5 2 4 6 8", "4", False), ("1\n12", "1", False), ("5\n9 7 5 3 1", "1", True)],
    "digit_balance": [("234", "15", False), ("7", "0", False), ("105", "-6", True)],
    "rotate": [("5 2\n10 20 30 40 50", "40 50 10 20 30", False), ("4 0\na b c d", "a b c d", False), ("3 8\nx y z", "y z x", True)],
    "max_subarray": [("8\n-2 3 -1 4 -5 2 2 -1", "6", False), ("1\n-9", "-9", False), ("5\n-8 -3 -6 -2 -5", "-2", True)],
    "window_min": [("6 3\n4 2 7 1 5 3", "2 1 1 1", False), ("4 1\n8 -2 3 0", "8 -2 3 0", False), ("5 5\n9 7 5 3 1", "1", True)],
    "pair_count": [("5 6\n1 5 3 3 2", "2", False), ("4 20\n1 2 3 4", "0", False), ("6 0\n0 0 1 -1 1 -1", "5", True)],
    "range_sum": [("5 3\n2 -1 4 6 3\n1 3\n2 5\n4 4", "5\n12\n6", False), ("1 1\n7\n1 1", "7", False), ("4 2\n0 0 0 0\n1 4\n2 3", "0\n0", True)],
    "brackets": [("{[()]}", "YES", False), (")(", "NO", False), ("([)]", "NO", True)],
    "coin_change": [("3 11\n1 5 7", "3", False), ("2 3\n2 4", "-1", False), ("4 0\n1 3 4 9", "0", True)],
    "lis": [("8\n3 1 5 2 6 4 9 7", "4", False), ("5\n5 4 3 2 1", "1", False), ("6\n2 2 2 2 2 2", "1", True)],
    "grid_paths": [("3 4\n0000\n0100\n0000", "4", False), ("1 1\n0", "1", False), ("2 3\n010\n000", "1", True)],
    "subset_sum": [("5 11\n2 3 7 8 10", "YES", False), ("3 9\n2 4 6", "NO", False), ("4 0\n1 2 3 4", "YES", True)],
    "dijkstra": [("5 6 0\n0 1 4\n0 2 1\n2 1 2\n1 3 1\n2 3 5\n3 4 3", "0 3 1 4 7", False), ("3 1 2\n0 1 5", "-1 -1 0", False), ("4 4 0\n0 1 0\n1 2 7\n0 2 9\n2 3 1", "0 0 7 8", True)],
    "weighted_jobs": [("4\n1 3 5\n2 5 6\n4 6 5\n6 7 4", "14", False), ("3\n0 2 4\n2 4 7\n1 3 20", "20", False), ("2\n1 2 8\n3 4 9", "17", True)],
    "edit_distance": [("stone\nmoney", "3", False), ("same\nsame", "0", False), ("abc\nabcd", "1", True)],
    "stock_k": [("6 2\n3 2 6 5 0 3", "7", False), ("5 1\n7 6 4 3 1", "0", False), ("5 3\n1 2 3 4 5", "4", True)],
    "matching": [("3 4\n0 0\n0 1\n1 1\n2 2", "3", False), ("2 1\n0 0", "1", False), ("3 2\n0 1\n1 1", "1", True)],
    "matrix_chain": [("3\n10 30 5 60", "4500", False), ("1\n4 9", "0", False), ("4\n5 10 3 12 5", "405", True)],
}


_GROUPS: dict[str, list[tuple[str, str, str, str, str, str]]] = {
    "easy": [
        ("Even Meter Readings", "even_sum", "arrays", "Filtering", "cognitive-technical", "A meter logs signed readings. Add only the even readings."),
        ("Even Parcel Weights", "even_sum", "arithmetic", "Conditional Sum", "pseudocode", "A dispatch list contains parcel weights. Sum the weights divisible by two."),
        ("Even Checkpoint Scores", "even_sum", "arrays", "Remainder Logic", "logical-reasoning", "A checkpoint accepts even scores. Return the sum of accepted scores."),
        ("Even Batch Totals", "even_sum", "arithmetic", "Accumulator", "pseudocode", "From a batch of integer totals, add entries whose remainder on division by two is zero."),
        ("Even Sensor Values", "even_sum", "logic", "Parity", "cognitive-technical", "A sensor report is filtered to even-valued readings; report their total."),
        ("Changed Adjacent Labels", "adjacent_changes", "strings", "Adjacent Comparison", "pseudocode", "A row of numeric labels is compressed into runs. Count the places where neighboring labels differ."),
        ("Route Boundary Changes", "adjacent_changes", "arrays", "Sequence Scan", "coding", "Count how many consecutive route checkpoints have different recorded heights."),
        ("Shift Change Events", "adjacent_changes", "logic", "Transition Counting", "logical-reasoning", "Each neighboring pair of shift codes forms an event when the codes differ. Count events."),
        ("Color Code Transitions", "adjacent_changes", "arrays", "Linear Traversal", "pseudocode", "Count the transitions in a sequence of integer color codes."),
        ("Consecutive Status Switches", "adjacent_changes", "logic", "State Changes", "cognitive-technical", "A status log stores integer states. Count every switch between consecutive entries."),
        ("Longest Rising Stock Run", "increasing_run", "arrays", "Run Length", "coding", "Find the longest contiguous run of daily prices that rises strictly at every step."),
        ("Uphill Sensor Segment", "increasing_run", "arrays", "Sequence Analysis", "pseudocode", "Return the length of the longest uninterrupted strictly increasing sensor segment."),
        ("Increasing Queue Sizes", "increasing_run", "logic", "Comparison Chain", "cognitive-technical", "Find the longest consecutive segment in which each queue size exceeds the previous one."),
        ("Monotone Checkpoint Streak", "increasing_run", "arrays", "Contiguous Streak", "coding", "Report the maximum length of a contiguous strictly increasing checkpoint sequence."),
        ("Growing Daily Output", "increasing_run", "arithmetic", "Run Tracking", "pseudocode", "Given daily output values, find the longest consecutive streak of strict growth."),
        ("Digit Product Advantage", "digit_balance", "number-theory", "Digit Processing", "pseudocode", "For a positive decimal integer, subtract the sum of its digits from the product of its digits."),
        ("Small Code Digit Gap", "digit_balance", "arithmetic", "Digit Arithmetic", "cognitive-technical", "Compute product-of-digits minus sum-of-digits for the supplied positive code."),
        ("Batch Identifier Balance", "digit_balance", "logic", "Decimal Decomposition", "pseudocode", "Split the positive identifier into decimal digits and print their product less their sum."),
        ("Shipment Code Score", "digit_balance", "number-theory", "Place-Value Reasoning", "coding", "A shipment score is the product of the digits of its positive ID minus their sum."),
        ("Numeric Token Balance", "digit_balance", "arithmetic", "Digit Loop", "pseudocode", "Calculate the difference between the digit product and digit sum of one positive integer."),
        ("Circular Shifted Queue", "rotate", "arrays", "Array Rotation", "coding", "Move the last k entries of a queue to its front while preserving their order."),
        ("Rotated Daily Schedule", "rotate", "arrays", "Modular Arithmetic", "pseudocode", "Rotate a list of schedule tokens right by k positions; k may exceed the list length."),
        ("Right-Shifted Inventory", "rotate", "arrays", "Circular Indexing", "coding", "Print the inventory sequence after a circular right rotation by k places."),
        ("Rotating Signal Window", "rotate", "logic", "Modulo", "cognitive-technical", "A signal's n tokens wrap around. Shift them right k places and print the new order."),
        ("Circularly Reordered Tasks", "rotate", "arrays", "Sequence Transformation", "pseudocode", "Apply k right rotations to the task list and output the resulting sequence."),
    ],
    "medium": [
        ("Maximum Continuous Revenue", "max_subarray", "arrays", "Kadane's Algorithm", "coding", "Find the largest sum obtainable from one non-empty contiguous block of signed daily revenues."),
        ("Best Consecutive Energy Window", "max_subarray", "arithmetic", "Dynamic Programming", "pseudocode", "Choose a non-empty consecutive block of energy changes with maximum total."),
        ("Peak Continuous Throughput", "max_subarray", "arrays", "Running Optimum", "coding", "Return the greatest sum over any non-empty contiguous segment of throughput changes."),
        ("Highest Net Campaign Run", "max_subarray", "logic", "Maximum Subarray", "pseudocode", "Among all contiguous campaign-result segments, report the maximum net result."),
        ("Best Consecutive Sensor Yield", "max_subarray", "arrays", "Prefix Optimization", "coding", "Find the maximum total from a non-empty consecutive run of signed sensor yields."),
        ("Minimum Per Rolling Window", "window_min", "arrays", "Sliding Window", "coding", "For every contiguous window of k measurements, print its minimum from left to right."),
        ("Lowest k-Day Expense", "window_min", "arithmetic", "Window Scan", "pseudocode", "Output the smallest expense in each consecutive k-day window."),
        ("Window Floor Report", "window_min", "arrays", "Fixed Window", "coding", "For each length-k block of readings, report its minimum value."),
        ("Minimum Queue Load", "window_min", "logic", "Sliding Minimum", "pseudocode", "List the minimum load for each contiguous queue window of the requested size."),
        ("Rolling Temperature Floors", "window_min", "arrays", "Window Aggregation", "coding", "Print the minimum temperature in each overlapping k-reading window."),
        ("Count Target-Sum Pairs", "pair_count", "arrays", "Frequency Map", "coding", "Count index pairs i < j whose two readings add exactly to target."),
        ("Matching Budget Pairs", "pair_count", "arithmetic", "Complement Lookup", "pseudocode", "Count distinct pairs of positions whose listed costs sum to the given budget."),
        ("Complementary Signal Pairs", "pair_count", "logic", "Hash Counting", "coding", "Count pairs of signal values whose sum equals the specified target."),
        ("Two-Item Dispatch Plans", "pair_count", "arrays", "Pair Enumeration", "pseudocode", "Count position pairs that together have exactly the requested dispatch weight."),
        ("Exact-Sum Record Pairs", "pair_count", "arithmetic", "Running Frequencies", "coding", "Return the number of earlier-later record pairs whose values sum to target."),
        ("Range Total Queries", "range_sum", "arrays", "Prefix Sums", "coding", "Answer each 1-based inclusive range-sum query in its own output line."),
        ("Repeated Account Totals", "range_sum", "arithmetic", "Prefix Query", "pseudocode", "For every pair of 1-based endpoints, report the sum of entries between them inclusively."),
        ("Segmented Meter Queries", "range_sum", "arrays", "Cumulative Totals", "coding", "Given several inclusive meter intervals, print each interval's total reading."),
        ("Subarray Audit Requests", "range_sum", "logic", "Prefix Difference", "pseudocode", "Use 1-based inclusive indices and output the requested segment sum for every query."),
        ("Warehouse Section Totals", "range_sum", "arithmetic", "Range Aggregation", "coding", "Calculate the total inventory in each queried inclusive section of the list."),
        ("Bracket Sequence Check", "brackets", "strings", "Stack", "coding", "Determine whether every opening bracket is closed in the correct type and nesting order."),
        ("Nested Formula Delimiters", "brackets", "logic", "Stack Validation", "pseudocode", "A formula uses (), [] and {}. Print YES exactly when the delimiters are properly nested."),
        ("Balanced Task Markers", "brackets", "strings", "Delimiter Matching", "coding", "Check whether the supplied bracket-only task marker string is balanced and correctly ordered."),
        ("Configuration Bracket Audit", "brackets", "logic", "LIFO Reasoning", "pseudocode", "Validate all three bracket kinds using proper nesting; an empty remainder is required."),
        ("Expression Boundary Check", "brackets", "strings", "Stack Parsing", "coding", "Print YES for a well-formed bracket sequence and NO for any mismatch or leftover opener."),
    ],
    "hard": [
        ("Minimum Token Exchange", "coin_change", "dynamic-programming", "Unbounded Knapsack", "coding", "Given positive token denominations and a target amount, find the fewest tokens needed; print -1 if impossible."),
        ("Exact Fare Composition", "coin_change", "arithmetic", "Minimum Coin DP", "pseudocode", "Use any denomination any number of times to make the target fare with as few pieces as possible."),
        ("Fewest Calibration Steps", "coin_change", "dynamic-programming", "Bottom-Up DP", "coding", "Find the minimum number of available positive step sizes whose sum is the target."),
        ("Minimum Package Count", "coin_change", "optimization", "Unbounded Choices", "pseudocode", "Determine the fewest package sizes needed to total the target, or report -1."),
        ("Least Stamp Combination", "coin_change", "dynamic-programming", "State Transition", "coding", "Compute the minimum number of reusable positive stamp values that sum to the requested amount."),
        ("Longest Increasing Audit Trail", "lis", "dynamic-programming", "Patience Sorting", "coding", "Find the length of the longest strictly increasing subsequence; selected positions need not be adjacent."),
        ("Best Rising Checkpoint Chain", "lis", "arrays", "Binary Search DP", "pseudocode", "Return the greatest length of a strictly increasing subsequence of checkpoint values."),
        ("Increasing Event Sequence", "lis", "dynamic-programming", "Subsequence", "coding", "Choose positions in order to form the longest strictly increasing event-value sequence."),
        ("Longest Growth Selection", "lis", "optimization", "LIS", "pseudocode", "Report the maximum number of values that can be selected in original order with strict growth."),
        ("Monotone Record Subsequence", "lis", "arrays", "Binary-Search Tails", "coding", "Compute the length of a strictly increasing, not necessarily contiguous, record subsequence."),
        ("Paths Around Blocked Cells", "grid_paths", "dynamic-programming", "Grid DP", "coding", "Count right-and-down paths from the top-left to bottom-right of a grid; 1 marks a blocked cell and 0 is open."),
        ("Warehouse Aisle Routes", "grid_paths", "logic", "Two-Dimensional DP", "pseudocode", "Count routes that move only right or down through open cells in a rectangular aisle map."),
        ("Safe Sensor Grid Paths", "grid_paths", "dynamic-programming", "Path Counting", "coding", "Find the number of top-left to bottom-right routes avoiding cells marked 1."),
        ("One-Way Robot Plans", "grid_paths", "arrays", "Grid Recurrence", "pseudocode", "A robot can only move right or down; count its routes through cells marked 0."),
        ("Open Corridor Combinations", "grid_paths", "dynamic-programming", "Obstacle DP", "coding", "Count valid monotone paths across the binary map, where 1 denotes an obstacle."),
        ("Exact Capacity Selection", "subset_sum", "dynamic-programming", "Subset Sum", "coding", "Decide whether a subset of the non-negative item weights totals exactly the target."),
        ("Exact Workload Bundle", "subset_sum", "arithmetic", "Reachability DP", "pseudocode", "Print YES if some selection of listed non-negative workloads adds to the target, otherwise NO."),
        ("Targeted Component Mix", "subset_sum", "dynamic-programming", "0/1 Knapsack", "coding", "Each component may be chosen at most once. Determine whether their total can equal target."),
        ("Exact Dispatch Load", "subset_sum", "optimization", "Subset Reachability", "pseudocode", "Check whether a subset of package loads has exactly the required combined weight."),
        ("Budget Match Selection", "subset_sum", "dynamic-programming", "Boolean DP", "coding", "Using each listed non-negative amount at most once, test if the exact budget is achievable."),
        ("Shortest Directed Transfer Routes", "dijkstra", "graphs", "Dijkstra's Algorithm", "coding", "Find shortest distances from the given source in a directed graph with non-negative edge weights; print -1 for unreachable vertices."),
        ("Minimum One-Way Signal Cost", "dijkstra", "graphs", "Greedy Shortest Path", "pseudocode", "For each vertex, report its minimum signal-routing cost from the source along directed links."),
        ("Directed Delivery Route Costs", "dijkstra", "optimization", "Priority Queue", "coding", "Compute minimum travel costs from one depot through directed non-negative-cost roads."),
        ("Cheapest Data Relay Paths", "dijkstra", "graphs", "Shortest Paths", "pseudocode", "Return the shortest distance to every node in a directed weighted network, or -1 if it cannot be reached."),
        ("Source-to-Node Access Costs", "dijkstra", "logic", "Dijkstra Traversal", "coding", "Given directed links and non-negative costs, print shortest source distances in vertex order."),
    ],
    "advanced": [
        ("Maximum Compatible Contract Value", "weighted_jobs", "dynamic-programming", "Weighted Interval Scheduling", "coding", "Each job has start, end, and reward. Select non-overlapping jobs to maximize total reward; touching endpoints are compatible."),
        ("Best Nonoverlapping Service Plan", "weighted_jobs", "optimization", "Predecessor DP", "pseudocode", "Choose a maximum-reward subset of half-open service intervals; intervals ending at a start time do not overlap."),
        ("Project Portfolio Scheduler", "weighted_jobs", "dynamic-programming", "Interval DP", "coding", "Schedule non-overlapping projects, each with start time, finish time, and value, for maximum value."),
        ("Maximum Value Maintenance Slots", "weighted_jobs", "optimization", "Binary-Search DP", "pseudocode", "Select compatible maintenance slots to maximize their rewards. A slot ending at t may precede one starting at t."),
        ("Nonconflicting Delivery Earnings", "weighted_jobs", "dynamic-programming", "Weighted Jobs", "coding", "Find the greatest total reward from delivery jobs with no overlap; jobs may meet exactly at endpoints."),
        ("Minimum Text Repair Operations", "edit_distance", "dynamic-programming", "Edit Distance", "coding", "Find the minimum single-character insertions, deletions, and substitutions needed to transform the first token into the second."),
        ("Identifier Normalization Cost", "edit_distance", "strings", "Levenshtein DP", "pseudocode", "Compute the minimum unit-cost insert, delete, or replace operations converting one lowercase token to another."),
        ("Shortest Label Correction", "edit_distance", "dynamic-programming", "Two-Row DP", "coding", "Return the Levenshtein distance between two non-empty lowercase labels."),
        ("Catalog Name Difference", "edit_distance", "strings", "Sequence DP", "pseudocode", "Measure the fewest insertions, deletions, or substitutions that turn one supplied token into the other."),
        ("Minimum Message Rewrites", "edit_distance", "dynamic-programming", "String Transformation", "coding", "Each character insertion, deletion, or substitution costs one. Print the minimum conversion cost."),
        ("Trading Gain With Transaction Cap", "stock_k", "dynamic-programming", "State Optimization", "coding", "Given daily prices, maximize profit with at most k buy-then-sell transactions; do not hold multiple shares."),
        ("Inventory Profit Limit", "stock_k", "optimization", "Buy/Sell DP", "pseudocode", "Find maximum profit from at most k transactions, with each sale occurring after its purchase."),
        ("Bounded-Cycle Trading", "stock_k", "dynamic-programming", "State Machine", "coding", "Compute the greatest profit for at most k completed trades over the supplied price sequence."),
        ("Maximum Capped Resale Profit", "stock_k", "arithmetic", "Transaction DP", "pseudocode", "You may buy and later sell at most k times. Report the maximum nonnegative profit."),
        ("Limited-Round Market Return", "stock_k", "dynamic-programming", "Optimized DP", "coding", "For the listed prices, maximize total gain while completing no more than k buy/sell rounds."),
        ("Maximum Pairwise Assignment", "matching", "graphs", "Bitmask DP", "coding", "A bipartite graph has n workers and n tasks numbered 0 to n-1. Find the largest assignment using listed worker-task edges."),
        ("Task Allocation Without Conflicts", "matching", "optimization", "Bipartite Matching", "pseudocode", "Given allowed worker/task pairs, maximize the number assigned with no worker or task reused."),
        ("Maximum Compatible Pairing", "matching", "graphs", "Subset State DP", "coding", "Find the maximum matching size in the supplied n-by-n bipartite graph; vertices are numbered from zero."),
        ("Nonconflicting Analyst Assignments", "matching", "logic", "Assignment Optimization", "pseudocode", "Assign distinct analysts to distinct jobs using only the allowed pairs, maximizing assignments."),
        ("Largest Feasible Resource Matching", "matching", "graphs", "Maximum Matching", "coding", "Return the maximum number of distinct left-right pairs from the allowed zero-based edges."),
        ("Minimum Matrix Multiplication Work", "matrix_chain", "dynamic-programming", "Matrix Chain", "coding", "Given dimensions for a compatible matrix chain, minimize the number of scalar multiplications."),
        ("Cheapest Batch Product Order", "matrix_chain", "optimization", "Interval DP", "pseudocode", "Choose parenthesization for n compatible matrices to minimize scalar multiplication count."),
        ("Optimal Sensor Fusion Grouping", "matrix_chain", "dynamic-programming", "Parenthesization DP", "coding", "Matrices have dimensions d[i] by d[i+1]. Find the least scalar multiplication work for their product."),
        ("Lowest-Cost Report Assembly", "matrix_chain", "arithmetic", "Matrix Product DP", "pseudocode", "Compute the minimum scalar operations required to multiply the given dimension-compatible chain."),
        ("Efficient Analytics Join Order", "matrix_chain", "dynamic-programming", "Chain Optimization", "coding", "Find the minimum scalar multiplication count over all parenthesizations of the matrix chain."),
    ],
}


_HINTS = {
    "even_sum": ["Inspect each value's remainder when divided by two.", "Accumulate only values that pass the parity test.", "Negative even integers also have remainder zero in Python."],
    "adjacent_changes": ["The first item has no predecessor to compare against.", "Compare each item with the one immediately before it.", "Count a transition only when the two values differ."],
    "increasing_run": ["A subsequence is not required: the chosen positions must be consecutive.", "Maintain the current increasing streak and reset it when growth stops.", "Track the largest streak seen; a one-item list has answer one."],
    "digit_balance": ["Extract or iterate over the decimal digits.", "Keep both a sum and a product.", "Subtract the digit sum from the digit product."],
    "rotate": ["A right rotation by n positions returns the original sequence.", "Reduce k modulo the sequence length.", "The final k elements become the prefix."],
    "max_subarray": ["The selected segment must be non-empty, even if all entries are negative.", "At each item, decide whether to extend the current segment or start anew.", "Keep the best segment sum seen so far."],
    "window_min": ["There are n-k+1 windows.", "Each window contains k consecutive entries.", "Keep the output order aligned with each window's starting index."],
    "pair_count": ["Count pairs of positions, not just distinct values.", "Before processing x, remember frequencies of earlier values.", "For x, the required earlier complement is target-x."],
    "range_sum": ["Build cumulative sums with an initial zero.", "For 1-based inclusive [left,right], subtract prefix[left-1] from prefix[right].", "Answer each query independently in the given order."],
    "brackets": ["A closing delimiter must match the most recent unmatched opener.", "A stack represents the open nested delimiters.", "The sequence is valid only if no mismatch occurs and the stack ends empty."],
    "coin_change": ["Let dp[x] represent the fewest coins needed to form amount x.", "Build each amount from smaller reachable amounts.", "A target that remains unreachable should produce -1."],
    "lis": ["The chosen values stay in input order but need not be adjacent.", "Maintain the smallest possible tail for each subsequence length.", "Use a lower bound so equal values do not extend a strictly increasing sequence."],
    "grid_paths": ["A blocked cell has zero ways to reach it.", "An open cell receives paths from above and from the left.", "Initialize the start cell only when it is open."],
    "subset_sum": ["Each input value can be used at most once.", "Maintain which totals are reachable after processing each item.", "Start with total zero reachable before selecting anything."],
    "dijkstra": ["Initialize the source distance to zero and all others as unreachable.", "Repeatedly expand the lowest-distance vertex using a priority queue.", "Relax only directed outgoing edges and leave unreachable distances as -1."],
    "weighted_jobs": ["Sort jobs by finishing time.", "For each job, find the last earlier job ending no later than its start.", "Compare skipping the job with taking its reward plus the compatible prefix optimum."],
    "edit_distance": ["A prefix pair can be solved from shorter prefix pairs.", "The final characters either match or require a replacement.", "On a mismatch, compare insertion, deletion, and replacement costs."],
    "stock_k": ["Track the best profit while holding and not holding after each day.", "Update transaction states in a consistent order.", "When k is large enough, summing all positive adjacent gains is optimal."],
    "matching": ["Represent used right-side vertices with a bit mask.", "Each left vertex may be skipped or paired with one unused neighbor.", "Keep the largest assignment count for each reachable used-vertex mask."],
    "matrix_chain": ["A chain of one matrix requires no multiplication.", "Try every split point for each interval of matrices.", "Combine left cost, right cost, and the dimensions at the split."],
}


def _record(difficulty: str, index: int, item: tuple[str, str, str, str, str, str]) -> dict[str, Any]:
    title, mode, topic, pattern, category, scenario = item
    category_slug = category
    # Categories are exact slugs configured for the Accenture portal.
    if category_slug not in {
        "cognitive-technical", "logical-reasoning", "pseudocode", "coding", "sql-dbms"
    }:
        raise ValueError(f"Unknown Accenture category: {category_slug}")
    sample_input, sample_output, _ = _CASES[mode][0]
    track = "se" if difficulty == "easy" else "sp" if difficulty == "advanced" else "dse"
    slug_title = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    source = _CLI.replace("__MODE__", repr(mode))
    return {
        "company": "accenture",
        "category": category_slug,
        "track": track,
        "slug": f"company-accenture-{difficulty}-{index:02d}-{slug_title}",
        "title": title,
        "topic": topic,
        "difficulty": difficulty,
        "pattern": pattern,
        "statement": f"{scenario} Read the input as specified below and print the requested result.",
        "input_format": _input_format(mode),
        "output_format": _output_format(mode),
        "constraints": _constraints(mode),
        "sample_input": sample_input,
        "sample_output": sample_output,
        "solution": source,
        "tests": list(_CASES[mode]),
        "hints": list(_HINTS[mode]),
        "complexity": _complexity(mode),
    }


def _input_format(mode: str) -> str:
    if mode in {"even_sum", "adjacent_changes", "increasing_run", "max_subarray", "lis"}:
        return "The first line contains n. The second line contains n integers."
    formats = {
        "digit_balance": "One line contains a positive decimal integer.",
        "rotate": "The first line contains n and k. The second line contains n space-separated tokens.",
        "window_min": "The first line contains n and k. The second line contains n integers.",
        "pair_count": "The first line contains n and target. The second line contains n integers.",
        "range_sum": "The first line contains n and q. The second line contains n integers; the next q lines each contain 1-based left and right endpoints.",
        "brackets": "One line contains a non-empty string made only of (), [], and {}.",
        "coin_change": "The first line contains m and target. The second line contains m positive denominations.",
        "grid_paths": "The first line contains rows and columns. The next rows lines contain binary strings, with 1 blocked and 0 open.",
        "subset_sum": "The first line contains n and target. The second line contains n non-negative integers.",
        "dijkstra": "The first line contains n, m, and a zero-based source vertex. The next m lines contain directed edges u, v, and non-negative weight.",
        "weighted_jobs": "The first line contains n. The next n lines contain start, end, and non-negative reward.",
        "edit_distance": "Two lines contain non-empty lowercase tokens.",
        "stock_k": "The first line contains n and k. The second line contains n non-negative prices.",
        "matching": "The first line contains n and m. The next m lines contain zero-based worker and task endpoints; both sides have n vertices.",
        "matrix_chain": "The first line contains n. The second line contains n+1 positive dimensions for n compatible matrices.",
    }
    return formats[mode]


def _output_format(mode: str) -> str:
    if mode in {"rotate", "window_min"}:
        return "Print the resulting tokens or values separated by single spaces."
    if mode == "range_sum":
        return "Print one integer answer per query, each on its own line."
    if mode in {"brackets", "subset_sum"}:
        return "Print YES or NO in uppercase."
    if mode == "dijkstra":
        return "Print n shortest distances in vertex order, separated by spaces; use -1 for unreachable vertices."
    if mode == "coin_change":
        return "Print the minimum number of denominations, or -1 if the target is unreachable."
    return "Print the requested integer result on one line."


def _constraints(mode: str) -> list[str]:
    defaults = {
        "easy": ["1 <= n <= 200000", "-10^9 <= each integer <= 10^9"],
        "medium": ["1 <= n <= 200000", "All input tokens follow the stated format."],
        "hard": ["1 <= n <= 200000 unless a smaller state bound is specified", "All values are integers."],
        "advanced": ["The input size is within the stated algorithmic state bounds.", "Times, dimensions, and rewards are non-negative integers."],
    }
    special = {
        "digit_balance": ["1 <= integer <= 10^18"],
        "rotate": ["1 <= n <= 200000", "0 <= k <= 10^18", "Tokens contain no whitespace."],
        "window_min": ["1 <= k <= n <= 200000"],
        "pair_count": ["1 <= n <= 200000", "-10^9 <= target and each value <= 10^9"],
        "range_sum": ["1 <= n,q <= 200000", "1 <= left <= right <= n"],
        "brackets": ["1 <= string length <= 200000"],
        "coin_change": ["1 <= m <= 100", "0 <= target <= 200000", "Each denomination is positive."],
        "grid_paths": ["1 <= rows,columns <= 1000", "The grid contains only 0 and 1."],
        "subset_sum": ["1 <= n <= 200", "0 <= target <= 200000", "All values are non-negative."],
        "dijkstra": ["1 <= n <= 200000", "0 <= m <= 300000", "All edge weights are non-negative."],
        "weighted_jobs": ["1 <= n <= 200000", "start <= end and reward >= 0 for each job."],
        "edit_distance": ["1 <= each token length <= 5000", "Tokens contain lowercase English letters."],
        "stock_k": ["1 <= n <= 200000", "0 <= k <= 1000", "Prices are non-negative."],
        "matching": ["1 <= n <= 20", "0 <= m <= n*n", "Each edge endpoint is in [0,n-1]."],
        "matrix_chain": ["1 <= n <= 300", "Each matrix dimension is positive."],
    }
    difficulty = next(level for level, group in _GROUPS.items()
                      if any(row[1] == mode for row in group))
    return special.get(mode, defaults[difficulty])


def _complexity(mode: str) -> str:
    values = {
        "even_sum": "O(n) time and O(n) input storage.",
        "adjacent_changes": "O(n) time and O(n) input storage.",
        "increasing_run": "O(n) time and O(n) input storage.",
        "digit_balance": "O(d) time and O(d) digit storage, where d is the number of digits.",
        "rotate": "O(n) time and O(n) output storage.",
        "max_subarray": "O(n) time and O(n) input storage.",
        "window_min": "O(n) time and O(n) auxiliary space.",
        "pair_count": "O(n) expected time and O(n) auxiliary space.",
        "range_sum": "O(n+q) time and O(n+q) storage.",
        "brackets": "O(n) time and O(n) stack space.",
        "coin_change": "O(target*m) time and O(target) space.",
        "lis": "O(n log n) time and O(n) space.",
        "grid_paths": "O(rows*columns) time and O(columns) space.",
        "subset_sum": "O(n*target) worst-case time and O(target) reachable-state space.",
        "dijkstra": "O((n+m) log n) time and O(n+m) space.",
        "weighted_jobs": "O(n log n) time and O(n) space.",
        "edit_distance": "O(len(a)*len(b)) time and O(len(b)) space.",
        "stock_k": "O(nk) time and O(k) space.",
        "matching": "O(n*2^n + m*2^n) time and O(2^n) space.",
        "matrix_chain": "O(n^3) time and O(n^2) space.",
    }
    return values[mode]


COMPANY_PROBLEMS: list[dict[str, Any]] = [
    _record(difficulty, index, item)
    for difficulty, group in _GROUPS.items()
    for index, item in enumerate(group, 1)
]
