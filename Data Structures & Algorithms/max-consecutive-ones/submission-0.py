class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:

        output = 0 
        for num in nums:
            if num == '1':
                output += 1
            
        return output
        