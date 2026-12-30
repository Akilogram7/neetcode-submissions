class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        longest_prefix = ""
        for col in zip(*strs): 
            if col.count(col[0]) == len(col):
                longest_prefix = longest_prefix + col[0]
            else:
                return longest_prefix
        return longest_prefix

        