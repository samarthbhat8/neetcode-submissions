class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = ""

        for s in range(len(strs[0])):
            for string in strs:
                if len(string) <= s or strs[0][s] != string[s]:
                    return prefix
                    
            prefix += strs[0][s]
        
        return prefix