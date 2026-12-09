class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = {}
        for n in nums:
            counter[n] = 1 + counter.get(n, 0)
        frequencies = [[] for i in range(len(nums) + 1)]
        for number, frequency in counter.items():
	        frequencies[frequency].append(number)
        result = []
        for i in range(len(frequencies) - 1, -1, -1):
	        for num in frequencies[i]:
		        result.append(num)
	        if len(result) == k:
		        return result

