class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:

        nums.sort()

        ans = []
        n = len(nums)

        for i in range(n):

            # Duplicate value skip
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            left = i + 1
            right = n - 1

            while left < right:

                total = nums[i] + nums[left] + nums[right]

                if total < 0:
                    left += 1

                elif total > 0:
                    right -= 1

                else:
                    # Sum 0 
                    ans.append([nums[i], nums[left], nums[right]])

                    left += 1
                    right -= 1

                    # Duplicate left values skip
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

                    # Duplicate right values skip
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1

        return ans