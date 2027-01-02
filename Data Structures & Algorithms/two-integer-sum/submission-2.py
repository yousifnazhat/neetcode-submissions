class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        output = []
        
        for index in range(len(nums)):
            for index_2 in range(len(nums)):
                if nums[index] + nums[index_2] == target:
                    output.extend(nums[index], nums[index_2])
        return output
         