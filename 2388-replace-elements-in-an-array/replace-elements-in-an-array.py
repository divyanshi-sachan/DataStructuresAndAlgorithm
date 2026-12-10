class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d = {}
        for i in range(len(nums)):
            d[nums[i]] = i
        for a, b in operations:
            idx = d[a]
            nums[idx] = b
            d[b] = idx
            del d[a]
        return nums
