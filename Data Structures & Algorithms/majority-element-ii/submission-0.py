class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        result = []
        counter = {}

        for n in nums:
            counter[n] = 1 + counter.get(n, 0)
            if n not in result and counter[n] > math.floor(len(nums) / 3):
                result.append(n)

        return result