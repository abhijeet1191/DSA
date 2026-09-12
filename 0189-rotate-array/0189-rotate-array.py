class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
       
class Solution:
    def rotate(self, nums: List[int], k: int) -> None:

        n = len(nums)

        k = k % n
        # 1. Reverse complete array
        nums.reverse()
        # 2. Reverse first k elements
        nums[:k] = reversed(nums[:k])
        # 3. Reverse remaining elements
        nums[k:] = reversed(nums[k:])    
