from typing import List


def append_elements(arr1: List[int], arr2: List[int]) -> List[int]:
    returned_list = []
    returned_list.append(arr2)
    returned_list.append(arr1)

#pop last n 
#return the list 
#if list[-1] < n
#return 
def pop_n(arr: List[int], n: int) -> List[int]:
    arr.pop()
    return arr 
    if arr[-1] < n: 
        return []
  
    #insert specific element
    #return the list
    #if(index < 0 or index >= len(arr)) 
def insert_at(arr: List[int], index: int, element: int) -> List[int]:
    if 0 <= index < len(arr):
        arr.insert(index,element)
        #It should insert the element at the specified index in the list and return the resulting list. 
    else:
        arr.append(element) #If the index is out of bounds (index < 0 or index >= len(arr)), you should insert it at the end of the list.
    return arr


# do not modify below this line
print(append_elements([1, 2, 3], [4, 5, 6]))
print(append_elements([4, 3], [4, 5, 3]))

print(pop_n([1, 2, 3, 4, 5], 2))
print(pop_n([1, 2, 3, 4, 5], 6))
print(pop_n([1, 2, 3, 4, 5], 5))

print(insert_at([1, 2, 3, 4, 5], 2, 6))
print(insert_at([1, 2, 3, 4], 6, 5))
