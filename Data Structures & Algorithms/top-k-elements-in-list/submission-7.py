class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}

        for n in nums:
            count[n] = 1 + count.get(n, 0)

        minHeap = []

        for num in count.keys():
            heapq.heappush(minHeap, [count[num], num])

        while len(minHeap) > k:
            heapq.heappop(minHeap)

        result = []
        for i in range(len(minHeap) - 1, -1, -1):
            result.append(minHeap[i][1])
        return result
