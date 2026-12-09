class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = defaultdict(list)
        for string in strs:
            counter = [0] * 26
            for letter in string:
                counter[ord(letter) - ord('a')] += 1
            result[tuple(counter)].append(string)

        return list(result.values())