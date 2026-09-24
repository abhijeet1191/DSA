class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        n = len(nums)
        hash_map = {}
        for i in range (0, n):
            reamining = target - nums[i]
            if reamining in hash_map:
                return [hash_map[reamining], i]
            hash_map[nums[i]] = i    