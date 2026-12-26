from typing import List

#It should append the elements of arr2 to the end of arr1 and return the resulting list. 
def append_elements(arr1: List[int], arr2: List[int]) -> List[int]:
     for element in arr2:
        arr1.append(element)
     return arr1
  
#It should remove all elements of arr2 from arr1 and return the resulting list.
#iterate through arr1
#if elements in arr 1 == arr2[i]:
#store the matches in a data structure?
#must then iterat through all 
#arr1.remove(stored_match[i])
#return arr1
def remove_elements(arr1: List[int], arr2: List[int]) -> List[int]:
    matching_store = []
    
    for element in arr1:
        #if that element is also in arr2
        if element in arr2:
            #append that matching element to a ds 
            matching_store.append(element)
    #now we need to iterate through the storage, take each match, and remove it from arr1
    for match in matching_store:
        #for each element in matching store, 
        if match in arr1:
            #if that element is also in arr1
            arr1.remove(match)
            #remove the match 
    #return the modified list.
    return arr1

# do not modify below this line
print(append_elements([1, 2, 3], [4, 5, 6]))
print(append_elements([4, 3], [4, 5, 3]))

print(remove_elements([1, 2, 3, 4, 5], [2, 4, 6]))
print(remove_elements([1, 2, 3, 4, 5], [2, 3, 4, 5, 5]))
print(remove_elements([1, 7, 2, 3, 4, 5], [6, 7, 8, 2]))
