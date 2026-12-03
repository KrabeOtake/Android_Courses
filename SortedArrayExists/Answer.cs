using System;

/// <summary>
/// Returns whether k exists in a sorted ascending array of integers.
/// Uses binary search for O(log n) time — required for arrays up to 1M items.
/// </summary>
class Answer
{
    public static bool Exists(int[] ints, int k)
    {
        int left = 0;
        int right = ints.Length - 1;

        while (left <= right)
        {
            // Avoid overflow vs (left + right) / 2
            int mid = left + (right - left) / 2;
            int value = ints[mid];

            if (value == k)
            {
                return true;
            }

            if (value < k)
            {
                left = mid + 1;
            }
            else
            {
                right = mid - 1;
            }
        }

        return false;
    }
}
