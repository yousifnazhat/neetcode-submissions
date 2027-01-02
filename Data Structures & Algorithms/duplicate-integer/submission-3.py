class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        counter = 0
        for num in nums:
            if num == num:
                counter += 1
            else:
                counter > 1 
    
        return True