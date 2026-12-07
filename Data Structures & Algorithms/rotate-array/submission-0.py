class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        end = len(nums) - 1

        k = k % len(nums)

        for _ in range(k):

            tmp = nums[end]

            for i in range(end, 0, -1):
                nums[i] = nums[i - 1]

            nums[0] = tmp