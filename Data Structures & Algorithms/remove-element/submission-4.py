class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        ans = []

        for n in range(len(nums)):
            if nums[n] != val:
                ans.append(nums[n])

        for n in range(len(ans)):
            nums[n] = ans[n]

        return len(ans)