import heapq
from typing import List


def heap_pop(heap: List[int]) -> List[int]:
    returned_list = []
    #, meaning that the elements with the smallest priority should be popped first.
    #we want to append them in that order 
    while heap: #while the heap exists 
        returned_list.append(heapq.heappop(heap))
    
    
    return returned_list 
       


# do not modify below this line
print(heap_pop([1, 2, 3]))
print(heap_pop([1, 3, 2]))
print(heap_pop([6, 7, 8, 12, 9, 10]))
