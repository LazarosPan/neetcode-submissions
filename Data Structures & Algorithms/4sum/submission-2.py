class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        result = []
        n = len(nums)

        for i in range(n - 3):
            # Skip duplicate first numbers
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            for j in range(i + 1, n - 2):
                # Skip duplicate second numbers
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue

                remaining = target - nums[i] - nums[j]
                left, right = j + 1, n - 1

                while left < right:
                    pair_sum = nums[left] + nums[right]

                    if pair_sum < remaining:
                        left += 1
                    elif pair_sum > remaining:
                        right -= 1
                    else:
                        result.append([nums[i], nums[j], nums[left], nums[right]])

                        left += 1
                        right -= 1

                        # Skip duplicate third numbers
                        while left < right and nums[left] == nums[left - 1]:
                            left += 1

        return result