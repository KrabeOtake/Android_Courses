# Sorted array existence check

CoderPad-style challenge: implement `Answer.Exists(int[] ints, int k)` for a
**sorted ascending** integer array (never null, up to ~1M items). Prefer
saving CPU cycles — use **binary search** (`O(log n)`), not a linear scan.

## Examples

```text
ints = {-9, 14, 37, 102}
Exists(ints, 102) → true
Exists(ints, 36)  → false
```

## C# (paste into CoderPad `Answer.cs`)

See [`Answer.cs`](Answer.cs). Equivalent one-liner using the BCL:

```csharp
public static bool Exists(int[] ints, int k) =>
    Array.BinarySearch(ints, k) >= 0;
```

## Python

```bash
python3 -m unittest test_answer.py -v
```
