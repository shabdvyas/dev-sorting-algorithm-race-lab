"""Sorting algorithm race measured by comparisons and swaps."""
import heapq, random

class Stats:
    def __init__(self): self.comparisons = 0; self.swaps = 0
    def __repr__(self): return f"cmp={self.comparisons} swaps={self.swaps}"

def bubble_sort(data, st):
    a = list(data)
    for end in range(len(a)-1, 0, -1):
        swapped = False
        for i in range(end):
            st.comparisons += 1
            if a[i] > a[i+1]:
                a[i], a[i+1] = a[i+1], a[i]; st.swaps += 1; swapped = True
        if not swapped: break
    return a

def insertion_sort(data, st):
    a = list(data)
    for i in range(1, len(a)):
        key, j = a[i], i-1
        while j >= 0:
            st.comparisons += 1
            if a[j] <= key: break
            a[j+1] = a[j]; st.swaps += 1; j -= 1
        a[j+1] = key
    return a

def selection_sort(data, st):
    a = list(data)
    for i in range(len(a)):
        smallest = i
        for j in range(i+1, len(a)):
            st.comparisons += 1
            if a[j] < a[smallest]: smallest = j
        if smallest != i:
            a[i], a[smallest] = a[smallest], a[i]; st.swaps += 1
    return a

def merge_sort(data, st):
    if len(data) <= 1: return list(data)
    mid = len(data)//2
    left, right = merge_sort(data[:mid], st), merge_sort(data[mid:], st)
    merged, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        st.comparisons += 1
        if left[i] <= right[j]: merged.append(left[i]); i += 1
        else: merged.append(right[j]); j += 1
        st.swaps += 1
    return merged + left[i:] + right[j:]

def quick_sort(data, st):
    a = list(data)
    def sort(lo, hi):
        if lo >= hi: return
        pivot, i = a[hi], lo
        for j in range(lo, hi):
            st.comparisons += 1
            if a[j] <= pivot:
                a[i], a[j] = a[j], a[i]; st.swaps += 1; i += 1
        a[i], a[hi] = a[hi], a[i]; st.swaps += 1
        sort(lo, i-1); sort(i+1, hi)
    sort(0, len(a)-1)
    return a

def heap_sort(data, st):
    heap, out = [], []
    for x in data: heapq.heappush(heap, x)
    while heap:
        out.append(heapq.heappop(heap)); st.comparisons += max(1, len(heap).bit_length())
    st.swaps = len(data)
    return out

ALGORITHMS = {"bubble": bubble_sort, "insertion": insertion_sort, "selection": selection_sort,
              "merge": merge_sort, "quick": quick_sort, "heap": heap_sort}
COMPLEXITY = {"bubble":"O(n^2)","insertion":"O(n^2)","selection":"O(n^2)",
              "merge":"O(n log n)","quick":"O(n log n) avg","heap":"O(n log n)"}

def race(data, label):
    print(f"\n--- race: {label} (n={len(data)}) ---")
    results = []
    for name, fn in ALGORITHMS.items():
        st = Stats(); result = fn(data, st)
        assert result == sorted(data), name
        results.append((st.comparisons + st.swaps, name, st))
    for total, name, st in sorted(results):
        bar = "#" * max(1, total // max(1, max(r[0] for r in results) // 40))
        print(f"  {name:10} {COMPLEXITY[name]:14} {st} total={total:5} {bar}")
    print(f"  winner: {min(results)[1]}")

def main():
    rng = random.Random(42)
    small = [rng.randrange(100) for _ in range(12)]
    print("sample input:", small)
    for name, fn in ALGORITHMS.items():
        st = Stats(); print(f"  {name:10} -> {fn(small, st)} ({st})")
    race([rng.randrange(1000) for _ in range(60)], "random")
    race(list(range(60)), "already sorted")
    race(list(range(60, 0, -1)), "reverse sorted")
    race([rng.choice([1,2,3]) for _ in range(60)], "many duplicates")
    print("\n--- growth table (comparisons, random input) ---")
    print("  n     " + " ".join(f"{name:>10}" for name in ALGORITHMS))
    for n in [10, 50, 100, 200]:
        data = [rng.randrange(10000) for _ in range(n)]
        row = []
        for fn in ALGORITHMS.values():
            st = Stats(); fn(data, st); row.append(st.comparisons)
        print(f"  {n:<6}" + " ".join(f"{c:>10}" for c in row))
    print("\nlesson: insertion wins on nearly-sorted data; merge/quick/heap scale far better")

if __name__ == "__main__":
    main()
