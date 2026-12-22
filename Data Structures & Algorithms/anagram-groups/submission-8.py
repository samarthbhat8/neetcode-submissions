class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = defaultdict(list)
        for s in strs:
            count = [0] * 26
            for l in range(len(s)):
                count[ord("a") - ord(s[l])] += 1

            hashmap[tuple(count)].append(s)
        return list(hashmap.values())