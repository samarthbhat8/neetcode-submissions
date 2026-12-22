class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = ""
        for l in range(len(strs[0])):
            for s in strs:
                if len(s) == l or s[l] != strs[0][l]:
                    return prefix

            prefix += strs[0][l]
        return prefix