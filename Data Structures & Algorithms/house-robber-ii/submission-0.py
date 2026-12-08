class Solution:
    def rob(self, nums: List[int]) -> int:

        if len(nums) == 1:
            return nums[0]
        elif len(nums) == 2:
            return max(nums[0], nums[1])
        elif len(nums) == 3:
            return max(nums[0], nums[1], nums[2])
        
         
        res0 = [0] * (len(nums))
        res0[0] = nums[0]
        res0[1] = nums[0]
        res0[2] = nums[0] + nums[2]

        res1 = [0] * (len(nums)) 
        res1[0] = nums[1]
        res1[1] = nums[1]
        res1[2] = max(nums[1], nums[2])
        
        for i in range(3, len(nums) - 1, 1):
            res0[i] = max(res0[i-1], res0[i-2] + nums[i]) 
            res1[i] = max(res1[i-1], res1[i-2] + nums[i]) 

        return max(res0[len(nums) - 2], res1[len(nums) - 2], res1[len(nums) - 3] + nums[len(nums) - 1])