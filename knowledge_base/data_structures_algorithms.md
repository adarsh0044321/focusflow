# Data Structures and Algorithms (DSA)

## Big-O Complexity
- O(1) constant, O(log n) logarithmic, O(n) linear, O(n log n) linearithmic, O(n^2) quadratic, O(2^n) exponential, O(n!) factorial.
- Amortized: average cost over a sequence (e.g., dynamic array push is amortized O(1)).

## Arrays / Lists
- Access O(1), search O(n) unsorted / O(log n) sorted, insert/delete middle O(n), append amortized O(1).
- Techniques: two pointers, sliding window, prefix sums, binary search on answer.

## Linked Lists
- Singly/doubly linked. Access/search O(n), insert/delete at known node O(1), no random access.
- Patterns: fast/slow pointers (cycle detect Floyd), reverse list, merge lists.

## Stack and Queue
- Stack (LIFO): push/pop/peek O(1). Uses: parentheses matching, monotonic stack, DFS, expression eval.
- Queue (FIFO): enqueue/dequeue O(1). Uses: BFS, level order traversal.
- Deque: push/pop both ends O(1). Monotonic deque for sliding window max.
- Priority queue / heap: insert O(log n), extract-min/max O(log n), peek O(1).

## Hash Table / Map / Set
- Average O(1) insert/lookup/delete; worst O(n) with collisions.
- Uses: frequency count, dedupe, two-sum, caching (LRU uses hash map + doubly linked list).

## Trees
- Binary tree traversals: inorder (L,Root,R), preorder (Root,L,R), postorder (L,R,Root), level-order (BFS).
- Binary Search Tree (BST): left < root < right. Average O(log n) search/insert/delete; worst O(n) skewed.
- Balanced BST (AVL, Red-Black): guarantee O(log n) operations.
- Heap: complete binary tree; min-heap root is minimum. Heapify O(n), heapsort O(n log n).
- Trie (prefix tree): insert/search prefix O(L) where L is key length.

## Graphs
- Representations: adjacency list O(V+E) space, adjacency matrix O(V^2).
- BFS: shortest path in unweighted graph, O(V+E).
- DFS: cycle detection, topological sort, connected components, O(V+E).
- Dijkstra: shortest paths with non-negative weights, O((V+E) log V) with min-heap.
- Bellman-Ford: handles negative weights, detects negative cycles, O(VE).
- Floyd-Warshall: all-pairs shortest paths, O(V^3).
- Topological sort: DAG ordering (Kahn's BFS or DFS). 
- Minimum spanning tree: Kruskal (sort edges + union-find) O(E log E), Prim O((V+E) log V).
- Union-Find (Disjoint Set Union): union/find with path compression + union by rank ~ O(alpha(n)).

## Sorting Algorithms
- Bubble sort O(n^2) stable; Selection sort O(n^2) unstable; Insertion sort O(n^2) stable, good for nearly sorted.
- Merge sort O(n log n) stable, O(n) extra space.
- Quick sort O(n log n) average, O(n^2) worst, in-place, unstable.
- Heap sort O(n log n), in-place, unstable.
- Counting/Radix/Bucket sort: O(n+k) non-comparison, specialized.

## Searching
- Linear search O(n). Binary search O(log n) on sorted array (watch mid overflow: mid = lo + (hi-lo)/2).

## Dynamic Programming
- Optimal substructure + overlapping subproblems. Top-down (memoization) or bottom-up (tabulation).
- Classics: Fibonacci, knapsack (0/1, unbounded), longest common subsequence, longest increasing subsequence, coin change, edit distance, matrix chain multiplication.
- State definition, transition, base cases, answer location.

## Greedy
- Locally optimal choice leads to global optimum (when proof/property holds).
- Examples: activity selection, Huffman coding, interval scheduling, fractional knapsack.

## Common Patterns / Tips
- Recursion depth: watch stack overflow; prefer iterative or raise limit when safe.
- Invariants: maintain loop/structure invariants for correctness.
- Edge cases: empty input, single element, duplicates, negative numbers, overflow.
