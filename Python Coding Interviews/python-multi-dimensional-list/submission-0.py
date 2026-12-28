from typing import List

#iterate through a 2d list of integers
#return a seperate list of maximum element in each sublist 
# The returned list should contain the maximum element from each sublist in the order they appear in the input list.
#Example: find_max_in_each_list([[1, 2], [3, 4, 2]]) should return [2, 4].

def find_max_in_each_list(nested_arr: List[List[int]]) -> List[int]:
    maximum_list = []
    for sublist in nested_arr:
        maximum_list.append(max(sublist))
    return maximum_list


# do not modify below this line
print(find_max_in_each_list([[1, 2], [3, 4, 2]]))
print(find_max_in_each_list([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
print(find_max_in_each_list([[5, 6, 2, 8], [9], [9, 10], [11, 10, 11]]))
print(find_max_in_each_list([[10, 2, 3], [5, 1, 4], [2, 3]]))
