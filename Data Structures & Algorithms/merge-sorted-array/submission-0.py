from typing import List

class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Merge nums2 into nums1 in-place so that nums1 remains sorted.

        We merge from right to left because nums1 has n empty slots at
        the end. This prevents overwriting valid elements in nums1.

        Time:  O(m + n)
        Space: O(1)
        """
        # Pointers to the last valid elements of nums1 and nums2.
        i = m - 1
        j = n - 1

        # Position where the next largest element should be placed.
        k = m + n - 1

        # Merge while nums2 still has elements.
        while j >= 0:
            # Take the larger element and place it at the end.
            if i >= 0 and nums1[i] > nums2[j]:
                nums1[k] = nums1[i]
                i -= 1
            else:
                nums1[k] = nums2[j]
                j -= 1

            k -= 1