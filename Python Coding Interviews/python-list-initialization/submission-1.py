from typing import List

#which should create and return a list of length size
#All values in the list should be 0, 
#except for the value at index index, 
#which should be the parameter value
def create_list_with_value(size: int, index: int, value: int) -> List[int]:
   new_list = [0] * size ## creating the list of length size
   new_list[index] = value #" except for the value at index index, which should be the parameter value."
   
   return new_list


# do not modify below this line
print(create_list_with_value(5, 3, 7))
print(create_list_with_value(1, 0, 5))
print(create_list_with_value(10, 9, 9))
print(create_list_with_value(10, 9, 0))
