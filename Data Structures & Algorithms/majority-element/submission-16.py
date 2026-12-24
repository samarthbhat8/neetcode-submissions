class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count = 0
        result = nums[0]

        for i in range(len(nums)):
            if nums[i] == result:
                count += 1
            else:
                count -= 1
                if count <= 0:
                    result = nums[i]
                    count = 0

        return result
            
