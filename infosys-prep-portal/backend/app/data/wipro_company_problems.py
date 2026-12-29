"""Curated original Wipro-style coding practice; not actual exam questions."""
from __future__ import annotations

from typing import Any


COMPANY_PROBLEMS: list[dict[str, Any]] = []


def _add(level: str, slug: str, title: str, topic: str, pattern: str,
         statement: str, input_format: str, output_format: str, solution: str,
         tests: list[tuple[str, str, bool]], category: str = "coding") -> None:
    COMPANY_PROBLEMS.append({
        "company": "wipro", "category": category,
        "track": {"easy": "se", "medium": "dse", "hard": "dse", "advanced": "sp"}[level],
        "slug": f"company-wipro-{slug}", "title": title, "topic": topic,
        "difficulty": level, "pattern": pattern, "statement": statement,
        "input_format": input_format, "output_format": output_format,
        "constraints": ["Input sizes are within the limits stated in the problem."],
        "sample_input": tests[0][0], "sample_output": tests[0][1],
        "solution": solution, "tests": tests,
        "hints": [
            f"Identify the invariant needed for {pattern.lower()}.",
            "Handle boundary cases explicitly before optimizing.",
            "Check the sample and a minimal input against your approach.",
        ],
        "complexity": "See the selected algorithm; auxiliary storage is proportional to the input unless noted.",
    })


# Easy: 25 distinct requirements and implementations.
_add("easy","reading-total","Reading Total","arrays","Array aggregation","Print the sum of n signed sensor readings.","n, then n integers","One integer",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));print(sum(d[1:1+d[0]]))\n",
[("4\n3 -1 8 2","12",False),("1\n-7","-7",False),("5\n0 0 0 0 0","0",True)])
_add("easy","positive-readings","Positive Readings","arrays","Array scan","Count readings strictly greater than zero.","n, then n integers","Positive count",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));print(sum(x>0 for x in d[1:1+d[0]]))\n",
[("5\n-1 0 4 2 -9","2",False),("3\n0 -2 -1","0",False),("4\n1 2 3 4","4",True)])
_add("easy","second-distinct-peak","Second Distinct Peak","sorting-and-intervals","Distinct selection","Print the second-largest distinct value, or -1 if absent.","n, then n integers","Second-largest distinct value or -1",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));a=sorted(set(d[1:1+d[0]]),reverse=True);print(a[1] if len(a)>1 else -1)\n",
[("5\n4 9 9 2 7","7",False),("4\n3 3 3 3","-1",False),("6\n-8 -2 -5 -2 0 -9","-2",True)])
_add("easy","reverse-tag","Reverse Tag","strings","String reversal","Reverse all characters in the supplied line.","One line of text","Reversed line",
"import sys\nprint(sys.stdin.buffer.readline().decode().rstrip('\\r\\n')[::-1])\n",
[("Wipro coding","gnidoc orpiW",False),("x","x",False),("level","level",True)],"programming-fundamentals")
_add("easy","vowel-audit","Vowel Audit","strings","Character counting","Count English vowels in a line, ignoring case.","One line of text","Vowel count",
"import sys\ns=sys.stdin.buffer.readline().decode().lower();print(sum(c in 'aeiou' for c in s))\n",
[("TalentNext","3",False),("rhythm","0",False),("AEIOU","5",True)],"programming-fundamentals")
_add("easy","reading-extremes","Reading Extremes","arrays","Min-max scan","Print the minimum and maximum of n readings.","n, then n integers","Minimum and maximum separated by a space",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));a=d[1:1+d[0]];print(min(a),max(a))\n",
[("5\n7 -2 9 0 4","-2 9",False),("1\n6","6 6",False),("3\n-8 -3 -5","-8 -3",True)])
_add("easy","mean-to-hundredth","Mean to Hundredth","arrays","Arithmetic mean","Print the arithmetic mean of n readings rounded to exactly two decimal places.","n, then n integers","Mean with two digits after the decimal point",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));n=d[0];print(f'{sum(d[1:1+n])/n:.2f}')\n",
[("4\n1 2 3 4","2.50",False),("3\n-1 0 1","0.00",False),("2\n1 2","1.50",True)])
_add("easy","exact-palindrome","Exact Palindrome","strings","Two pointers","Print YES if the input token reads identically in either direction; otherwise print NO.","One non-empty token","YES or NO",
"import sys\ns=sys.stdin.buffer.readline().decode().strip();print('YES' if s==s[::-1] else 'NO')\n",
[("level","YES",False),("wipro","NO",False),("aa","YES",True)],"programming-fundamentals")
_add("easy","symbol-frequency","Symbol Frequency","strings","Character counting","Given a text token and a character token, count the character's occurrences in the text.","Text token, then one-character token","Occurrence count",
"import sys\ns,c=sys.stdin.buffer.read().decode().split();print(s.count(c))\n",
[("mississippi s","4",False),("abc z","0",False),("aaaa a","4",True)],"programming-fundamentals")
_add("easy","trim-inner-spaces","Trim Inner Spaces","strings","String filtering","Remove every space character from a line, preserving all other characters.","One line of text","Line with spaces removed",
"import sys\nprint(sys.stdin.buffer.readline().decode().rstrip('\\r\\n').replace(' ',''))\n",
[("Wipro Talent Next","WiproTalentNext",False),("no_space","no_space",False),(" a  b ","ab",True)],"programming-fundamentals")
_add("easy","rotate-right","Rotate Right","arrays","Modular indexing","Rotate an integer array right by k positions; k may exceed n.","n k, then n integers","Rotated array on one line",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));n,k=d[:2];a=d[2:2+n];k%=n;out=a[-k:]+a[:-k] if k else a;print(*out)\n",
[("5 2\n1 2 3 4 5","4 5 1 2 3",False),("3 0\n7 8 9","7 8 9",False),("4 6\n1 2 3 4","3 4 1 2",True)])
_add("easy","even-reading-count","Even Reading Count","arrays","Predicate count","Count values divisible by two.","n, then n integers","Even-value count",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));print(sum(x%2==0 for x in d[1:1+d[0]]))\n",
[("5\n-2 0 3 8 9","3",False),("1\n7","0",False),("4\n2 4 6 8","4",True)])
_add("easy","gcd-of-readings","GCD of Readings","number-theory","Euclid's algorithm","Print the greatest common divisor of two possibly negative integers.","Two integers a and b","Non-negative greatest common divisor",
"import sys,math\na,b=map(int,sys.stdin.buffer.read().split());print(math.gcd(a,b))\n",
[("48 18","6",False),("-21 14","7",False),("0 9","9",True)],"programming-fundamentals")
_add("easy","prime-audit","Prime Audit","number-theory","Trial division","Print YES if n is prime and NO otherwise.","One integer n","YES or NO",
"import sys\nn=int(sys.stdin.buffer.read());p=n>=2\nfor i in range(2,int(n**0.5)+1):\n if n%i==0:p=False;break\nprint('YES' if p else 'NO')\n",
[("29","YES",False),("1","NO",False),("49","NO",True)],"programming-fundamentals")
_add("easy","digit-sum","Digit Sum","number-theory","Digit extraction","Print the sum of the decimal digits of the absolute value of n.","One integer n","Digit sum",
"import sys\nn=abs(int(sys.stdin.buffer.read()));s=0\nwhile n:s+=n%10;n//=10\nprint(s)\n",
[("-583","16",False),("0","0",False),("1000001","2",True)],"programming-fundamentals")
_add("easy","binary-display","Binary Display","number-theory","Base conversion","Print the ordinary binary representation of a non-negative integer, without leading zeroes (zero prints 0).","One non-negative integer n","Binary representation",
"import sys\nprint(bin(int(sys.stdin.buffer.read()))[2:])\n",
[("13","1101",False),("0","0",False),("32","100000",True)],"programming-fundamentals")
_add("easy","fahrenheit-reading","Fahrenheit Reading","math","Unit conversion","Convert an integer Celsius temperature to Fahrenheit using F = 9C/5 + 32.","One integer Celsius value","Fahrenheit rounded to two decimal places",
"import sys\nc=int(sys.stdin.buffer.read());print(f'{c*9/5+32:.2f}')\n",
[("0","32.00",False),("-40","-40.00",False),("100","212.00",True)],"programming-fundamentals")
_add("easy","matrix-diagonal-total","Matrix Diagonal Total","arrays","Matrix traversal","For an n by n matrix, add its main and anti-diagonal values, counting the center only once.","n, then n rows of n integers","Combined diagonal sum",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));n=d[0];a=d[1:];print(sum(a[i*n+i] for i in range(n))+sum(a[i*n+n-1-i] for i in range(n))- (a[(n//2)*n+n//2] if n%2 else 0))\n",
[("3\n1 2 3\n4 5 6\n7 8 9","25",False),("1\n8","8",False),("2\n1 2\n3 4","10",True)])
_add("easy","strongest-row","Strongest Row","arrays","Matrix aggregation","Print the one-based row with greatest sum and its sum; ties use the earliest row.","r c, then r rows of c integers","Row number and sum",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));r,c=d[:2];s=[sum(d[2+i*c:2+(i+1)*c]) for i in range(r)];m=max(range(r),key=lambda i:s[i]);print(m+1,s[m])\n",
[("3 2\n1 2\n8 -1\n3 3","2 7",False),("1 2\n-3 -4","1 -7",False),("3 1\n5\n5\n1","1 5",True)])
_add("easy","ordered-check","Ordered Check","arrays","Adjacent comparison","Check whether the supplied sequence is non-decreasing.","n, then n integers","YES or NO",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));a=d[1:1+d[0]];print('YES' if all(a[i]<=a[i+1] for i in range(len(a)-1)) else 'NO')\n",
[("4\n1 2 2 9","YES",False),("3\n1 4 3","NO",False),("1\n-7","YES",True)])
_add("easy","distinct-count","Distinct Count","hashing","Set cardinality","Count the number of different integers in the sequence.","n, then n integers","Distinct-value count",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));print(len(set(d[1:1+d[0]])))\n",
[("6\n1 1 2 3 2 4","4",False),("1\n5","1",False),("5\n0 0 0 0 0","1",True)])
_add("easy","merge-sorted-lists","Merge Sorted Lists","arrays","Two-pointer merge","Merge two non-decreasing integer lists into one sorted list.","n m, then n integers and m integers","Merged sequence",
"import sys\nfrom heapq import merge\nd=list(map(int,sys.stdin.buffer.read().split()));n,m=d[:2];print(*merge(d[2:2+n],d[2+n:2+n+m]))\n",
[("3 2\n1 4 8\n2 7","1 2 4 7 8",False),("0 2\n-1 3","-1 3",False),("2 2\n1 1\n1 1","1 1 1 1",True)])
_add("easy","word-total","Word Total","strings","Tokenization","Count whitespace-separated words in a line.","One line of text","Word count",
"import sys\nprint(len(sys.stdin.buffer.readline().split()))\n",
[(" Wipro   practice set ","3",False),("","0",False),("one","1",True)],"programming-fundamentals")
_add("easy","replace-symbol","Replace Symbol","strings","String transformation","Replace every occurrence of character a with character b in a token.","Text token, then characters a and b","Transformed text",
"import sys\ns,a,b=sys.stdin.buffer.read().decode().split();print(s.replace(a,b))\n",
[("banana a o","bonono",False),("abc z x","abc",False),("aaaa a b","bbbb",True)],"programming-fundamentals")
_add("easy","digital-root","Digital Root","number-theory","Repeated digit reduction","Repeatedly sum decimal digits of the absolute input until one digit remains; zero stays zero.","One integer n","Single digit",
"import sys\nn=abs(int(sys.stdin.buffer.read()));print(0 if n==0 else 1+(n-1)%9)\n",
[("9875","2",False),("0","0",False),("-999","9",True)],"programming-fundamentals")

# Medium: distinct sorting, hashing, windows, queues, and dynamic programs.
_add("medium","maximum-segment","Maximum Segment","arrays","Kadane's algorithm","Find the greatest sum among all non-empty contiguous segments.","n, then n integers","Maximum segment sum",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));a=d[1:1+d[0]];cur=best=a[0]\nfor x in a[1:]:cur=max(x,cur+x);best=max(best,cur)\nprint(best)\n",
[("8\n-2 3 -1 4 -5 2 2 -8","6",False),("1\n-6","-6",False),("5\n-4 -2 -7 -1 -3","-1",True)])
_add("medium","target-pair-count","Target Pair Count","hashing","Frequency map","Count index pairs i < j whose values sum to target.","n target, then n integers","Pair count",
"import sys\nfrom collections import Counter\nd=list(map(int,sys.stdin.buffer.read().split()));n,t=d[:2];seen=Counter();ans=0\nfor x in d[2:2+n]:ans+=seen[t-x];seen[x]+=1\nprint(ans)\n",
[("5 6\n1 5 3 3 2","2",False),("4 0\n0 0 0 0","6",False),("3 10\n1 2 3","0",True)])
_add("medium","unique-window","Unique Window","strings","Sliding window","Find the length of the longest substring with no repeated character.","One string token","Longest valid length",
"import sys\ns=sys.stdin.buffer.readline().decode().strip();last={};left=best=0\nfor i,c in enumerate(s):\n if c in last and last[c]>=left:left=last[c]+1\n last[c]=i;best=max(best,i-left+1)\nprint(best)\n",
[("abcaef","5",False),("bbbb","1",False),("pwwkew","3",True)],"programming-fundamentals")
_add("medium","range-sum-queries","Range Sum Queries","prefix-sums","Prefix sums","Answer q inclusive zero-based range-sum queries.","n q, n integers, then q pairs l r","One range sum per query",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));n,q=d[:2];p=[0]\nfor x in d[2:2+n]:p.append(p[-1]+x)\nk=2+n;out=[]\nfor _ in range(q):l,r=d[k:k+2];k+=2;out.append(str(p[r+1]-p[l]))\nprint('\\n'.join(out))\n",
[("5 3\n2 -1 4 3 6\n0 2\n1 4\n3 3","5\n12\n3",False),("1 1\n-9\n0 0","-9",False),("4 2\n0 0 0 0\n0 3\n1 2","0\n0",True)])
_add("medium","interval-union-count","Interval Union Count","sorting-and-intervals","Interval merging","Merge closed intervals that overlap or touch; print the number of resulting intervals.","n, then n lines l r","Number of disjoint merged intervals",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));n=d[0];a=sorted((d[i],d[i+1]) for i in range(1,2*n+1,2));count=0;end=None\nfor l,r in a:\n if end is None or l>end:count+=1;end=r\n else:end=max(end,r)\nprint(count)\n",
[("4\n1 3\n2 5\n8 9\n9 12","2",False),("1\n-3 4","1",False),("3\n1 2\n4 5\n7 8","3",True)])
_add("medium","first-position","First Position","binary-search","Lower-bound search","In a sorted array, print the first zero-based position of target, or -1.","n target, then n sorted integers","First position or -1",
"import sys\nfrom bisect import bisect_left\nd=list(map(int,sys.stdin.buffer.read().split()));n,t=d[:2];a=d[2:2+n];i=bisect_left(a,t);print(i if i<n and a[i]==t else -1)\n",
[("6 4\n1 2 4 4 4 9","2",False),("3 8\n1 3 5","-1",False),("1 -2\n-2","0",True)])
_add("medium","left-rotation","Left Rotation","arrays","Modular indexing","Rotate n integers left by k positions; k may exceed n.","n k, then n integers","Rotated array",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));n,k=d[:2];a=d[2:2+n];k%=n;print(*(a[k:]+a[:k]))\n",
[("5 2\n1 2 3 4 5","3 4 5 1 2",False),("3 0\n7 8 9","7 8 9",False),("4 6\n1 2 3 4","3 4 1 2",True)])
_add("medium","most-frequent-smallest-tie","Most Frequent, Smallest Tie","hashing","Frequency aggregation","Print the most frequent value; if frequencies tie, print the smallest value.","n, then n integers","Chosen value and its frequency",
"import sys\nfrom collections import Counter\nd=list(map(int,sys.stdin.buffer.read().split()));c=Counter(d[1:1+d[0]]);x=min(c,key=lambda v:(-c[v],v));print(x,c[x])\n",
[("7\n4 2 4 3 2 4 2","2 3",False),("4\n9 1 9 1","1 2",False),("1\n-8","-8 1",True)])
_add("medium","anagram-check","Anagram Check","strings","Frequency comparison","Print YES when two lowercase strings contain the same character multiset.","Two lowercase words","YES or NO",
"import sys\nfrom collections import Counter\na,b=sys.stdin.buffer.read().decode().split();print('YES' if Counter(a)==Counter(b) else 'NO')\n",
[("silent listen","YES",False),("abc abcd","NO",False),("aabb abab","YES",True)],"programming-fundamentals")
_add("medium","bracket-audit","Bracket Audit","stacks","Stack matching","Check whether a string of (), [], and {} brackets is properly nested.","One bracket string","YES or NO",
"import sys\ns=sys.stdin.buffer.readline().decode().strip();pairs={')':'(',']':'[','}':'{'};st=[];ok=True\nfor c in s:\n if c in '([{':st.append(c)\n elif not st or st.pop()!=pairs[c]:ok=False;break\nprint('YES' if ok and not st else 'NO')\n",
[("([]{})","YES",False),("([)]","NO",False),("(((","NO",True)],"programming-fundamentals")
_add("medium","next-greater","Next Greater","stacks","Monotonic stack","For each array value, print the nearest strictly greater value to its right, or -1.","n, then n integers","Next-greater values in order",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));a=d[1:1+d[0]];ans=[-1]*len(a);st=[]\nfor i,x in enumerate(a):\n while st and a[st[-1]]<x:ans[st.pop()]=x\n st.append(i)\nprint(*ans)\n",
[("5\n2 1 5 3 4","5 5 -1 4 -1",False),("3\n3 2 1","-1 -1 -1",False),("4\n1 1 2 2","2 2 -1 -1",True)])
_add("medium","minimum-coin-count","Minimum Coin Count","dynamic-programming","Unbounded coin change","Find the fewest coins needed to form target amount; print -1 if impossible.","n target, then n positive coin denominations","Minimum count or -1",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));n,t=d[:2];coins=d[2:2+n];dp=[0]+[10**9]*t\nfor x in coins:\n for v in range(x,t+1):dp[v]=min(dp[v],dp[v-x]+1)\nprint(-1 if dp[t]>=10**9 else dp[t])\n",
[("3 11\n1 5 7","3",False),("2 3\n2 4","-1",False),("1 0\n5","0",True)])
_add("medium","island-count","Island Count","graphs","Flood fill","Count four-directionally connected groups of 1 cells in a binary grid.","r c followed by r rows of c binary digits","Island count",
"import sys\nd=sys.stdin.buffer.read().split();r,c=map(int,d[:2]);g=[list(map(int,x.decode())) for x in d[2:2+r]];ans=0\nfor i in range(r):\n for j in range(c):\n  if g[i][j]:\n   ans+=1;g[i][j]=0;st=[(i,j)]\n   while st:\n    x,y=st.pop()\n    for a,b in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):\n     if 0<=a<r and 0<=b<c and g[a][b]:g[a][b]=0;st.append((a,b))\nprint(ans)\n",
[("3 4\n1100\n0101\n0011","2",False),("1 3\n000","0",False),("2 2\n11\n11","1",True)],"dsa")
_add("medium","matrix-transpose","Matrix Transpose","arrays","Matrix transformation","Transpose an r by c integer matrix.","r c, then r rows of c integers","c output rows, each with r integers",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));r,c=d[:2];a=[d[2+i*c:2+(i+1)*c] for i in range(r)];print('\\n'.join(' '.join(str(a[i][j]) for i in range(r)) for j in range(c)))\n",
[("2 3\n1 2 3\n4 5 6","1 4\n2 5\n3 6",False),("1 2\n-1 7","-1\n7",False),("2 1\n3\n8","3 8",True)])
_add("medium","rotated-search","Rotated Search","binary-search","Modified binary search","Find target in a strictly increasing array rotated at an unknown pivot; print its original index or -1.","n target, then n distinct integers","Index or -1",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));n,t=d[:2];a=d[2:2+n];l=0;r=n-1;ans=-1\nwhile l<=r:\n m=(l+r)//2\n if a[m]==t:ans=m;break\n if a[l]<=a[m]:\n  if a[l]<=t<a[m]:r=m-1\n  else:l=m+1\n else:\n  if a[m]<t<=a[r]:l=m+1\n  else:r=m-1\nprint(ans)\n",
[("7 0\n4 5 6 7 0 1 2","4",False),("5 3\n5 6 1 2 3","4",False),("4 9\n6 7 1 2","-1",True)])
_add("medium","consecutive-streak","Consecutive Streak","hashing","Set expansion","Find the length of the longest run of consecutive integer values, regardless of input order.","n, then n integers","Longest run length",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));s=set(d[1:1+d[0]]);best=0\nfor x in s:\n if x-1 not in s:\n  y=x\n  while y in s:y+=1\n  best=max(best,y-x)\nprint(best)\n",
[("6\n100 4 200 1 3 2","4",False),("4\n9 9 9 9","1",False),("5\n-2 -1 0 8 7","3",True)])
_add("medium","product-except-self","Product Except Self","arrays","Prefix and suffix products","For each index print the product of all other values without using division.","n, then n integers","n products",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));a=d[1:1+d[0]];out=[1]*len(a);p=1\nfor i,x in enumerate(a):out[i]=p;p*=x\np=1\nfor i in range(len(a)-1,-1,-1):out[i]*=p;p*=a[i]\nprint(*out)\n",
[("4\n1 2 3 4","24 12 8 6",False),("3\n2 0 4","0 8 0",False),("1\n7","1",True)])
_add("medium","subarray-sum-count","Subarray Sum Count","prefix-sums","Prefix frequency map","Count contiguous subarrays whose sum equals target.","n target, then n integers","Number of matching subarrays",
"import sys\nfrom collections import Counter\nd=list(map(int,sys.stdin.buffer.read().split()));n,t=d[:2];c=Counter({0:1});s=ans=0\nfor x in d[2:2+n]:s+=x;ans+=c[s-t];c[s]+=1\nprint(ans)\n",
[("5 3\n1 2 1 1 1","3",False),("3 0\n0 0 0","6",False),("4 9\n1 2 3 4","1",True)])
_add("medium","meeting-overlap","Meeting Overlap","sorting-and-intervals","Sweep line","Find the maximum number of half-open meetings [start,end) active at the same time.","n, then n start end pairs","Maximum concurrent meetings",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));n=d[0];ev=[]\nfor i in range(n):s,e=d[1+2*i:3+2*i];ev.extend(((s,1),(e,-1)))\nactive=best=0\nfor t,v in sorted(ev,key=lambda x:(x[0],x[1])):active+=v;best=max(best,active)\nprint(best)\n",
[("3\n1 4\n2 5\n5 7","2",False),("2\n0 1\n1 2","1",False),("1\n-3 9","1",True)])
_add("medium","grid-shortest","Grid Shortest Route","graphs","Breadth-first search","Find minimum orthogonal moves from top-left to bottom-right through 0 cells of a binary grid; blocked or unreachable endpoints yield -1.","r c followed by r binary rows","Shortest move count or -1",
"import sys\nfrom collections import deque\nd=sys.stdin.buffer.read().split();r,c=map(int,d[:2]);g=[list(map(int,x.decode())) for x in d[2:2+r]]\nif g[0][0] or g[-1][-1]:print(-1)\nelse:\n q=deque([(0,0)]);dist=[[-1]*c for _ in range(r)];dist[0][0]=0\n while q:\n  x,y=q.popleft()\n  for a,b in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):\n   if 0<=a<r and 0<=b<c and not g[a][b] and dist[a][b]<0:dist[a][b]=dist[x][y]+1;q.append((a,b))\n print(dist[-1][-1])\n",
[("3 4\n0000\n1100\n0000","5",False),("1 1\n0","0",False),("2 2\n01\n10","-1",True)],"dsa")
_add("medium","top-frequency","Top Frequency","hashing","Frequency ranking","Print the k most frequent values, ordered by descending frequency then ascending value.","n k, then n integers","k selected values",
"import sys\nfrom collections import Counter\nd=list(map(int,sys.stdin.buffer.read().split()));n,k=d[:2];c=Counter(d[2:2+n]);print(*sorted(c,key=lambda x:(-c[x],x))[:k])\n",
[("7 3\n4 2 4 3 2 4 2","2 4 3",False),("4 1\n9 8 8 9","8",False),("3 2\n-1 -2 -3","-3 -2",True)])
_add("medium","rpn-evaluator","RPN Evaluator","stacks","Stack evaluation","Evaluate a valid integer reverse-Polish expression using +, -, *, and truncating integer division.","Space-separated RPN tokens","Integer result",
"import sys\ns=sys.stdin.buffer.read().decode().split();st=[]\nfor x in s:\n if x not in '+-*/':st.append(int(x));continue\n b=st.pop();a=st.pop()\n if x=='+':st.append(a+b)\n elif x=='-':st.append(a-b)\n elif x=='*':st.append(a*b)\n else:st.append(int(a/b))\nprint(st[-1])\n",
[("2 1 + 3 *","9",False),("8 3 -","5",False),("7 2 /","3",True)])
_add("medium","decode-count","Decode Count","dynamic-programming","One-dimensional DP","Count ways to decode a digit string where 1..26 map to letters; leading zero has no decoding.","One digit string","Number of decodings",
"import sys\ns=sys.stdin.buffer.read().decode().strip();dp0,dp1=1,int(s[0]!='0')\nfor i in range(1,len(s)):\n cur=dp1 if s[i]!='0' else 0\n if 10<=int(s[i-1:i+1])<=26:cur+=dp0\n dp0,dp1=dp1,cur\nprint(dp1)\n",
[("226","3",False),("06","0",False),("11106","2",True)],"dsa")
_add("medium","minimum-window","Minimum Window","strings","Sliding window with counts","Find the shortest substring of source containing every target character with multiplicity; print -1 if absent.","Source token, then target token","Shortest qualifying substring",
"import sys\nfrom collections import Counter\ns,t=sys.stdin.buffer.read().decode().split();need=Counter(t);missing=len(t);left=0;best=None\nfor right,c in enumerate(s):\n if need[c]>0:missing-=1\n need[c]-=1\n while missing==0:\n  if best is None or right-left+1<best[0]:best=(right-left+1,left,right+1)\n  need[s[left]]+=1\n  if need[s[left]]>0:missing+=1\n  left+=1\nprint(s[best[1]:best[2]] if best else -1)\n",
[("ADOBECODEBANC ABC","BANC",False),("abc z","-1",False),("aaab aab","aab",True)],"programming-fundamentals")
_add("medium","three-color-sort","Three Color Sort","sorting-and-intervals","Dutch national flag","Sort an array containing only 0, 1, and 2 in-place.","n, then n values from {0,1,2}","Sorted sequence",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));a=d[1:1+d[0]];lo=i=0;hi=len(a)-1\nwhile i<=hi:\n if a[i]==0:a[lo],a[i]=a[i],a[lo];lo+=1;i+=1\n elif a[i]==2:a[i],a[hi]=a[hi],a[i];hi-=1\n else:i+=1\nprint(*a)\n",
[("6\n2 0 2 1 1 0","0 0 1 1 2 2",False),("1\n1","1",False),("4\n2 2 0 1","0 1 2 2",True)])

# Hard: 25 distinct algorithmic problems.
_add("hard","lis-length","Increasing Subsequence Length","dynamic-programming","Patience sorting","Find the length of the longest strictly increasing subsequence.","n, then n integers","Subsequence length",
"import sys\nfrom bisect import bisect_left\nd=list(map(int,sys.stdin.buffer.read().split()));t=[]\nfor x in d[1:1+d[0]]:\n i=bisect_left(t,x)\n if i==len(t):t.append(x)\n else:t[i]=x\nprint(len(t))\n",
[("8\n10 9 2 5 3 7 101 18","4",False),("5\n5 4 3 2 1","1",False),("6\n1 2 2 3 4 0","4",True)],"dsa")
_add("hard","histogram-rectangle","Histogram Rectangle","stacks","Monotonic stack","Find the maximum rectangle area under a histogram of non-negative heights.","n, then n heights","Maximum area",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));a=d[1:1+d[0]]+[0];st=[];best=0\nfor i,h in enumerate(a):\n while st and a[st[-1]]>h:\n  x=a[st.pop()];best=max(best,x*(i-(st[-1]+1 if st else 0)))\n st.append(i)\nprint(best)\n",
[("6\n2 1 5 6 2 3","10",False),("4\n0 0 0 0","0",False),("5\n3 3 3 3 3","15",True)],"dsa")
_add("hard","graph-components","Graph Components","graphs","Depth-first search","Count connected components in an undirected graph; isolated vertices are components.","n m, then m undirected edges (0-based)","Component count",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));n,m=d[:2];g=[[] for _ in range(n)];k=2\nfor _ in range(m):u,v=d[k:k+2];k+=2;g[u].append(v);g[v].append(u)\nseen=set();ans=0\nfor s in range(n):\n if s not in seen:\n  ans+=1;seen.add(s);q=[s]\n  while q:\n   for v in g[q.pop()]:\n    if v not in seen:seen.add(v);q.append(v)\nprint(ans)\n",
[("6 3\n0 1\n1 2\n4 5","3",False),("1 0","1",False),("4 3\n0 1\n1 2\n2 3","1",True)],"dsa")
_add("hard","edit-distance","Edit Distance","dynamic-programming","Levenshtein DP","Find the minimum insertions, deletions, and substitutions to transform one word into another.","Two words on separate lines","Edit distance",
"import sys\na,b=sys.stdin.buffer.read().decode().split();prev=list(range(len(b)+1))\nfor i,x in enumerate(a,1):\n cur=[i]\n for j,y in enumerate(b,1):cur.append(min(cur[-1]+1,prev[j]+1,prev[j-1]+(x!=y)))\n prev=cur\nprint(prev[-1])\n",
[("kitten\nsitting","3",False),("same\nsame","0",False),("wipro\nwrap","4",True)],"dsa")
_add("hard","spiral-matrix","Spiral Matrix Walk","arrays","Boundary simulation","Print all matrix values in clockwise spiral order, starting at the top-left.","r c, then r rows of c integers","Spiral sequence",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));r,c=d[:2];a=[d[2+i*c:2+(i+1)*c] for i in range(r)];out=[];t=0;b=r-1;l=0;rr=c-1\nwhile t<=b and l<=rr:\n out+=a[t][l:rr+1];t+=1\n for i in range(t,b+1):out.append(a[i][rr])\n rr-=1\n if t<=b:out+=a[b][l:rr+1][::-1];b-=1\n if l<=rr:\n  for i in range(b,t-1,-1):out.append(a[i][l])\n  l+=1\nprint(*out)\n",
[("3 3\n1 2 3\n4 5 6\n7 8 9","1 2 3 6 9 8 7 4 5",False),("1 4\n2 3 4 5","2 3 4 5",False),("2 1\n6\n7","6 7",True)])
_add("hard","lexicographic-toposort","Lexicographic Course Order","graphs","Kahn's algorithm","Print the lexicographically smallest topological ordering of a directed graph, or -1 if it has a cycle.","n m, then m directed edges u v (0-based)","Vertex order or -1",
"import sys,heapq\nd=list(map(int,sys.stdin.buffer.read().split()));n,m=d[:2];g=[[] for _ in range(n)];ind=[0]*n;k=2\nfor _ in range(m):u,v=d[k:k+2];k+=2;g[u].append(v);ind[v]+=1\nq=[i for i in range(n) if ind[i]==0];heapq.heapify(q);out=[]\nwhile q:\n u=heapq.heappop(q);out.append(u)\n for v in g[u]:\n  ind[v]-=1\n  if ind[v]==0:heapq.heappush(q,v)\nprint(*(out if len(out)==n else [-1]))\n",
[("4 3\n0 2\n1 2\n2 3","0 1 2 3",False),("2 2\n0 1\n1 0","-1",False),("3 0","0 1 2",True)],"dsa")
_add("hard","tree-diameter","Tree Diameter","trees","Two-pass tree traversal","Find the diameter of a tree, measured in number of edges.","n, then n-1 undirected edges (1-based)","Diameter length",
"import sys\nn=int(sys.stdin.buffer.readline());g=[[] for _ in range(n)]\nfor line in sys.stdin.buffer:\n if line.strip():u,v=map(int,line.split());u-=1;v-=1;g[u].append(v);g[v].append(u)\ndef far(s):\n dist=[-1]*n;dist[s]=0;q=[s]\n for u in q:\n  for v in g[u]:\n   if dist[v]<0:dist[v]=dist[u]+1;q.append(v)\n x=max(range(n),key=lambda i:dist[i]);return x,dist[x]\na,_=far(0);print(far(a)[1])\n",
[("5\n1 2\n2 3\n3 4\n3 5","3",False),("1","0",False),("4\n1 2\n1 3\n1 4","2",True)],"dsa")
_add("hard","coin-combinations","Coin Combination Count","dynamic-programming","Unordered coin change","Count unordered combinations of given distinct coin denominations that sum to target.","n target, then n denominations","Number of combinations",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));n,t=d[:2];dp=[0]*(t+1);dp[0]=1\nfor c in d[2:2+n]:\n for x in range(c,t+1):dp[x]+=dp[x-c]\nprint(dp[t])\n",
[("3 5\n1 2 5","4",False),("2 3\n2 4","0",False),("1 0\n7","1",True)],"dsa")
_add("hard","maximum-product-segment","Maximum Product Segment","arrays","Dynamic programming","Find the largest product of a non-empty contiguous subarray.","n, then n non-zero integers","Maximum product",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));a=d[1:1+d[0]];hi=lo=best=a[0]\nfor x in a[1:]:\n hi,lo=max(x,hi*x,lo*x),min(x,hi*x,lo*x);best=max(best,hi)\nprint(best)\n",
[("4\n2 3 -2 4","6",False),("3\n-2 0 -1","0",False),("3\n-2 3 -4","24",True)])
_add("hard","kmp-overlap-count","Overlapping Pattern Count","strings","Knuth-Morris-Pratt","Count all occurrences of pattern in text, including overlapping matches.","Text token then pattern token","Occurrence count",
"import sys\ns,p=sys.stdin.buffer.read().split();pi=[0]*len(p);j=0\nfor i in range(1,len(p)):\n while j and p[i]!=p[j]:j=pi[j-1]\n if p[i]==p[j]:j+=1\n pi[i]=j\nj=ans=0\nfor c in s:\n while j and c!=p[j]:j=pi[j-1]\n if c==p[j]:j+=1\n if j==len(p):ans+=1;j=pi[j-1]\nprint(ans)\n",
[("aaaaa aa","4",False),("abcdef gh","0",False),("abababa aba","3",True)],"programming-fundamentals")
_add("hard","binary-matrix-rectangle","Binary Matrix Rectangle","dynamic-programming","Histogram per row","Find the largest all-1 rectangle in a binary matrix.","r c followed by r rows of binary digits","Maximum rectangle area",
"import sys\nd=sys.stdin.buffer.read().split();r,c=map(int,d[:2]);h=[0]*c;best=0\nfor row in d[2:2+r]:\n for j,x in enumerate(row):h[j]=h[j]+1 if x==49 else 0\n st=[]\n for i in range(c+1):\n  cur=h[i] if i<c else 0\n  while st and h[st[-1]]>cur:\n   z=h[st.pop()];best=max(best,z*(i-(st[-1]+1 if st else 0)))\n  st.append(i)\nprint(best)\n",
[("4 5\n10100\n10111\n11111\n10010","6",False),("1 3\n000","0",False),("2 2\n11\n11","4",True)],"dsa")
_add("hard","minimum-jumps","Minimum Jumps to End","dynamic-programming","Greedy reach frontier","Each value is the maximum forward jump from that index. Find minimum jumps to the last index, or -1.","n, then n non-negative jump lengths","Minimum jump count or -1",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));a=d[1:1+d[0]];n=len(a)\nif n<=1:print(0)\nelse:\n jumps=end=far=0;ans=-1\n for i in range(n-1):\n  far=max(far,i+a[i])\n  if i==end:\n   if far<=i:break\n   jumps+=1;end=far\n   if end>=n-1:ans=jumps;break\n print(ans)\n",
[("5\n2 3 1 1 4","2",False),("5\n3 2 1 0 4","-1",False),("1\n0","0",True)],"dsa")
_add("hard","weighted-scheduling","Weighted Job Scheduling","dynamic-programming","Binary search DP","Choose non-overlapping jobs to maximize total profit; a job may start when another ends.","n, then n lines start end profit","Maximum profit",
"import sys\nfrom bisect import bisect_right\nd=list(map(int,sys.stdin.buffer.read().split()));n=d[0];jobs=sorted((d[i],d[i+1],d[i+2]) for i in range(1,3*n+1,3));ends=[x[1] for x in jobs];dp=[0]\nfor i,(_,e,p) in enumerate(jobs):dp.append(max(dp[-1],p+dp[bisect_right(ends,jobs[i][0],0,i)]))\nprint(dp[-1])\n",
[("4\n1 3 50\n2 4 10\n3 5 40\n3 6 70","120",False),("1\n0 2 8","8",False),("3\n1 2 5\n2 3 6\n1 3 20","20",True)],"dsa")
_add("hard","unweighted-path","Unweighted Route Length","graphs","Breadth-first search","Find shortest edge count between source and target in an undirected graph; print -1 if disconnected.","n m s t, then m edges (0-based)","Shortest edge count or -1",
"import sys\nfrom collections import deque\nd=list(map(int,sys.stdin.buffer.read().split()));n,m,s,t=d[:4];g=[[] for _ in range(n)];k=4\nfor _ in range(m):u,v=d[k:k+2];k+=2;g[u].append(v);g[v].append(u)\ndist=[-1]*n;dist[s]=0;q=deque([s])\nwhile q:\n u=q.popleft()\n for v in g[u]:\n  if dist[v]<0:dist[v]=dist[u]+1;q.append(v)\nprint(dist[t])\n",
[("5 5 0 4\n0 1\n0 2\n2 1\n1 4\n2 3","2",False),("3 1 0 2\n0 1","-1",False),("1 0 0 0","0",True)],"dsa")
_add("hard","obstacle-path-count","Obstacle Path Count","dynamic-programming","Grid DP","Count paths from top-left to bottom-right moving only right or down; cells marked 1 are blocked.","r c followed by r rows of 0/1 integers","Path count",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));r,c=d[:2];a=[d[2+i*c:2+(i+1)*c] for i in range(r)];dp=[0]*c;dp[0]=1\nfor i in range(r):\n for j in range(c):\n  if a[i][j]:dp[j]=0\n  elif j:dp[j]+=dp[j-1]\nprint(dp[-1])\n",
[("3 3\n0 0 0\n0 1 0\n0 0 0","2",False),("1 1\n0","1",False),("2 2\n1 0\n0 0","0",True)],"dsa")
_add("hard","word-break","Word Break","dynamic-programming","Prefix DP","Determine if a string can be segmented into dictionary words.","String token; integer k; then k dictionary tokens","YES or NO",
"import sys\na=sys.stdin.buffer.read().decode().split();s=a[0];words=set(a[2:]);dp=[False]*(len(s)+1);dp[0]=True\nfor i in range(1,len(s)+1):dp[i]=any(dp[j] and s[j:i] in words for j in range(i))\nprint('YES' if dp[-1] else 'NO')\n",
[("applepen 2 apple pen","YES",False),("catsand 3 cats dog sand","NO",False),("aaaa 2 aa a","YES",True)],"dsa")
_add("hard","matrix-chain","Matrix Chain Cost","dynamic-programming","Interval DP","Given matrix dimensions p0..pn, find the minimum scalar multiplications needed for their product.","n, then n+1 positive dimensions","Minimum multiplication count",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));n=d[0];p=d[1:2+n];dp=[[0]*n for _ in range(n)]\nfor length in range(2,n+1):\n for i in range(n-length+1):\n  j=i+length-1;dp[i][j]=min(dp[i][k]+dp[k+1][j]+p[i]*p[k+1]*p[j+1] for k in range(i,j))\nprint(dp[0][n-1])\n",
[("3\n10 30 5 60","4500",False),("1\n4 7","0",False),("3\n1 2 3 4","18",True)],"dsa")
_add("hard","palindrome-cuts","Palindrome Cuts","dynamic-programming","Palindrome partition DP","Find the minimum cuts needed to split a string into palindromic substrings.","One lowercase string","Minimum cuts",
"import sys\ns=sys.stdin.buffer.readline().decode().strip();n=len(s);pal=[[False]*n for _ in range(n)];cuts=list(range(n))\nfor r in range(n):\n for l in range(r+1):\n  if s[l]==s[r] and (r-l<2 or pal[l+1][r-1]):\n   pal[l][r]=True;cuts[r]=0 if l==0 else min(cuts[r],cuts[l-1]+1)\nprint(cuts[-1])\n",
[("aab","1",False),("racecar","0",False),("abacdc","1",True)],"dsa")
_add("hard","lcs-length","Common Subsequence Length","dynamic-programming","Two-sequence DP","Find the length of the longest common subsequence of two strings.","Two lines with strings","LCS length",
"import sys\na,b=sys.stdin.buffer.read().decode().split();dp=[0]*(len(b)+1)\nfor x in a:\n prev=0\n for j,y in enumerate(b,1):old=dp[j];dp[j]=prev+1 if x==y else max(dp[j],dp[j-1]);prev=old\nprint(dp[-1])\n",
[("abcde ace","3",False),("abc def","0",False),("AGGTAB GXTXAYB","4",True)],"dsa")
_add("hard","zero-one-route","Zero-One Route Cost","graphs","0-1 BFS","Find the minimum path cost in a directed graph whose edge weights are 0 or 1.","n m s t, then directed edges u v w","Minimum cost or -1",
"import sys\nfrom collections import deque\nd=list(map(int,sys.stdin.buffer.read().split()));n,m,s,t=d[:4];g=[[] for _ in range(n)];k=4\nfor _ in range(m):u,v,w=d[k:k+3];k+=3;g[u].append((v,w))\ndist=[10**9]*n;dist[s]=0;q=deque([s])\nwhile q:\n u=q.popleft()\n for v,w in g[u]:\n  if dist[v]>dist[u]+w:dist[v]=dist[u]+w;(q.appendleft if w==0 else q.append)(v)\nprint(-1 if dist[t]==10**9 else dist[t])\n",
[("4 5 0 3\n0 1 1\n0 2 0\n2 1 0\n1 3 1\n2 3 1","1",False),("2 0 0 1","-1",False),("1 0 0 0","0",True)],"dsa")
_add("hard","max-increasing-sum","Maximum Increasing Subsequence Sum","dynamic-programming","Subsequence DP","Find the maximum sum of a strictly increasing subsequence; a subsequence must be non-empty.","n, then n integers","Maximum subsequence sum",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));a=d[1:1+d[0]];dp=a[:]\nfor i in range(len(a)):\n for j in range(i):\n  if a[j]<a[i]:dp[i]=max(dp[i],dp[j]+a[i])\nprint(max(dp))\n",
[("5\n1 101 2 3 100","106",False),("4\n-8 -3 -5 -1","-1",False),("4\n4 3 2 1","4",True)],"dsa")
_add("hard","tree-level-width","Tree Level Width","trees","Breadth-first traversal","Given a binary tree as n records (value left-index right-index; -1 means absent), find the maximum number of nodes at any depth. Root is record 0.","n, then n value left right records","Maximum level width",
"import sys\nz=list(map(int,sys.stdin.buffer.read().split()));n=z[0];a=[z[1+3*i:4+3*i] for i in range(n)];q=[0];head=0;best=0\nwhile head<len(q):\n end=len(q);best=max(best,end-head)\n for j in range(head,end):\n  u=q[j]\n  if a[u][1]>=0:q.append(a[u][1])\n  if a[u][2]>=0:q.append(a[u][2])\n head=end\nprint(best)\n",
[("5\n1 1 2\n2 3 4\n3 -1 -1\n4 -1 -1\n5 -1 -1","2",False),("1\n9 -1 -1","1",False),("3\n1 1 2\n2 -1 -1\n3 -1 -1","2",True)],"dsa")
_add("hard","max-flow","Network Maximum Flow","graphs","Edmonds-Karp","Find maximum flow from source to sink in a directed network with non-negative capacities.","n m s t, then m edges u v capacity","Maximum flow",
"import sys\nfrom collections import deque\nd=list(map(int,sys.stdin.buffer.read().split()));n,m,s,t=d[:4];cap=[[0]*n for _ in range(n)];k=4\nfor _ in range(m):u,v,c=d[k:k+3];k+=3;cap[u][v]+=c\nflow=0\nwhile True:\n par=[-1]*n;par[s]=s;q=deque([s])\n while q and par[t]<0:\n  u=q.popleft()\n  for v in range(n):\n   if par[v]<0 and cap[u][v]>0:par[v]=u;q.append(v)\n if par[t]<0:break\n f=10**30;v=t\n while v!=s:f=min(f,cap[par[v]][v]);v=par[v]\n v=t\n while v!=s:u=par[v];cap[u][v]-=f;cap[v][u]+=f;v=u\n flow+=f\nprint(flow)\n",
[("4 5 0 3\n0 1 3\n0 2 2\n1 2 1\n1 3 2\n2 3 4","5",False),("2 0 0 1","0",False),("2 1 0 1\n0 1 7","7",True)],"dsa")
_add("hard","subset-sum-nearest","Subset Sum Nearest","dynamic-programming","Bitset subset sum","Find the largest subset sum not exceeding capacity.","n capacity, then n non-negative values","Best achievable sum",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));n,c=d[:2];bits=1\nfor x in d[2:2+n]:bits|=bits<<x\nprint((bits&((1<<(c+1))-1)).bit_length()-1)\n",
[("4 10\n3 4 8 5","9",False),("3 0\n1 2 3","0",False),("3 7\n2 3 6","6",True)],"dsa")
_add("hard","minimum-window-sort","Minimum Window Sort","sorting-and-intervals","Boundary expansion","Find the shortest subarray which, if sorted, makes the whole array non-decreasing; print 0 if already sorted.","n, then n integers","Shortest subarray length",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));a=d[1:1+d[0]];s=sorted(a);l=0;r=len(a)-1\nwhile l<len(a) and a[l]==s[l]:l+=1\nwhile r>=l and a[r]==s[r]:r-=1\nprint(max(0,r-l+1))\n",
[("5\n1 3 5 4 2","4",False),("4\n1 2 3 4","0",False),("3\n3 2 1","3",True)])

# Advanced: 25 separate higher-tier data-structure and algorithm tasks.
_add("advanced","weighted-shortest-path","Weighted Shortest Path","graphs","Dijkstra","Find minimum path weight in an undirected non-negative weighted graph from s to t; print -1 if disconnected.","n m s t, then m lines u v weight (0-based)","Shortest weight or -1",
"import sys,heapq\nd=list(map(int,sys.stdin.buffer.read().split()));n,m,s,t=d[:4];g=[[] for _ in range(n)];k=4\nfor _ in range(m):u,v,w=d[k:k+3];k+=3;g[u].append((v,w));g[v].append((u,w))\ndist=[10**30]*n;dist[s]=0;q=[(0,s)]\nwhile q:\n z,u=heapq.heappop(q)\n if z!=dist[u]:continue\n for v,w in g[u]:\n  nd=z+w\n  if nd<dist[v]:dist[v]=nd;heapq.heappush(q,(nd,v))\nprint(-1 if dist[t]==10**30 else dist[t])\n",
[("5 5 0 4\n0 1 4\n0 2 2\n2 1 1\n1 4 5\n2 3 8","8",False),("2 0 0 1","-1",False),("1 0 0 0","0",True)],"dsa")
_add("advanced","zero-one-knapsack","Zero-One Knapsack","dynamic-programming","Capacity DP","Choose each item at most once to maximize value without exceeding capacity.","n capacity, n weights, n values","Maximum value",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));n,c=d[:2];w=d[2:2+n];v=d[2+n:2+2*n];dp=[0]*(c+1)\nfor a,b in zip(w,v):\n for x in range(c,a-1,-1):dp[x]=max(dp[x],dp[x-a]+b)\nprint(dp[c])\n",
[("4 7\n1 3 4 5\n1 4 5 7","9",False),("3 0\n1 2 3\n9 8 7","0",False),("3 5\n2 3 4\n4 5 7","9",True)],"dsa")
_add("advanced","inversion-total","Inversion Total","sorting-and-intervals","Merge-sort counting","Count pairs i<j where a[i]>a[j].","n, then n integers","Inversion count",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));a=d[1:1+d[0]];tmp=[0]*len(a)\ndef sort(l,r):\n if r-l<2:return 0\n m=(l+r)//2;ans=sort(l,m)+sort(m,r);i,j,k=l,m,l\n while i<m and j<r:\n  if a[i]<=a[j]:tmp[k]=a[i];i+=1\n  else:tmp[k]=a[j];j+=1;ans+=m-i\n  k+=1\n while i<m:tmp[k]=a[i];i+=1;k+=1\n while j<r:tmp[k]=a[j];j+=1;k+=1\n a[l:r]=tmp[l:r];return ans\nprint(sort(0,len(a)))\n",
[("5\n2 4 1 3 5","3",False),("4\n1 2 3 4","0",False),("4\n4 3 2 1","6",True)],"dsa")
_add("advanced","fenwick-prefix-ops","Fenwick Prefix Operations","binary-indexed-tree","Fenwick tree","Process point increments and inclusive prefix-sum queries on a zero-based array.","n q, n values, then q operations: 1 index delta or 2 index","One result per type-2 operation",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));n,q=d[:2];a=d[2:2+n];b=[0]*(n+1)\ndef add(i,x):\n i+=1\n while i<=n:b[i]+=x;i+=i&-i\ndef pref(i):\n s=0;i+=1\n while i:s+=b[i];i-=i&-i\n return s\nfor i,x in enumerate(a):add(i,x)\nout=[];k=2+n\nfor _ in range(q):\n op,i=d[k:k+2];k+=2\n if op==1:add(i,d[k]);k+=1\n else:out.append(str(pref(i)))\nprint('\\n'.join(out))\n",
[("4 4\n2 1 3 4\n2 2\n1 1 5\n2 2\n2 3","6\n11\n15",False),("1 2\n-3\n2 0\n1 0 8","-3",False),("3 3\n0 0 0\n1 2 -4\n2 2\n2 1","-4\n0",True)],"dsa")
_add("advanced","prefix-trie-count","Prefix Trie Count","trie","Trie insertion and lookup","For each prefix query, count inserted words that begin with it; duplicate input words count separately.","n q, n lowercase words, then q lowercase prefixes","One count per query",
"import sys\nz=sys.stdin.buffer.read().split();n,q=map(int,z[:2]);words=z[2:2+n];queries=z[2+n:2+n+q];root={}\nfor w in words:\n u=root\n for c in w:\n  u=u.setdefault(c,{})\n  u[None]=u.get(None,0)+1\nout=[]\nfor p in queries:\n u=root\n for c in p:\n  if c not in u:u=None;break\n  u=u[c]\n out.append(str(u.get(None,0) if u else 0))\nprint('\\n'.join(out))\n",
[("5 3\nwipro\nwise\nwinter\nwire\nwipro\nwi\nwip\nz","5\n2\n0",False),("2 2\nalpha\nbeta\na\nbe","1\n1",False),("3 2\nabc\nabd\nab\nab\nabc","3\n1",True)],"dsa")
_add("advanced","segment-range-min","Segment Range Minimum","segment-trees","Segment tree","Support point assignments and inclusive range-minimum queries. Operation 1 i x assigns a[i]=x; operation 2 l r queries min.","n q, n values, then q operations","One minimum per type-2 operation",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));n,q=d[:2];size=1\nwhile size<n:size*=2\nt=[10**30]*(2*size)\nfor i,x in enumerate(d[2:2+n]):t[size+i]=x\nfor i in range(size-1,0,-1):t[i]=min(t[2*i],t[2*i+1])\nk=2+n;out=[]\nfor _ in range(q):\n op=d[k];k+=1\n if op==1:\n  i,x=d[k:k+2];k+=2;i+=size;t[i]=x;i//=2\n  while i:t[i]=min(t[2*i],t[2*i+1]);i//=2\n else:\n  l,r=d[k:k+2];k+=2;l+=size;r+=size;ans=10**30\n  while l<=r:\n   if l%2:ans=min(ans,t[l]);l+=1\n   if r%2==0:ans=min(ans,t[r]);r-=1\n   l//=2;r//=2\n  out.append(str(ans))\nprint('\\n'.join(out))\n",
[("4 3\n5 2 7 1\n2 1 3\n1 3 8\n2 1 3","1\n2",False),("1 1\n-4\n2 0 0","-4",False),("3 2\n8 6 9\n1 1 10\n2 0 2","8",True)],"dsa")
_add("advanced","minimum-spanning-cost","Minimum Spanning Cost","graphs","Kruskal and DSU","Find the cost of a minimum spanning tree of an undirected weighted graph; print -1 if disconnected.","n m, then m edges u v weight (0-based)","MST cost or -1",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));n,m=d[:2];edges=[tuple(d[i:i+3]) for i in range(2,2+3*m,3)];p=list(range(n))\ndef find(x):\n while p[x]!=x:p[x]=p[p[x]];x=p[x]\n return x\nans=used=0\nfor w,u,v in sorted((w,u,v) for u,v,w in edges):\n a,b=find(u),find(v)\n if a!=b:p[a]=b;ans+=w;used+=1\nprint(ans if used==n-1 else (-1 if n>1 else 0))\n",
[("4 5\n0 1 1\n1 2 2\n2 3 1\n0 3 4\n0 2 3","4",False),("3 1\n0 1 9","-1",False),("1 0","0",True)],"dsa")
_add("advanced","strong-components","Strongly Connected Groups","graphs","Kosaraju's algorithm","Count strongly connected components in a directed graph.","n m, then m directed edges u v (0-based)","Component count",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));n,m=d[:2];g=[[] for _ in range(n)];rg=[[] for _ in range(n)];k=2\nfor _ in range(m):u,v=d[k:k+2];k+=2;g[u].append(v);rg[v].append(u)\nseen=[0]*n;order=[]\ndef dfs(u):\n seen[u]=1\n for v in g[u]:\n  if not seen[v]:dfs(v)\n order.append(u)\nfor i in range(n):\n if not seen[i]:dfs(i)\nseen=[0]*n;ans=0\ndef rev(u):\n seen[u]=1\n for v in rg[u]:\n  if not seen[v]:rev(v)\nfor u in reversed(order):\n if not seen[u]:ans+=1;rev(u)\nprint(ans)\n",
[("5 5\n0 1\n1 0\n1 2\n2 3\n3 2","3",False),("1 0","1",False),("3 3\n0 1\n1 2\n2 0","1",True)],"dsa")
_add("advanced","lca-queries","Lowest Common Ancestor","trees","Binary lifting","Answer lowest-common-ancestor queries in a rooted tree whose root is vertex 0.","n q, n-1 edges u v, then q node pairs; all vertices zero-based","One LCA per query",
"import sys\nz=list(map(int,sys.stdin.buffer.read().split()));n,q=z[:2];g=[[] for _ in range(n)];k=2\nfor _ in range(n-1):u,v=z[k:k+2];k+=2;g[u].append(v);g[v].append(u)\nlg=n.bit_length();up=[[0]*n for _ in range(lg)];dep=[0]*n;order=[0]\nfor u in order:\n for v in g[u]:\n  if v!=up[0][u] and v!=0:up[0][v]=u;dep[v]=dep[u]+1;order.append(v)\nfor j in range(1,lg):\n for v in range(n):up[j][v]=up[j-1][up[j-1][v]]\ndef lca(a,b):\n if dep[a]<dep[b]:a,b=b,a\n diff=dep[a]-dep[b]\n for j in range(lg):\n  if diff>>j&1:a=up[j][a]\n if a==b:return a\n for j in range(lg-1,-1,-1):\n  if up[j][a]!=up[j][b]:a=up[j][a];b=up[j][b]\n return up[0][a]\nout=[]\nfor _ in range(q):out.append(str(lca(z[k],z[k+1])));k+=2\nprint('\\n'.join(out))\n",
[("5 3\n0 1\n0 2\n1 3\n1 4\n3 4\n2 4\n3 2","1\n0\n0",False),("1 1\n0 0","0",False),("3 2\n0 1\n1 2\n2 1\n0 2","1\n0",True)],"dsa")
_add("advanced","maximum-xor-pair","Maximum XOR Pair","bit-manipulation","Bitwise greedy","Find the maximum bitwise XOR among any pair of distinct array positions.","n, then n non-negative integers","Maximum pair XOR",
"import sys\na=list(map(int,sys.stdin.buffer.read().split()))[1:];mask=ans=0\nfor b in range(max(a).bit_length()-1,-1,-1):\n mask|=1<<b;pref={x&mask for x in a};cand=ans|1<<b\n if any((cand^p) in pref for p in pref):ans=cand\nprint(ans)\n",
[("5\n3 10 5 25 2","28",False),("2\n0 0","0",False),("4\n1 2 4 8","12",True)],"dsa")
_add("advanced","fibonacci-modulo","Fibonacci Modulo","number-theory","Fast doubling","Print the n-th Fibonacci number modulo m, with F0=0 and F1=1.","n m, where m is positive","F(n) modulo m",
"import sys\nn,m=map(int,sys.stdin.buffer.read().split())\ndef fib(k):\n if k==0:return (0,1)\n a,b=fib(k//2);c=a*(2*b-a)%m;d=(a*a+b*b)%m\n return (d,(c+d)%m) if k&1 else (c,d)\nprint(fib(n)[0])\n",
[("10 1000","55",False),("0 7","0",False),("1000000000000 1000000007","730695249",True)],"programming-fundamentals")
_add("advanced","longest-palindrome-length","Longest Palindrome Length","strings","Manacher's algorithm","Find the length of the longest palindromic substring.","One string token","Palindrome length",
"import sys\ns=sys.stdin.buffer.readline().decode().strip();t='#'+'#'.join(s)+'#';p=[0]*len(t);c=r=best=0\nfor i in range(len(t)):\n if i<r:p[i]=min(r-i,p[2*c-i])\n while i-p[i]-1>=0 and i+p[i]+1<len(t) and t[i-p[i]-1]==t[i+p[i]+1]:p[i]+=1\n if i+p[i]>r:c=i;r=i+p[i]\n best=max(best,p[i])\nprint(best)\n",
[("babad","3",False),("cbbd","2",False),("a","1",True)],"programming-fundamentals")
_add("advanced","sparse-range-min","Sparse Range Minimum","sparse-tables","Idempotent range query","Answer static inclusive range-minimum queries in an integer array.","n q, n values, then q pairs l r","One minimum per query",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));n,q=d[:2];a=d[2:2+n];st=[a];j=1\nwhile (1<<j)<=n:\n prev=st[-1];length=1<<j;st.append([min(prev[i],prev[i+(length>>1)]) for i in range(n-length+1)]);j+=1\nout=[];k=2+n\nfor _ in range(q):l,r=d[k:k+2];k+=2;p=(r-l+1).bit_length()-1;out.append(str(min(st[p][l],st[p][r-(1<<p)+1])))\nprint('\\n'.join(out))\n",
[("6 3\n4 6 1 5 7 3\n0 2\n2 5\n3 3","1\n1\n5",False),("1 1\n-9\n0 0","-9",False),("4 1\n8 2 6 4\n1 3","2",True)],"dsa")
_add("advanced","smaller-to-right","Smaller Values to the Right","binary-indexed-tree","Coordinate compression and Fenwick tree","For each array position, count strictly smaller values to its right.","n, then n integers","One count per position",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));a=d[1:1+d[0]];vals=sorted(set(a));rank={x:i+1 for i,x in enumerate(vals)};bit=[0]*(len(vals)+1);out=[0]*len(a)\nfor i in range(len(a)-1,-1,-1):\n x=rank[a[i]];j=x-1\n while j:out[i]+=bit[j];j-=j&-j\n j=x\n while j<len(bit):bit[j]+=1;j+=j&-j\nprint(*out)\n",
[("5\n5 2 6 1 3","3 1 2 0 0",False),("3\n1 1 1","0 0 0",False),("4\n4 3 2 1","3 2 1 0",True)],"dsa")
_add("advanced","bridge-count","Bridge Count","graphs","Tarjan low-link","Count bridges in an undirected graph; a bridge is an edge whose removal increases component count.","n m, then m edges u v (0-based)","Bridge count",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));n,m=d[:2];g=[[] for _ in range(n)]\nfor i in range(m):u,v=d[2+2*i:4+2*i];g[u].append((v,i));g[v].append((u,i))\nt=0;ans=0;tin=[-1]*n;low=[0]*n\ndef dfs(u,pe=-1):\n global t,ans;tin[u]=low[u]=t;t+=1\n for v,e in g[u]:\n  if e==pe:continue\n  if tin[v]>=0:low[u]=min(low[u],tin[v])\n  else:dfs(v,e);low[u]=min(low[u],low[v]);ans+=low[v]>tin[u]\nfor i in range(n):\n if tin[i]<0:dfs(i)\nprint(ans)\n",
[("5 5\n0 1\n1 2\n2 0\n1 3\n3 4","2",False),("3 3\n0 1\n1 2\n2 0","0",False),("2 1\n0 1","1",True)],"dsa")
_add("advanced","bipartite-audit","Bipartite Audit","graphs","Graph two-coloring","Determine whether an undirected graph can be colored with two colors so adjacent vertices differ.","n m, then m edges u v","YES or NO",
"import sys\nfrom collections import deque\nd=list(map(int,sys.stdin.buffer.read().split()));n,m=d[:2];g=[[] for _ in range(n)]\nfor i in range(m):u,v=d[2+2*i:4+2*i];g[u].append(v);g[v].append(u)\nc=[-1]*n;ok=True\nfor s in range(n):\n if c[s]<0:\n  c[s]=0;q=deque([s])\n  while q:\n   u=q.popleft()\n   for v in g[u]:\n    if c[v]<0:c[v]=c[u]^1;q.append(v)\n    elif c[v]==c[u]:ok=False\nprint('YES' if ok else 'NO')\n",
[("4 4\n0 1\n1 2\n2 3\n3 0","YES",False),("3 3\n0 1\n1 2\n2 0","NO",False),("1 0","YES",True)],"dsa")
_add("advanced","maximum-xor-subarray","Maximum XOR Subarray","bit-manipulation","Prefix XOR trie","Find the maximum XOR of any non-empty contiguous subarray.","n, then n non-negative integers","Maximum subarray XOR",
"import sys\na=list(map(int,sys.stdin.buffer.read().split()))[1:];tr=[[-1,-1]];best=0;px=0\nfor x in [0]+a:\n px^=x;u=0;z=0\n for b in range(max(1,px.bit_length(),max(a).bit_length())-1,-1,-1):\n  bit=px>>b&1;want=bit^1\n  if tr[u][want]>=0:z|=1<<b;u=tr[u][want]\n  else:u=tr[u][bit]\n best=max(best,z);u=0\n for b in range(max(1,px.bit_length(),max(a).bit_length())-1,-1,-1):\n  bit=px>>b&1\n  if tr[u][bit]<0:tr[u][bit]=len(tr);tr.append([-1,-1])\n  u=tr[u][bit]\nprint(best)\n",
[("5\n8 1 2 12 7","15",False),("1\n5","5",False),("4\n1 2 3 4","7",True)],"dsa")
_add("advanced","dag-longest-path","DAG Longest Path","graphs","Topological dynamic programming","Find the maximum path weight from source s to target t in a weighted directed acyclic graph; print -1 if unreachable.","n m s t, then m edges u v weight","Maximum weight or -1",
"import sys,heapq\nd=list(map(int,sys.stdin.buffer.read().split()));n,m,s,t=d[:4];g=[[] for _ in range(n)];ind=[0]*n;k=4\nfor _ in range(m):u,v,w=d[k:k+3];k+=3;g[u].append((v,w));ind[v]+=1\nq=[i for i in range(n) if ind[i]==0];heapq.heapify(q);order=[]\nwhile q:\n u=heapq.heappop(q);order.append(u)\n for v,w in g[u]:\n  ind[v]-=1\n  if ind[v]==0:heapq.heappush(q,v)\ndp=[-10**30]*n;dp[s]=0\nfor u in order:\n for v,w in g[u]:dp[v]=max(dp[v],dp[u]+w)\nprint(-1 if dp[t]==-10**30 else dp[t])\n",
[("5 5 0 4\n0 1 3\n0 2 2\n1 3 4\n2 3 8\n3 4 1","11",False),("2 0 0 1","-1",False),("3 2 0 2\n0 1 -2\n1 2 5","3",True)],"dsa")
_add("advanced","articulation-count","Critical Vertex Count","graphs","Tarjan articulation points","Count articulation vertices in an undirected graph; removing such a vertex increases component count.","n m, then m edges u v","Articulation vertex count",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));n,m=d[:2];g=[[] for _ in range(n)]\nfor i in range(m):u,v=d[2+2*i:4+2*i];g[u].append(v);g[v].append(u)\nt=0;tin=[-1]*n;low=[0]*n;art=set()\ndef dfs(u,p=-1):\n global t;tin[u]=low[u]=t;t+=1;children=0\n for v in g[u]:\n  if v==p:continue\n  if tin[v]>=0:low[u]=min(low[u],tin[v])\n  else:\n   dfs(v,u);low[u]=min(low[u],low[v]);children+=1\n   if p!=-1 and low[v]>=tin[u]:art.add(u)\n if p==-1 and children>1:art.add(u)\nfor u in range(n):\n if tin[u]<0:dfs(u)\nprint(len(art))\n",
[("5 5\n0 1\n1 2\n2 0\n1 3\n3 4","2",False),("3 3\n0 1\n1 2\n2 0","0",False),("4 3\n0 1\n1 2\n2 3","2",True)],"dsa")
_add("advanced","range-add-point","Range Add Point Query","segment-trees","Lazy difference Fenwick","Apply range additions and answer point-value queries on an initially zero array.","n q, then q operations: 1 l r x adds x inclusive; 2 i queries value","One value per type-2 query",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));n,q=d[:2];b=[0]*(n+2)\ndef add(i,x):\n i+=1\n while i<len(b):b[i]+=x;i+=i&-i\ndef pref(i):\n s=0;i+=1\n while i:s+=b[i];i-=i&-i\n return s\nk=2;out=[]\nfor _ in range(q):\n op=d[k];k+=1\n if op==1:l,r,x=d[k:k+3];k+=3;add(l,x);add(r+1,-x)\n else:i=d[k];k+=1;out.append(str(pref(i)))\nprint('\\n'.join(out))\n",
[("5 4\n1 1 3 4\n2 2\n1 2 4 -1\n2 2","4\n3",False),("1 2\n1 0 0 7\n2 0","7",False),("3 3\n1 0 2 5\n1 1 1 -2\n2 1","3",True)],"dsa")
_add("advanced","mo-distinct-range","Distinct Range Queries","sorting-and-intervals","Mo's algorithm","Answer offline range queries asking how many distinct values occur in each inclusive array range.","n q, n values, then q pairs l r","One distinct count per query in input order",
"import sys,math\nd=list(map(int,sys.stdin.buffer.read().split()));n,q=d[:2];a=d[2:2+n];w=max(1,int(math.sqrt(n)));queries=[];k=2+n\nfor i in range(q):l,r=d[k:k+2];k+=2;queries.append((l,r,i))\nqueries.sort(key=lambda x:(x[0]//w,x[1] if (x[0]//w)%2==0 else -x[1]));freq={};cur=ans=0;L=0;R=-1;out=[0]*q\ndef add(x,delta):\n global ans;old=freq.get(x,0);new=old+delta;freq[x]=new;ans+=(new>0)-(old>0)\nfor l,r,i in queries:\n while L>l:L-=1;add(a[L],1)\n while R<r:R+=1;add(a[R],1)\n while L<l:add(a[L],-1);L+=1\n while R>r:add(a[R],-1);R-=1\n out[i]=ans\nprint('\\n'.join(map(str,out)))\n",
[("6 3\n1 2 1 3 2 4\n0 3\n1 4\n2 5","3\n3\n4",False),("3 1\n7 7 7\n0 2","1",False),("4 2\n1 2 3 4\n1 2\n0 3","2\n4",True)],"dsa")
_add("advanced","suffix-array","Suffix Array","strings","Prefix doubling","Print zero-based starting indices of all suffixes in lexicographic order.","One lowercase string token","Suffix indices",
"import sys\ns=sys.stdin.buffer.readline().strip();n=len(s);sa=list(range(n));rank=list(s);k=1\nwhile k<n:\n sa.sort(key=lambda i:(rank[i],rank[i+k] if i+k<n else -1));nr=[0]*n\n for j in range(1,n):\n  a,b=sa[j-1],sa[j];nr[b]=nr[a]+((rank[a],rank[a+k] if a+k<n else -1)!=(rank[b],rank[b+k] if b+k<n else -1))\n rank=nr\n if rank[sa[-1]]==n-1:break\n k*=2\nprint(*sa)\n",
[("banana","5 3 1 0 4 2",False),("a","0",False),("mississippi","10 7 4 1 0 9 8 6 3 5 2",True)],"programming-fundamentals")
_add("advanced","n-queens-count","N-Queens Count","backtracking","Bitmask search","Count placements of n queens on an n by n board so no two attack each other.","One integer n (1 <= n <= 14)","Number of valid boards",
"import sys\nn=int(sys.stdin.buffer.read());mask=(1<<n)-1\ndef dfs(cols,diag1,diag2):\n if cols==mask:return 1\n ans=0;avail=mask&~(cols|diag1|diag2)\n while avail:\n  bit=avail&-avail;avail-=bit;ans+=dfs(cols|bit,(diag1|bit)<<1&mask,(diag2|bit)>>1)\n return ans\nprint(dfs(0,0,0))\n",
[("4","2",False),("1","1",False),("5","10",True)],"dsa")
_add("advanced","no-adjacent-ones","No Adjacent One Bits","dynamic-programming","Binary digit DP","Count integers x in [0,n] whose binary representation has no adjacent 1 bits.","One non-negative integer n","Count",
"import sys\nn=int(sys.stdin.buffer.read());bits=bin(n)[2:];fib=[1,2]\nwhile len(fib)<len(bits):fib.append(fib[-1]+fib[-2])\nans=0;prev=0;valid=True\nfor i,c in enumerate(bits):\n if c=='1':\n  ans+=fib[len(bits)-i-1]\n  if prev:valid=False;break\n  prev=1\n else:prev=0\nprint(ans+int(valid))\n",
[("5","5",False),("0","1",False),("10","8",True)],"dsa")
_add("advanced","range-sum-segtree","Dynamic Range Sum","segment-trees","Segment tree","Support point additions and inclusive range-sum queries.","n q, n values, then q operations: 1 i delta or 2 l r","One sum per query",
"import sys\nd=list(map(int,sys.stdin.buffer.read().split()));n,q=d[:2];size=1\nwhile size<n:size*=2\nt=[0]*(2*size)\nfor i,x in enumerate(d[2:2+n]):t[size+i]=x\nfor i in range(size-1,0,-1):t[i]=t[2*i]+t[2*i+1]\nk=2+n;out=[]\nfor _ in range(q):\n op=d[k];k+=1\n if op==1:\n  i,x=d[k:k+2];k+=2;i+=size;t[i]+=x;i//=2\n  while i:t[i]=t[2*i]+t[2*i+1];i//=2\n else:\n  l,r=d[k:k+2];k+=2;l+=size;r+=size;s=0\n  while l<=r:\n   if l%2:s+=t[l];l+=1\n   if r%2==0:s+=t[r];r-=1\n   l//=2;r//=2\n  out.append(str(s))\nprint('\\n'.join(out))\n",
[("4 3\n2 1 3 4\n2 0 2\n1 1 5\n2 1 3","6\n13",False),("1 1\n-3\n2 0 0","-3",False),("3 2\n0 0 0\n1 2 -4\n2 1 2","-4",True)],"dsa")


def validate_catalog() -> None:
    required = {
        "company", "category", "track", "slug", "title", "topic", "difficulty",
        "pattern", "statement", "input_format", "output_format", "constraints",
        "sample_input", "sample_output", "solution", "tests", "hints", "complexity",
    }
    valid_categories = {
        "aptitude", "logical-reasoning", "verbal", "programming-fundamentals",
        "coding", "dsa", "sql-dbms", "interview",
    }
    expected_counts = {"easy": 25, "medium": 25, "hard": 25, "advanced": 25}
    actual_counts = {level: 0 for level in expected_counts}
    slugs: set[str] = set()
    if len(COMPANY_PROBLEMS) != 100:
        raise ValueError(f"Expected 100 curated problems; got {len(COMPANY_PROBLEMS)}")
    for problem in COMPANY_PROBLEMS:
        if set(problem) != required:
            raise ValueError(f"Unexpected record fields for {problem.get('slug')}")
        if problem["company"] != "wipro" or not problem["slug"].startswith("company-wipro-"):
            raise ValueError(f"Non-Wipro problem: {problem['slug']}")
        if problem["slug"] in slugs:
            raise ValueError(f"Duplicate slug: {problem['slug']}")
        slugs.add(problem["slug"])
        if problem["category"] not in valid_categories:
            raise ValueError(f"Invalid Wipro category: {problem['category']}")
        if len(problem["tests"]) < 3 or len(problem["hints"]) != 3:
            raise ValueError(f"Insufficient tests or hints: {problem['slug']}")
        if (problem["sample_input"], problem["sample_output"]) != problem["tests"][0][:2]:
            raise ValueError(f"Sample mismatch: {problem['slug']}")
        if problem["difficulty"] not in actual_counts:
            raise ValueError(f"Invalid difficulty: {problem['difficulty']}")
        actual_counts[problem["difficulty"]] += 1
    if actual_counts != expected_counts:
        raise ValueError(f"Incorrect difficulty distribution: {actual_counts}")


validate_catalog()
