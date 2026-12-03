from typing import List

class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:

        k = 1  # First element is always unique, so we start with 1 unique element

        for i in range(1, len(nums)):  # Start from index 1 and scan the rest of the array

            if nums[i] != nums[k - 1]:  # If current value differs from the last unique value

                nums[k] = nums[i]  # Put this new unique value in the next available position

                k += 1  # We now have one more unique element

        return k  # First k positions now contain all unique elements