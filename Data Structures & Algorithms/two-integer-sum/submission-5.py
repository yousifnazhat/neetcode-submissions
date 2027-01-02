class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        for index in range(len(nums)):
            for index_2 in range (index + 1, len(nums)):
                if nums[index] + nums[index_2] == target:
                    return [index, index_2] 
         