class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        hash_map ={}
        for num in nums:
            hash_map[num] = hash_map.get(num, 0) + 1
        for keys in hash_map:
            if hash_map[keys] == 1:
                return keys    