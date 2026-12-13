class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        result = []
        counter = {}

        for n in nums:
            counter[n] = 1 + counter.get(n, 0)
            if len(counter) <= 2:
                continue
            new_counter = {}
            for n, c in counter.items():
                if c > 1:
                    new_counter[n] = c - 1
            counter = new_counter

        for number in counter:
            if nums.count(number) > (len(nums) // 3):
                result.append(number)

        return result