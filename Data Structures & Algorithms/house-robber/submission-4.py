class Solution:
    def rob(self, nums: List[int]) -> int:

        if len(nums) == 1:
            return nums[0]

        if len(nums) == 0:
            return 0
         
        res = [0] * (len(nums))
        res[0] = nums[0]
        res[1] = max(nums[0], nums[1])

        for i in range(2, len(nums), 1):
            res[i] = max(res[i-1],res[i-2] + nums[i]) 

        return max(res[len(nums)-1],res[len(nums)-2])

        