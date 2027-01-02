class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        output = []
        
        for index, value in enumerate(nums):
            if nums[index] + nums[index] == target:
                output.append(index)
        return output