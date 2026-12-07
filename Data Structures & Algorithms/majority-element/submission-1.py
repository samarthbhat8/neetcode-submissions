class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        hashmap = {}

        for n in nums:
            hashmap[n] = 1 + hashmap.get(n, 0)

        maxCount = [0, 0]

        for number, count in hashmap.items():
            if count > maxCount[0]:
                maxCount[0] = count
                maxCount[1] = number

        return maxCount[1]