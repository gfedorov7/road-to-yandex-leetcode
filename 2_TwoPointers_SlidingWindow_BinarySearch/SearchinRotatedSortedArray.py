class Solution:
    def search(self, nums: list[int], target: int) -> int:
        l = 0
        r = len(nums) - 1

        while l <= r:
            m = (l + r) // 2
            if nums[m] == target:
                return m

            if nums[l] < nums[r]:
                if nums[m] < target:
                    l = m + 1
                else:
                    r = m - 1
            else:
                if nums[l] > nums[r] and nums[l] < nums[m] and nums[m] > nums[r] and nums[m] > target and nums[l] < target and nums[r] < target:
                    r = m - 1
                elif nums[l] > nums[r] and nums[l] < nums[m] and nums[m] > nums[r] and nums[m] > target and nums[l] > target and nums[r] > target:
                    l = m + 1
                elif nums[l] < nums[r] and nums[l] < nums[m] and nums[l] < target and nums[m] < nums[r] and nums[m] < target and nums[r] <= target:
                    l = m + 1
                elif nums[l] < nums[r] and nums[l] < nums[m] and nums[l] >= target and nums[m] < nums[r] and nums[m] > target and nums[r] > target:
                    r = m - 1
                elif nums[l] > nums[r] and nums[l] > nums[m] and nums[l] <= target and nums[m] < nums[r] and nums[m] < target and nums[r] < target:
                    r = m - 1
                elif nums[l] > nums[r] and nums[l] > nums[m] and nums[l] > target and nums[m] < nums[r] and nums[m] > target and nums[r] > target:
                    r = m - 1
                elif nums[l] > nums[r] and nums[l] < nums[m] and nums[l] <= target and nums[m] > nums[r] and nums[m] > target and nums[r] < target:
                    r = m - 1
                elif nums[l] > nums[r] and nums[l] < nums[m] and nums[l] > target and nums[m] > nums[r] and nums[m] > target and nums[r] >= target:
                    l = m + 1
                else:
                    l = m + 1

        return -1
