class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        result = []

        # Loop until we've covered the longer string
        for i in range(max(len(word1), len(word2))):

            # Add from word1 only if index i exists
            if i < len(word1):
                result.append(word1[i])

            # Add from word2 only if index i exists
            if i < len(word2):
                result.append(word2[i])

        # Convert the list of characters into one string
        return "".join(result)