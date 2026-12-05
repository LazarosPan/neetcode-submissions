class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:

        # Sort the array so we can use the two-pointer technique.
        nums.sort()

        # Store all unique quadruplets.
        result = []

        # Number of elements in the array.
        array_length = len(nums)

        # Select the FIRST number of the quadruplet.
        # We need at least 3 numbers after this position.
        for first_index in range(array_length - 3):

            # Skip duplicate first numbers to avoid duplicate quadruplets.
            if first_index > 0 and nums[first_index] == nums[first_index - 1]:
                continue

            # Select the SECOND number of the quadruplet.
            # It must come after the first number.
            for second_index in range(first_index + 1, array_length - 2):

                # Skip duplicate second numbers for the same first number.
                if (
                    second_index > first_index + 1
                    and nums[second_index] == nums[second_index - 1]
                ):
                    continue

                # Calculate the sum we need from the remaining two numbers.
                remaining_target = (
                    target
                    - nums[first_index]
                    - nums[second_index]
                )

                # Left pointer starts immediately after the second number.
                left_index = second_index + 1

                # Right pointer starts at the end of the array.
                right_index = array_length - 1

                # Search for two numbers that sum to remaining_target.
                while left_index < right_index:

                    # Calculate the sum of the two pointer values.
                    current_sum = nums[left_index] + nums[right_index]

                    # CASE 1: We found a valid quadruplet.
                    if current_sum == remaining_target:

                        # Save the four numbers.
                        result.append([
                            nums[first_index],
                            nums[second_index],
                            nums[left_index],
                            nums[right_index]
                        ])

                        # Move both pointers inward.
                        # This also prevents an infinite loop.
                        left_index += 1
                        right_index -= 1

                        # Skip duplicate values on the left.
                        while (
                            left_index < right_index
                            and nums[left_index] == nums[left_index - 1]
                        ):
                            left_index += 1

                        # Skip duplicate values on the right.
                        while (
                            left_index < right_index
                            and nums[right_index] == nums[right_index + 1]
                        ):
                            right_index -= 1

                    # CASE 2: Sum is too small.
                    elif current_sum < remaining_target:

                        # Move left pointer right to increase the sum.
                        left_index += 1

                    # CASE 3: Sum is too large.
                    else:

                        # Move right pointer left to decrease the sum.
                        right_index -= 1

        # Return all unique quadruplets.
        return result