class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        hashmap = {}

        for n in nums:
            hashmap[n] = 1 + hashmap.get(n, 0)

        for number, count in hashmap.items():
            if count > math.floor(len(nums) / 2):
                return number