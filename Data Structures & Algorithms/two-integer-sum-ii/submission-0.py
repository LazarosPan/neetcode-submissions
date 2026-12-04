class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        """
        non-decreasing order = ascending order
        1-indexed, index1 and index2 cant be equal and index1<index2
        o1 space
        """
        start = 0
        end = len(numbers)-1

        while start < end:
            SUM = numbers[start] + numbers[end]
            if SUM == target:
                return [start+1, end+1]
            elif SUM > target:
                end -= 1
            else:
                start += 1