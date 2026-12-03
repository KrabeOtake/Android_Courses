"""Binary-search existence check for a sorted ascending int array."""

from typing import List, Sequence


class Answer:
    @staticmethod
    def exists(ints: Sequence[int], k: int) -> bool:
        left = 0
        right = len(ints) - 1

        while left <= right:
            mid = left + (right - left) // 2
            value = ints[mid]

            if value == k:
                return True
            if value < k:
                left = mid + 1
            else:
                right = mid - 1

        return False
