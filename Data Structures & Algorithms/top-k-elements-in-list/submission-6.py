class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}

        for n in nums:
            count[n] = 1 + count.get(n, 0)

        frequencies = []
        for number, freq in count.items():
            frequencies.append([freq, number])
        frequencies.sort()

        result = []

        for i in range(len(frequencies) - 1, -1, -1):
            result.append(frequencies[i][1])

            if len(result) == k:
                return result
