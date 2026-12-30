from typing import List, Dict
from collections import defaultdict
#that takes a list of integers and returns a dictionary
#where the keys are the elements of the list 
#and the values are the indices of those elements in the list

#init a empty dic
#keys are elements , values are indices 
# so have to iterate through the list grabbing the elements and their positions
#then defining each element grabbed as a key and each index grabbed as value
# then appending those keys to the dict
#return the dict, 
def num_to_index(nums: List[int]) -> Dict[int, int]:
    result = {}

    for key,index in enumerate(nums):
        result[key] = index
    
    return result
         

# do not modify below this line
print(num_to_index([1, 2, 3, 4, 5, 6, 7, 8]))
print(num_to_index([8, 7, 6, 5, 4, 3, 2, 1]))
print(num_to_index([0, 3, 2, 4, 5, 1]))
