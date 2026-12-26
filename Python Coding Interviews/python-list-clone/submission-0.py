from typing import List

#that takes a list of integers and returns a new list with the specified element removed
def remove_element(arr: List[int], element: int) -> List[int]:
    new_list = list(arr)

    for element in new_list:
        new_list.remove(element)
    return new_list




# do not modify below this line
arr = [1, 3, 5, 7, 9]

print(remove_element(arr, 3))
print(arr)
print(remove_element(arr, 9))
print(arr)
print(remove_element(arr, 1))
print(arr)
