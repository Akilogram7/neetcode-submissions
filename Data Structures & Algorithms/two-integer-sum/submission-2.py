class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        two_sum = {}
        for i in range(len(nums)):
            difference = target - nums[i]
            if (difference in two_sum): 
                return [two_sum[difference], i]
            two_sum[nums[i]] = i


        #     for j in range(i+1,len(nums)):
        #         if (nums[i]+nums[j] == target):
        #             two_sum.append(i)
        #             two_sum.append(j)
        #             break
        # return two_sum
